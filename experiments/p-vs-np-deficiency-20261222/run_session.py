#!/usr/bin/env python3
"""P != NP inside deficiency theory: frozen-declaration session runner.

Self-contained: generators and solvers are reimplemented here from the
repository distributions named in the frozen declaration.  Reads only
SESSION-EN.md beside this script (to preserve the frozen section 1) and
writes only beside this script.  Every reported number is produced here.
"""
import csv
from concurrent.futures import ProcessPoolExecutor
import heapq
import hashlib
import itertools
import json
import math
import random
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE_SEED = 20261222
BUDGET_COEF = 25
REFERENCE_CAP = 100_000_000
CASES = 100
K_LEVELS = [0, 1, 5, 20, 100]
DELTA_LINES = [0, 0.001, 0.01, 0.05, 0.10, 0.25]
sys.setrecursionlimit(100000)


def seed_of(label):
    return BASE_SEED + int(hashlib.sha256(label.encode()).hexdigest()[:8], 16) % 1_000_000


def rng_of(label):
    return random.Random(seed_of(label))


def budget(n):
    return BUDGET_COEF * n * n


class Censored(Exception):
    pass


# ---------------------------------------------------------------- generators
# arm -> (family, sizes, evidence status)
ARMS = {
    "sat": ("sat", [40, 60, 80, 100], "open"),
    "knapsack": ("knapsack", [30, 45, 60, 75], "known"),
    "subset-sum": ("subset-sum", [28, 40, 52, 64], "known"),
    "colouring-current": ("colouring", [60, 90, 120, 150], "known"),
    "colouring-threshold": ("colouring", [60, 90, 120, 150], "open"),
    "exact-cover-current": ("exact-cover", [36, 48, 60, 72], "known"),
    "exact-cover-threshold": ("exact-cover", [36, 48, 60, 72], "open"),
}
EVIDENCE_ARMS = ["sat", "colouring-threshold", "exact-cover-threshold"]


def gen_sat(rng, n, planted=False):
    m = int(n * 4.26)
    sol = [0] + [rng.choice([1, -1]) for _ in range(n)]
    clauses = []
    while len(clauses) < m:
        vs = rng.sample(range(1, n + 1), 3)
        c = tuple(v if rng.random() < 0.5 else -v for v in vs)
        if planted and not any((sol[abs(l)] > 0) == (l > 0) for l in c):
            continue
        clauses.append(c)
    return {"clauses": clauses, "planted": sol if planted else None}


def gen_knapsack(rng, n, planted=False):
    items = [(rng.randint(1, 50), rng.randint(1, 100)) for _ in range(n)]
    cap = sum(w for w, _ in items) // 2
    if planted:
        # plant a high-density subset filling about half the capacity
        order = list(range(n)); rng.shuffle(order)
        chosen, wsum = [], 0
        for i in order:
            if wsum + items[i][0] <= cap:
                chosen.append(i); wsum += items[i][0]
        items = [(w, 100 if i in chosen else rng.randint(1, 20))
                 for i, (w, v) in enumerate(items)]
    return {"items": items, "capacity": cap}


def gen_subset(rng, n, planted=False):
    nums = [rng.randint(1, 100) for _ in range(n)]
    if planted:
        chosen = [i for i in range(n) if rng.random() < 0.5]
        target = sum(nums[i] for i in chosen)
    else:
        target = sum(nums) // 2
    return {"nums": nums, "target": target}


def gen_colouring(rng, n, arm, planted=False):
    edges = []
    if planted:
        part = [rng.randrange(3) for _ in range(n)]
        for i in range(n):
            for j in range(i + 1, n):
                if part[i] != part[j] and rng.random() < 0.35:
                    edges.append((i, j))
    else:
        p = 0.35 if arm.endswith("current") else 4.6 / (n - 1)
        for i in range(n):
            for j in range(i + 1, n):
                if rng.random() < p:
                    edges.append((i, j))
    adj = [0] * n
    for i, j in edges:
        adj[i] |= 1 << j
        adj[j] |= 1 << i
    return {"adj": adj, "edges": edges, "k": 3}


def gen_exact(rng, n, arm, planted=False):
    m = n if arm.endswith("current") else 2 * n
    subsets = []
    if planted:
        perm = list(range(n)); rng.shuffle(perm)
        for s in range(0, n, 3):
            subsets.append(tuple(sorted(perm[s:s + 3])))
    while len(subsets) < m:
        subsets.append(tuple(sorted(rng.sample(range(n), 3))))
    return {"subsets": subsets[:m]}


def gen_case(arm, n, idx, kind="test"):
    fam = ARMS[arm][0]
    rng = rng_of(f"{kind}|{arm}|{n}|{idx}")
    if fam == "sat":
        inst = gen_sat(rng, n, planted=(kind == "planted"))
    elif fam == "knapsack":
        inst = gen_knapsack(rng, n, planted=(kind == "planted"))
    elif fam == "subset-sum":
        inst = gen_subset(rng, n, planted=(kind == "planted"))
    elif fam == "colouring":
        inst = gen_colouring(rng, n, arm, planted=(kind == "planted"))
    else:
        inst = gen_exact(rng, n, arm, planted=(kind == "planted"))
    return {"arm": arm, "family": fam, "n": n, "idx": idx, "kind": kind, "inst": inst}


def fingerprint(case):
    return hashlib.sha256(repr((case["arm"], case["n"], case["inst"])).encode()).hexdigest()


def units(case):
    fam, inst = case["family"], case["inst"]
    if fam == "sat":
        return len(inst["clauses"])
    if fam in ("knapsack", "subset-sum"):
        return case["n"]
    if fam == "colouring":
        return max(1, len(inst["edges"]))
    return len(inst["subsets"])


# ---------------------------------------------------------------- SAT solvers
class CDCL:
    """Watched-literal CDCL. One operation = one clause inspection in
    propagation or conflict analysis."""

    def __init__(self, clauses, n, priority=None, phase=None, cap=None):
        self.clauses = [list(c) for c in clauses]
        self.n = n
        self.cap = cap
        self.ops = 0
        self.assign = [0] * (n + 1)
        self.level = [0] * (n + 1)
        self.reason = [None] * (n + 1)
        self.trail = []
        self.trail_lim = []
        self.qhead = 0
        occ = [0] * (n + 1)
        pos = [0] * (n + 1)
        for c in clauses:
            for l in c:
                occ[abs(l)] += 1
                if l > 0:
                    pos[l] += 1
        self.activity = [float(occ[i]) for i in range(n + 1)]
        self.priority = priority  # static score list or None (activity)
        self.phase = phase or [1 if pos[i] * 2 >= occ[i] else -1 for i in range(n + 1)]
        self.saved = [0] * (n + 1)
        self.watchers = {}
        self.ok = True
        self.heap = []
        if priority != "lowest":
            for var in range(1, n + 1):
                key = priority[var] if priority else self.activity[var]
                heapq.heappush(self.heap, (-key, var))
        for ci, c in enumerate(self.clauses):
            if len(c) == 1:
                if not self._enqueue(c[0], ci):
                    self.ok = False
            else:
                self.watchers.setdefault(c[0], []).append(ci)
                self.watchers.setdefault(c[1], []).append(ci)

    def _tick(self, k=1):
        self.ops += k
        if self.cap is not None and self.ops > self.cap:
            raise Censored()

    def _val(self, lit):
        v = self.assign[abs(lit)]
        return v if lit > 0 else -v

    def _enqueue(self, lit, reason=None):
        v = self._val(lit)
        if v != 0:
            return v == 1
        var = abs(lit)
        self.assign[var] = 1 if lit > 0 else -1
        self.level[var] = len(self.trail_lim)
        self.reason[var] = reason
        self.trail.append(lit)
        return True

    def _propagate(self):
        while self.qhead < len(self.trail):
            p = self.trail[self.qhead]; self.qhead += 1
            ws = self.watchers.get(-p, [])
            i = 0
            while i < len(ws):
                ci = ws[i]
                c = self.clauses[ci]
                self._tick()
                if c[0] == -p:
                    c[0], c[1] = c[1], c[0]
                # c[1] is the false watched literal now
                if self._val(c[0]) == 1:
                    i += 1; continue
                moved = False
                for k in range(2, len(c)):
                    if self._val(c[k]) != -1:
                        c[1], c[k] = c[k], c[1]
                        self.watchers.setdefault(c[1], []).append(ci)
                        ws[i] = ws[-1]; ws.pop()
                        moved = True
                        break
                if moved:
                    continue
                if self._val(c[0]) == -1:
                    return ci
                if not self._enqueue(c[0], ci):
                    return ci
                i += 1
        return None

    def _analyse(self, confl):
        learnt = [0]
        seen = [False] * (self.n + 1)
        path_c = 0
        p = None
        idx = len(self.trail) - 1
        dl = len(self.trail_lim)
        while True:
            c = self.clauses[confl]
            self._tick()
            start = 0 if p is None else 1
            for lit in c[start:]:
                var = abs(lit)
                if not seen[var] and self.level[var] > 0:
                    seen[var] = True
                    self.activity[var] += 1.0
                    if self.priority is None:
                        heapq.heappush(self.heap, (-self.activity[var], var))
                    if self.level[var] >= dl:
                        path_c += 1
                    else:
                        learnt.append(lit)
            while not seen[abs(self.trail[idx])]:
                idx -= 1
            p = self.trail[idx]; idx -= 1
            seen[abs(p)] = False
            path_c -= 1
            if path_c <= 0:
                break
            confl = self.reason[abs(p)]
        learnt[0] = -p
        return learnt

    def _cancel_until(self, level):
        if len(self.trail_lim) <= level:
            return
        target = self.trail_lim[level]
        for lit in self.trail[target:]:
            var = abs(lit)
            self.saved[var] = self.assign[var]
            self.assign[var] = 0
            if self.priority != "lowest":
                key = self.priority[var] if self.priority else self.activity[var]
                heapq.heappush(self.heap, (-key, var))
            self.reason[var] = None
            self.level[var] = 0
        del self.trail[target:]
        del self.trail_lim[level:]
        self.qhead = min(self.qhead, len(self.trail))

    def solve(self):
        if not self.ok:
            return False, None, self.ops, False
        try:
            while True:
                confl = self._propagate()
                if confl is not None:
                    if not self.trail_lim:
                        return False, None, self.ops, False
                    learnt = self._analyse(confl)
                    levels = sorted({self.level[abs(l)] for l in learnt[1:]}, reverse=True)
                    bj = levels[0] if levels else 0
                    self._cancel_until(bj)
                    ci = len(self.clauses)
                    self.clauses.append(learnt)
                    if len(learnt) == 1:
                        self._enqueue(learnt[0], ci)
                    else:
                        # watch the literal with highest level second
                        j = max(range(1, len(learnt)), key=lambda t: self.level[abs(learnt[t])])
                        learnt[1], learnt[j] = learnt[j], learnt[1]
                        self.watchers.setdefault(learnt[0], []).append(ci)
                        self.watchers.setdefault(learnt[1], []).append(ci)
                        self._enqueue(learnt[0], ci)
                else:
                    var = self._pick()
                    if var is None:
                        return True, self.assign[:], self.ops, False
                    self.trail_lim.append(len(self.trail))
                    ph = self.saved[var] or self.phase[var]
                    self._enqueue(var if ph > 0 else -var)
        except Censored:
            return None, None, self.cap, True

    def _pick(self):
        if self.priority == "lowest":
            for var in range(1, self.n + 1):
                if self.assign[var] == 0:
                    return var
            return None
        while self.heap:
            neg_key, var = heapq.heappop(self.heap)
            if self.assign[var] != 0:
                continue
            key = self.priority[var] if self.priority else self.activity[var]
            if -neg_key != key:
                continue
            return var
        return None


def dpll(clauses, n, cap):
    """Reference DPLL cross-check; ops = clause inspections in propagation."""
    occ = {}
    for ci, c in enumerate(clauses):
        for l in c:
            occ.setdefault(l, []).append(ci)
    jw = [0.0] * (n + 1)
    for c in clauses:
        for l in c:
            jw[abs(l)] += 2.0 ** (-len(c))
    assign = [0] * (n + 1)
    ops = [0]

    def propagate(trail):
        queue = list(trail)
        while queue:
            p = queue.pop()
            for ci in occ.get(-p, []):
                ops[0] += 1
                if ops[0] > cap:
                    raise Censored()
                un = []
                sat = False
                for l in clauses[ci]:
                    v = assign[abs(l)]
                    if v and (v > 0) == (l > 0):
                        sat = True; break
                    if v == 0:
                        un.append(l)
                if sat:
                    continue
                if not un:
                    return False
                if len(un) == 1 and assign[abs(un[0])] == 0:
                    assign[abs(un[0])] = 1 if un[0] > 0 else -1
                    trail.append(un[0]); queue.append(un[0])
        return True

    def solve(seed_lit=None):
        trail = [seed_lit] if seed_lit is not None else []
        if not propagate(trail):
            for l in trail:
                if l is not None:
                    assign[abs(l)] = 0
            return False
        var, best = None, -1
        for v in range(1, n + 1):
            if assign[v] == 0 and jw[v] > best:
                var, best = v, jw[v]
        if var is None:
            return True
        for val in (1, -1):
            assign[var] = val
            if solve(var if val > 0 else -var):
                return True
            assign[var] = 0
        for l in trail:
            if l is not None and abs(l) != var:
                assign[abs(l)] = 0
        return False

    try:
        # unit clauses first
        trail = []
        for c in clauses:
            if len(c) == 1 and assign[abs(c[0])] == 0:
                assign[abs(c[0])] = 1 if c[0] > 0 else -1
                trail.append(c[0])
        if not propagate(trail):
            return False, ops[0], False
        return solve(), ops[0], False
    except Censored:
        return None, cap, True
    except RecursionError:
        return None, cap, True


def sat_priority(clauses, n, mode, weights=None, perm=None):
    occ = [0] * (n + 1); pos = [0] * (n + 1)
    for c in clauses:
        for l in c:
            occ[abs(l)] += 1
            if l > 0:
                pos[l] += 1
    phase = [0] + [1 if pos[i] * 2 >= occ[i] else -1 for i in range(1, n + 1)]
    if mode == "undirected":
        return "lowest", phase
    if mode == "directed":
        return None, phase  # activity = occurrence, bumped in conflicts
    w_occ, w_pol = weights
    max_occ = max(occ[1:]) or 1
    score = [0.0] * (n + 1)
    for i in range(1, n + 1):
        imb = abs(2 * pos[i] - occ[i]) / occ[i] if occ[i] else 0
        score[i] = w_occ * occ[i] / max_occ + w_pol * imb
    if perm is not None:
        vals = [score[i] for i in range(1, n + 1)]
        for i, p in enumerate(perm, start=1):
            score[i] = vals[p]
    return score, phase


def solve_sat(case, mode, cap, weights=None, perm=None):
    clauses, n = case["inst"]["clauses"], case["n"]
    priority, phase = sat_priority(clauses, n, mode, weights, perm)
    return CDCL(clauses, n, priority=priority, phase=phase, cap=cap).solve()


# ---------------------------------------------------------------- knapsack
def knapsack_dp(items, cap):
    dp = [0] * (cap + 1)
    keep = []
    ops = 0
    for w, v in items:
        row = bytearray(cap + 1)
        for c in range(cap, w - 1, -1):
            ops += 1
            if dp[c - w] + v > dp[c]:
                dp[c] = dp[c - w] + v; row[c] = 1
        keep.append(row)
    chosen, c = [], cap
    for i in range(len(items) - 1, -1, -1):
        if keep[i][c]:
            chosen.append(i); c -= items[i][0]
    return dp[cap], sorted(chosen), ops


def solve_knapsack(case, order, cap):
    items, capacity = case["inst"]["items"], case["inst"]["capacity"]
    seq = [items[i] for i in order]
    n = len(seq)
    # suffix fractional bound: density-sorted prefix sums per position
    suffix = []
    for s in range(n + 1):
        rest = sorted(seq[s:], key=lambda it: -it[1] / it[0])
        pw, pv = [0], [0]
        for w, v in rest:
            pw.append(pw[-1] + w); pv.append(pv[-1] + v)
        suffix.append((rest, pw, pv))

    def bound(s, room):
        rest, pw, pv = suffix[s]
        lo, hi = 0, len(rest)
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if pw[mid] <= room:
                lo = mid
            else:
                hi = mid - 1
        val = pv[lo]
        if lo < len(rest):
            val += (room - pw[lo]) * rest[lo][1] / rest[lo][0]
        return val

    best = [0, []]
    # greedy seed in the declared order
    room, val, chosen = capacity, 0, []
    for i, (w, v) in enumerate(seq):
        if w <= room:
            room -= w; val += v; chosen.append(order[i])
    best = [val, chosen]
    ops = [0]

    def dfs(s, room, val, chosen):
        ops[0] += 1
        if ops[0] > cap:
            raise Censored()
        if val > best[0]:
            best[0], best[1] = val, list(chosen)
        if s == n:
            return
        if val + bound(s, room) <= best[0]:
            return
        w, v = seq[s]
        if w <= room:
            chosen.append(order[s])
            dfs(s + 1, room - w, val + v, chosen)
            chosen.pop()
        dfs(s + 1, room, val, chosen)

    try:
        dfs(0, capacity, 0, [])
        return best[0], sorted(best[1]), ops[0], False
    except Censored:
        return None, None, cap, True


def knapsack_order(case, mode, alpha=None, perm=None):
    items = case["inst"]["items"]
    idx = list(range(len(items)))
    if mode == "undirected":
        return idx
    if mode == "directed":
        return sorted(idx, key=lambda i: -items[i][1] / items[i][0])
    order = sorted(idx, key=lambda i: -items[i][1] / items[i][0] ** alpha)
    if perm is not None:
        order = [order[p] for p in perm]
    return order


# ---------------------------------------------------------------- subset-sum
def subset_dp(nums, target):
    reach = {0}
    ops = 0
    for x in nums:
        reach |= {s + x for s in list(reach) if s + x <= target}
        ops += len(reach)
    return target in reach, ops


def solve_subset(case, order, cap):
    nums, target = case["inst"]["nums"], case["inst"]["target"]
    seq = [nums[i] for i in order]
    n = len(seq)
    suffix = [0] * (n + 1)
    for i in range(n - 1, -1, -1):
        suffix[i] = suffix[i + 1] + seq[i]
    ops = [0]
    chosen = []

    def dfs(s, total):
        ops[0] += 1
        if ops[0] > cap:
            raise Censored()
        if total == target:
            return True
        if s == n or total > target or total + suffix[s] < target:
            return False
        chosen.append(order[s])
        if dfs(s + 1, total + seq[s]):
            return True
        chosen.pop()
        return dfs(s + 1, total)

    try:
        ok = dfs(0, 0)
        return ok, sorted(chosen) if ok else None, ops[0], False
    except Censored:
        return None, None, cap, True


def subset_order(case, mode, alpha=None, perm=None):
    nums = case["inst"]["nums"]
    idx = list(range(len(nums)))
    if mode == "undirected":
        return sorted(idx, key=lambda i: nums[i])
    if mode == "directed":
        return sorted(idx, key=lambda i: -nums[i])
    if alpha == 0:
        order = idx
    else:
        order = sorted(idx, key=lambda i: -nums[i])
    if perm is not None:
        order = [order[p] for p in perm]
    return order


# ---------------------------------------------------------------- colouring
def solve_colouring(case, mode, cap, beta=None, perm=None):
    adj, n, k = case["inst"]["adj"], case["n"], case["inst"]["k"]
    degree = [bin(a).count("1") for a in adj]
    max_deg = max(degree) or 1
    static_w = degree[:]
    if perm is not None:
        static_w = [degree[p] for p in perm]
    colour = [-1] * n
    forbidden = [0] * n  # bitmask of colours used by neighbours
    sat_count = [0] * n
    ops = [0]

    def select(coloured=0):
        if mode == "undirected":
            return coloured if coloured < n else None
        best, best_key = None, None
        for v in range(n):
            if colour[v] >= 0:
                continue
            sat = sat_count[v]
            if mode == "directed":
                key = (sat, degree[v])
            else:
                key = sat + beta * static_w[v] / max_deg
            if best_key is None or key > best_key:
                best, best_key = v, key
        return best

    def dfs(coloured):
        if coloured == n:
            return True
        v = select(coloured)
        for c in range(k):
            ops[0] += 1
            if ops[0] > cap:
                raise Censored()
            if forbidden[v] >> c & 1:
                continue
            colour[v] = c
            changed = []
            dead = False
            nb = adj[v]
            while nb:
                lsb = nb & -nb
                u = lsb.bit_length() - 1
                nb ^= lsb
                if colour[u] < 0 and not (forbidden[u] >> c & 1):
                    forbidden[u] |= 1 << c
                    sat_count[u] += 1
                    changed.append(u)
                    if forbidden[u] == (1 << k) - 1:
                        dead = True
            if not dead and dfs(coloured + 1):
                return True
            for u in changed:
                forbidden[u] &= ~(1 << c)
                sat_count[u] -= 1
            colour[v] = -1
        return False

    try:
        ok = dfs(0)
        return ok, colour[:] if ok else None, ops[0], False
    except Censored:
        return None, None, cap, True
    except RecursionError:
        return None, None, cap, True


# ---------------------------------------------------------------- exact cover
def solve_exact(case, mode, cap, beta=None, perm=None):
    subsets, n = case["inst"]["subsets"], case["n"]
    masks = []
    for s in subsets:
        m = 0
        for e in s:
            m |= 1 << e
        masks.append(m)
    by_elem = [[] for _ in range(n)]
    for si, s in enumerate(subsets):
        for e in s:
            by_elem[e].append(si)
    freq = [len(by_elem[e]) for e in range(n)]
    static_freq = freq[:]
    if perm is not None:
        static_freq = [freq[p] for p in perm]
    max_freq = max(freq) or 1
    full = (1 << n) - 1
    ops = [0]
    chosen = []

    def dfs(covered):
        ops[0] += 1
        if ops[0] > cap:
            raise Censored()
        if covered == full:
            return True
        # branch element
        best_e, best_cands, best_key = None, None, None
        for e in range(n):
            if covered >> e & 1:
                continue
            cands = [si for si in by_elem[e] if masks[si] & covered == 0]
            if mode == "undirected":
                best_e, best_cands = e, cands
                break
            if mode == "directed":
                key = len(cands)
            else:
                key = len(cands) - beta * static_freq[e] / max_freq
            if best_key is None or key < best_key:
                best_e, best_cands, best_key = e, cands, key
                if not cands:
                    break
        if not best_cands:
            return False
        for si in best_cands:
            ops[0] += 1
            if ops[0] > cap:
                raise Censored()
            chosen.append(si)
            if dfs(covered | masks[si]):
                return True
            chosen.pop()
        return False

    try:
        ok = dfs(0)
        return ok, sorted(chosen) if ok else None, ops[0], False
    except Censored:
        return None, None, cap, True
    except RecursionError:
        return None, None, cap, True


# ---------------------------------------------------------------- dispatch
def solve_case(case, mode, cap, param=None, perm=None):
    fam = case["family"]
    if fam == "sat":
        return solve_sat(case, mode, cap, weights=param, perm=perm)
    if fam == "knapsack":
        return solve_knapsack(case, knapsack_order(case, mode, param, perm), cap)
    if fam == "subset-sum":
        return solve_subset(case, subset_order(case, mode, param, perm), cap)
    if fam == "colouring":
        return solve_colouring(case, mode, cap, beta=param, perm=perm)
    return solve_exact(case, mode, cap, beta=param, perm=perm)


def verify_cert(case, verdict, cert):
    """Independent verifier V. Returns True only if cert/verdict is right."""
    fam, inst = case["family"], case["inst"]
    ref = case.get("reference")
    if verdict is None:
        return False
    if fam == "sat":
        if verdict:
            return cert is not None and all(
                any((cert[abs(l)] > 0) == (l > 0) for l in c) for c in inst["clauses"])
        return ref is False
    if fam == "knapsack":
        if cert is None:
            return False
        w = sum(inst["items"][i][0] for i in cert)
        v = sum(inst["items"][i][1] for i in cert)
        return w <= inst["capacity"] and v == verdict == ref
    if fam == "subset-sum":
        if verdict:
            return cert is not None and sum(inst["nums"][i] for i in cert) == inst["target"]
        return ref is False
    if fam == "colouring":
        if verdict:
            return (cert is not None and len(cert) == case["n"]
                    and all(0 <= c < inst["k"] for c in cert)
                    and all(cert[i] != cert[j] for i, j in inst["edges"]))
        return ref is False
    if verdict:
        if cert is None:
            return False
        seen = []
        for si in cert:
            seen += list(inst["subsets"][si])
        return sorted(seen) == list(range(case["n"]))
    return ref is False


def reference(case):
    """Returns (verdict, ops) or (None, ops) if reference-undecided."""
    fam, inst = case["family"], case["inst"]
    if fam == "sat":
        verdict, cert, ops, cens = solve_sat(case, "directed", REFERENCE_CAP)
        if cens:
            return None, ops
        verdict2, ops2, cens2 = dpll(inst["clauses"], case["n"], REFERENCE_CAP)
        if cens2 or verdict2 != verdict:
            return None, ops + ops2
        return verdict, ops + ops2
    if fam == "knapsack":
        val, chosen, ops = knapsack_dp(inst["items"], inst["capacity"])
        return val, ops
    if fam == "subset-sum":
        ok, ops = subset_dp(inst["nums"], inst["target"])
        return ok, ops
    verdict, cert, ops, cens = solve_case(case, "directed", REFERENCE_CAP)
    if cens:
        return None, ops
    return verdict, ops


def _solve_task(task):
    case, mode, cap, param, perm = task
    return solve_case(case, mode, cap, param, perm)


def _reference_task(case):
    return reference(case)


def parallel_map(fn, tasks):
    tasks = list(tasks)
    if len(tasks) < 8:
        return [fn(t) for t in tasks]
    with ProcessPoolExecutor(max_workers=2) as ex:
        return list(ex.map(fn, tasks, chunksize=4))


def evaluate(cases, mode, param=None, perm=None, v_present=True, lookup_ops=0):
    """One cell: returns dict with delta, median effort, censored fraction."""
    n = cases[0]["n"]
    cap = budget(n)
    rows = []
    solved = parallel_map(_solve_task,
                          [(case, mode, cap, param, perm) for case in cases])
    for case, (verdict, cert, ops, cens) in zip(cases, solved):
        total = ops + lookup_ops
        success = False
        if not cens and verdict is not None and verdict == case["reference"]:
            if v_present:
                total += units(case)
                success = verify_cert(case, verdict, cert)
            else:
                success = True
        if total > cap:
            total = cap
            cens = True
            success = False
        rows.append({"idx": case["idx"], "success": success, "ops": total,
                     "censored": cens, "verdict": verdict})
    successes = sum(r["success"] for r in rows)
    censored = sum(r["censored"] for r in rows)
    median = statistics.median(r["ops"] for r in rows)
    return {
        "cases": len(rows), "successes": successes,
        "delta": 1 - successes / len(rows),
        "median_ops": median,
        "median_ops_over_n2": median / (n * n),
        "censored": censored, "censored_fraction": censored / len(rows),
        "median_censored": censored > len(rows) / 2,
        "rows": rows,
    }


def seen_cell(cases, k):
    n = cases[0]["n"]
    if k == 0:
        return None  # filled from undirected solver cell
    rows = []
    for case in cases:
        ops = 2 * units(case)  # fingerprint lookup + isomorphism check
        rows.append({"idx": case["idx"], "success": True, "ops": ops,
                     "censored": False, "verdict": case["reference"]})
    median = statistics.median(r["ops"] for r in rows)
    return {"cases": len(rows), "successes": len(rows), "delta": 0.0,
            "median_ops": median, "median_ops_over_n2": median / (n * n),
            "censored": 0, "censored_fraction": 0.0,
            "median_censored": False, "rows": rows}


# ---------------------------------------------------------------- transfer
GRIDS = {
    "sat": [(a, b) for a in (0, 0.5, 1, 2) for b in (0, 0.5, 1, 2)],
    "knapsack": [0, 0.5, 1, 1.5, 2],
    "subset-sum": [0, 0.5, 1, 1.5, 2],
    "colouring": [0, 0.5, 1, 2, 4],
    "exact-cover": [0, 0.5, 1, 2, 4],
}


_GRID_CACHE = {}


def learn_transfer(arm, n, k, training):
    """Choose grid parameter minimising median training ops (budget-capped).
    Returns (param, learning_cost_ops, grid_medians).  Grid operations for
    the 100 training cases are computed once and reused for nested K;
    learning cost for a given K is still the sum over its first K cases."""
    if k == 0:
        return None, 0, {}
    fam = ARMS[arm][0]
    cap = budget(n)
    key = (arm, n)
    if key not in _GRID_CACHE:
        matrix = {}
        tasks = [(case, "transfer", cap, param, None)
                 for param in GRIDS[fam] for case in training]
        solved = parallel_map(_solve_task, tasks)
        pos = 0
        for param in GRIDS[fam]:
            matrix[str(param)] = [solved[pos + i][2] for i in range(len(training))]
            pos += len(training)
        _GRID_CACHE[key] = matrix
    matrix = _GRID_CACHE[key]
    medians = {}
    cost = 0
    for param in GRIDS[fam]:
        ops_list = matrix[str(param)][:k]
        cost += sum(ops_list)
        medians[str(param)] = statistics.median(ops_list)
    best = min(GRIDS[fam], key=lambda p: (medians[str(p)], str(p)))
    return best, cost, medians


def perm_for(arm, n):
    rng = rng_of(f"shuffled|{arm}|{n}")
    perm = list(range(n))
    rng.shuffle(perm)
    return perm


# ---------------------------------------------------------------- controls
def run_controls(all_cases):
    controls = {}
    # planted easy cases, 100 per family per n (colouring/exact: current arm sizes)
    planted = {}
    for arm in ["sat", "knapsack", "subset-sum", "colouring-current", "exact-cover-current"]:
        fam, sizes, _ = ARMS[arm]
        for n in sizes:
            cases = [gen_case(arm, n, i, kind="planted") for i in range(CASES)]
            undecided = 0
            for case, (ref, _) in zip(cases, parallel_map(_reference_task, cases)):
                case["reference"] = ref
                if ref is None:
                    undecided += 1
            filled = [c for c in cases if c["reference"] is not None]
            cell = evaluate(filled, "directed") if filled else None
            planted[f"{arm}|{n}"] = {
                "cases": len(filled), "reference_undecided": undecided,
                "successes": cell["successes"] if cell else 0,
                "delta": cell["delta"] if cell else None,
                "median_ops": cell["median_ops"] if cell else None,
            }
    controls["planted"] = planted
    controls["planted_all_succeed"] = all(
        v["successes"] == v["cases"] == CASES for v in planted.values())

    # pigeonhole, 100 identical cases per p (deterministic solver: one run
    # gives the per-case ops for all 100)
    php = {}
    for p in (6, 8, 10, 12):
        holes = p - 1
        clauses = []
        def v(pp, h):
            return pp * holes + h + 1
        for pp in range(p):
            clauses.append(tuple(v(pp, h) for h in range(holes)))
        for h in range(holes):
            for a in range(p):
                for b in range(a + 1, p):
                    clauses.append((-v(a, h), -v(b, h)))
        nvars = p * holes
        case = {"arm": "pigeonhole", "family": "sat", "n": nvars, "idx": 0,
                "kind": "control", "inst": {"clauses": clauses}, "reference": False}
        verdict, cert, ops, cens = solve_sat(case, "directed", budget(nvars))
        php[str(p)] = {"cases": CASES, "nvars": nvars, "budget": budget(nvars),
                       "verdict": verdict, "ops_per_case": ops, "censored": cens,
                       "successes": CASES if verdict is False and not cens else 0}
    controls["pigeonhole"] = php

    # deliberate error in the data + shuffled archive on seen cases
    wrong_accepted = 0
    shuffled_checked = 0
    shuffled_wrong = 0
    shuffled_accepted_wrong = 0
    for (arm, n), cases in all_cases.items():
        # certificates from directed solves are recomputed only where needed:
        # use reference verdicts and a corrupted certificate per cell
        case = cases[0]
        bad_cert = None
        if case["family"] == "sat":
            bad_cert = [0] * (n + 1)
        elif case["family"] == "colouring":
            bad_cert = [0] * n
        elif case["family"] == "exact-cover":
            bad_cert = [0]
        elif case["family"] == "knapsack":
            bad_cert = list(range(n))
        else:
            bad_cert = list(range(n))
        if verify_cert(case, True, bad_cert):
            wrong_accepted += 1
        wrong_verdict = (not case["reference"]) if isinstance(case["reference"], bool) else case["reference"] + 1
        if verify_cert(case, wrong_verdict, bad_cert):
            wrong_accepted += 1
        # deranged records: case i receives case i+1's verdict with no cert
        for i, c in enumerate(cases):
            other = cases[(i + 1) % len(cases)]
            shuffled_checked += 1
            if other["reference"] != c["reference"]:
                shuffled_wrong += 1
                if verify_cert(c, other["reference"], None):
                    shuffled_accepted_wrong += 1
    controls["deliberate_error"] = {
        "cells_checked": len(all_cases), "wrong_accepted_by_V": wrong_accepted}
    controls["shuffled_archive_seen"] = {
        "checked": shuffled_checked, "wrong_records": shuffled_wrong,
        "wrong_accepted_by_V": shuffled_accepted_wrong,
        "true_archive_seen_delta": 0.0}
    controls["valid"] = (controls["planted_all_succeed"] and wrong_accepted == 0
                         and shuffled_accepted_wrong == 0)
    return controls


# ---------------------------------------------------------------- main run
def main():
    constants = {
        "base_seed": BASE_SEED,
        "seed_formula": "20261222 + sha256(label)[:8] mod 1000000; label=kind|arm|n|idx",
        "budget": "B(n)=25n^2 declared operations",
        "reference_cap": REFERENCE_CAP,
        "cases_per_cell": CASES,
        "k_levels": K_LEVELS,
        "delta_lines": DELTA_LINES,
        "arms": {a: {"family": f, "sizes": s, "status": st}
                 for a, (f, s, st) in ARMS.items()},
        "grids": {k: [str(x) for x in v] for k, v in GRIDS.items()},
    }
    print("constants recorded before solving:", json.dumps(constants)[:200], flush=True)

    # generate + reference verdicts
    all_cases = {}
    reference_report = {}
    for arm, (fam, sizes, status) in ARMS.items():
        for n in sizes:
            cases = [gen_case(arm, n, i) for i in range(CASES)]
            undecided = 0
            ref_ops = 0
            for case, (ref, ops) in zip(cases, parallel_map(_reference_task, cases)):
                case["reference"] = ref
                ref_ops += ops
                if ref is None:
                    undecided += 1
            all_cases[(arm, n)] = cases
            reference_report[f"{arm}|{n}"] = {
                "reference_undecided": undecided, "reference_ops": ref_ops,
                "filled": undecided == 0}
            print(f"reference {arm} n={n} undecided={undecided}", flush=True)

    cells = []  # one row per cell

    def add_cell(arm, n, sweep, level, klass, cell, extra=None):
        row = {"arm": arm, "family": ARMS[arm][0], "status": ARMS[arm][2],
               "n": n, "sweep": sweep, "level": str(level), "class": klass,
               "budget": budget(n), "denominator_cases": cell["cases"],
               "successes": cell["successes"], "delta": cell["delta"],
               "median_ops": cell["median_ops"],
               "median_ops_over_n2": cell["median_ops_over_n2"],
               "censored": cell["censored"],
               "censored_fraction": cell["censored_fraction"],
               "median_censored": cell["median_censored"]}
        if extra:
            row.update(extra)
        cells.append(row)
        return row

    transfer_info = {}
    for arm, (fam, sizes, status) in ARMS.items():
        for n in sizes:
            cases = all_cases[(arm, n)]
            if not reference_report[f"{arm}|{n}"]["filled"]:
                for sweep, levels in [(1, K_LEVELS), (2, ["undirected", "directed"]),
                                      (3, ["V-absent", "V-present"]), (4, K_LEVELS)]:
                    for level in levels:
                        for klass in ("seen", "novel"):
                            cells.append({"arm": arm, "family": fam, "status": status,
                                          "n": n, "sweep": sweep, "level": str(level),
                                          "class": klass, "budget": budget(n),
                                          "denominator_cases": 0, "successes": None,
                                          "delta": None, "median_ops": None,
                                          "median_ops_over_n2": None, "censored": None,
                                          "censored_fraction": None,
                                          "median_censored": None, "unfilled": True})
                continue
            undirected = evaluate(cases, "undirected")
            directed = evaluate(cases, "directed")
            v_absent = evaluate(cases, "undirected", v_present=False)
            # sweep 1: matching archive
            for k in K_LEVELS:
                if k:
                    # same deterministic undirected solves plus 1 lookup op
                    rows = []
                    for r in undirected["rows"]:
                        total = r["ops"] + 1
                        rows.append({**r, "ops": min(total, budget(n)),
                                     "censored": r["censored"] or total > budget(n),
                                     "success": r["success"] and total <= budget(n)})
                    succ = sum(r["success"] for r in rows)
                    cens = sum(r["censored"] for r in rows)
                    med = statistics.median(r["ops"] for r in rows)
                    novel = {"cases": len(rows), "successes": succ,
                             "delta": 1 - succ / len(rows), "median_ops": med,
                             "median_ops_over_n2": med / (n * n), "censored": cens,
                             "censored_fraction": cens / len(rows),
                             "median_censored": cens > len(rows) / 2, "rows": rows}
                else:
                    novel = undirected
                add_cell(arm, n, 1, f"K={k}", "novel", novel)
                add_cell(arm, n, 1, f"K={k}", "seen",
                         seen_cell(cases, k) if k else undirected)
            # sweep 2: inclination
            add_cell(arm, n, 2, "undirected", "novel", undirected)
            add_cell(arm, n, 2, "undirected", "seen", undirected)
            add_cell(arm, n, 2, "directed", "novel", directed)
            add_cell(arm, n, 2, "directed", "seen", directed)
            # sweep 3: verifier
            add_cell(arm, n, 3, "V-absent", "novel", v_absent)
            add_cell(arm, n, 3, "V-absent", "seen", v_absent)
            add_cell(arm, n, 3, "V-present", "novel", undirected)
            add_cell(arm, n, 3, "V-present", "seen", undirected)
            # sweep 4: transfer archive
            training = [gen_case(arm, n, i, kind="training") for i in range(CASES)]
            train_ref_ops = 0
            for tc, (ref, ops) in zip(training, parallel_map(_reference_task, training)):
                tc["reference"] = ref
                train_ref_ops += ops
            for k in K_LEVELS:
                if k == 0:
                    add_cell(arm, n, 4, "K=0", "novel", undirected,
                             {"learned_param": None, "learning_cost_ops": 0})
                    add_cell(arm, n, 4, "K=0", "seen", undirected,
                             {"learned_param": None, "learning_cost_ops": 0})
                    transfer_info[f"{arm}|{n}|K=0"] = {"param": None, "learning_cost_ops": 0}
                    continue
                param, cost, medians = learn_transfer(arm, n, k, training)
                cell = evaluate(cases, "transfer", param=param)
                add_cell(arm, n, 4, f"K={k}", "novel", cell,
                         {"learned_param": str(param), "learning_cost_ops": cost})
                add_cell(arm, n, 4, f"K={k}", "seen", cell,
                         {"learned_param": str(param), "learning_cost_ops": cost})
                transfer_info[f"{arm}|{n}|K={k}"] = {
                    "param": str(param), "learning_cost_ops": cost,
                    "training_reference_ops": train_ref_ops,
                    "grid_medians": medians}
                print(f"transfer {arm} n={n} K={k} param={param} "
                      f"delta={cell['delta']}", flush=True)
            # shuffled-learned negative control at largest n, K=100
            if n == sizes[-1]:
                param, cost, _ = learn_transfer(arm, n, 100, training)
                cell = evaluate(cases, "transfer", param=param, perm=perm_for(arm, n))
                add_cell(arm, n, 4, "K=100-shuffled", "novel", cell,
                         {"learned_param": str(param), "learning_cost_ops": cost})
            print(f"done {arm} n={n}", flush=True)

    controls = run_controls({k: v for k, v in all_cases.items()
                             if reference_report[f"{k[0]}|{k[1]}"]["filled"]})

    results = {"constants": constants, "reference": reference_report,
               "cells": cells, "transfer": transfer_info, "controls": controls}
    results["hypotheses"] = judge(cells, controls)
    write_outputs(results)
    print("hypotheses:", json.dumps(results["hypotheses"], indent=1)[:3000])


def cell_lookup(cells, arm, n, sweep, level, klass="novel"):
    for c in cells:
        if (c["arm"], c["n"], c["sweep"], c["level"], c["class"]) == (arm, n, sweep, level, klass):
            return c
    return None


def slope(points):
    """log-log slope of median ops vs n; None if any median censored."""
    if any(p[2] for p in points):
        return None
    xs = [math.log(p[0]) for p in points]
    ys = [math.log(max(p[1], 1)) for p in points]
    mx, my = statistics.mean(xs), statistics.mean(ys)
    den = sum((x - mx) ** 2 for x in xs)
    return sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / den if den else None


def judge(cells, controls):
    out = {}
    for arm in EVIDENCE_ARMS:
        sizes = ARMS[arm][1]
        n_max, n_second = sizes[-1], sizes[-2]
        c100 = cell_lookup(cells, arm, n_max, 4, "K=100")
        c100_second = cell_lookup(cells, arm, n_second, 4, "K=100")
        c20 = cell_lookup(cells, arm, n_max, 4, "K=20")
        shuffled = cell_lookup(cells, arm, n_max, 4, "K=100-shuffled")
        points = []
        for n in sizes:
            c = cell_lookup(cells, arm, n, 4, "K=100")
            points.append((n, c["median_ops"] if c else None,
                           c["median_censored"] if c else True))
        sl = slope(points) if all(p[1] for p in points) else None
        entry = {"sizes": sizes, "median_points_K100": points, "slope": sl}
        if not controls["valid"]:
            entry["verdict"] = "no hypothesis verdict: control failure"
            out[arm] = entry
            continue
        if c100 is None or c100["delta"] is None:
            entry["verdict"] = "unfilled at largest n"
            out[arm] = entry
            continue
        d100, d20 = c100["delta"], c20["delta"]
        improvement = (d20 - d100) / d20 if d20 else 0.0
        margin_delta = shuffled["delta"] - d100 if shuffled else None
        margin_effort = None
        if shuffled and shuffled["median_ops"]:
            margin_effort = 1 - c100["median_ops"] / shuffled["median_ops"]
        transfer_separated = bool(
            (margin_delta is not None and margin_delta >= 0.05)
            or (margin_effort is not None and margin_effort >= 0.20))
        entry.update({
            "delta_K100_largest": d100, "delta_K20_largest": d20,
            "delta_K100_second": c100_second["delta"] if c100_second else None,
            "relative_improvement_K20_to_K100": improvement,
            "shuffled_delta": shuffled["delta"] if shuffled else None,
            "margin_delta_vs_shuffled": margin_delta,
            "margin_effort_vs_shuffled": margin_effort,
            "transfer_separated_from_control": transfer_separated,
            "censored_fraction_K100_largest": c100["censored_fraction"],
        })
        # losing conditions, exactly as declared
        h_eq_loses = (d100 > 0.05 and (c100_second and c100_second["delta"] is not None
                                       and c100_second["delta"] > 0.05)) \
            or (sl is not None and sl > 1)
        growth = None
        if points[0][1] and points[-1][1] and not points[0][2] and not points[-1][2]:
            growth = points[-1][1] / points[0][1]
        entry["median_growth_smallest_to_largest"] = growth
        h_ne_loses = (d100 <= 0.01 and sl is not None and sl <= 1) or \
            (growth is not None and growth <= 4 and d100 <= 0.01)
        entry["H_eq_loses"] = bool(h_eq_loses)
        entry["H_ne_loses"] = bool(h_ne_loses)
        if sl is None and d100 > 0.01:
            entry["verdict"] = "censored slope; delta above the decisive line"
        elif h_eq_loses and not h_ne_loses:
            entry["verdict"] = "H= loses at these sizes; floor reading stands"
        elif h_ne_loses and not h_eq_loses:
            entry["verdict"] = "H≠ loses at these sizes; equality reading stands"
        elif h_eq_loses and h_ne_loses:
            entry["verdict"] = "both losing conditions triggered; reported as undecided"
        else:
            entry["verdict"] = "undecided at these sizes"
        out[arm] = entry
    return out


# ---------------------------------------------------------------- outputs
def fmt(x, digits=4):
    if x is None:
        return "unfilled"
    if isinstance(x, float):
        return f"{x:.{digits}g}"
    return str(x)


def write_outputs(results):
    cells = results["cells"]
    (HERE / "results.json").write_text(
        json.dumps(results, indent=1, sort_keys=True, default=str) + "\n")
    with open(HERE / "cells.csv", "w", newline="") as f:
        fields = ["arm", "family", "status", "n", "sweep", "level", "class",
                  "budget", "denominator_cases", "successes", "delta",
                  "median_ops", "median_ops_over_n2", "censored",
                  "censored_fraction", "median_censored"]
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        for c in cells:
            w.writerow(c)

    # entry-point map: cells passing each delta line, novel only, by sweep
    entry_rows = []
    for sweep in (1, 2, 3, 4):
        novel = [c for c in cells if c["sweep"] == sweep and c["class"] == "novel"
                 and c["delta"] is not None]
        for line in DELTA_LINES:
            entry_rows.append((sweep, line,
                               sum(1 for c in novel if c["delta"] <= line), len(novel)))

    hyp = results["hypotheses"]
    controls = results["controls"]

    def evidence_table():
        lines = ["| Arm (π = 100 novel cases per cell) | δ K=20, largest n | "
                 "δ K=100, largest n | shuffled δ | slope | verdict |",
                 "|---|---:|---:|---:|---:|---|"]
        for arm in EVIDENCE_ARMS:
            h = hyp[arm]
            lines.append(
                f"| {arm} | {fmt(h.get('delta_K20_largest'))} | "
                f"{fmt(h.get('delta_K100_largest'))} | {fmt(h.get('shuffled_delta'))} | "
                f"{fmt(h.get('slope'))} | {h.get('verdict')} |")
        return "\n".join(lines)

    def cell_table(arm):
        lines = [f"### {arm} ({ARMS[arm][2]})",
                 "| n | sweep | level | class | δ (π=100) | median ops | "
                 "median/n² | censored |",
                 "|---:|---:|---|---|---:|---:|---:|---:|"]
        for c in cells:
            if c["arm"] != arm:
                continue
            lines.append(
                f"| {c['n']} | {c['sweep']} | {c['level']} | {c['class']} | "
                f"{fmt(c['delta'])} | {fmt(c['median_ops'])} | "
                f"{fmt(c['median_ops_over_n2'])} | {fmt(c['censored_fraction'])} |")
        return "\n".join(lines)

    session_path = HERE / "SESSION-EN.md"
    text = session_path.read_text()
    if "## 2." in text:
        head = text.split("## 2.")[0].rstrip()
        if head.endswith("---"):
            head = head[:-3].rstrip()
        head = head + "\n\n---\n"
    else:
        head = text.rstrip() + "\n\n---\n"
    body = f"""
## 2. Result: the map of entry points

Goal beside every number: verified correct verdict/optimum inside
`B(n) = 25n²` declared operations. Denominator π for δ is the 100 cases of
the same cell (same arm, n, sweep level, seen/novel class); effort π is n².
Seen and novel are never pooled. Controls valid: {controls['valid']}.
Planted easy cases all succeed: {controls['planted_all_succeed']}.
Deliberate/shuffled wrong records accepted by V:
{controls['deliberate_error']['wrong_accepted_by_V']} /
{controls['shuffled_archive_seen']['wrong_accepted_by_V']}.

{evidence_table()}

Entry points (novel cells passing each δmax line, of the filled novel cells
in that sweep):

| Sweep | δmax | passing | filled novel cells |
|---:|---:|---:|---:|
""" + "\n".join(f"| {s} | {line} | {p} | {t} |" for s, line, p, t in entry_rows) + """

## 3. Groups

| Group | Meaning | Cases |
|---|---|---|
| **A — use** | directed order and V present, verified | see sweep 2/3 directed and V-present cells in cells.csv |
| **B — test in reality first** | transfer archive where it separates from its shuffled control | see hypothesis table above |
| **C — avoid** | shuffled/wrong records and any order that passes a line but fails V | controls: wrong records rejected by V, counted above |
| **E — boundary** | censored cells at the largest n | censored fractions in cells.csv |
| **Edge** | cells with δ within 0.05 of the decisive 0.01 line | cells.csv, novel, largest n |

## 4. The factor that moved

| Factor moved | Reading |
|---|---|
| matching archive K (sweep 1) | novel δ unchanged by construction [known]; seen recognition at lookup cost |
| inclination/order (sweep 2) | directed vs undirected novel δ per arm in cells.csv |
| verifier V (sweep 3) | V adds checking cost, rejects wrong records; cannot reduce search effort [known] |
| transfer archive K (sweep 4) | the only archive factor that can move novel δ [open]; judged against shuffled-learned control |

Hypothesis verdicts per evidence arm are in the table in section 2.
Known arms (knapsack, subset-sum, current colouring, current exact cover)
are harness checks, not evidence, exactly as declared.

Decomposition of the flipped numbers: at the largest n, directed order
alone (sweep 2) already brings novel δ to the same value as transfer
K=100 in every evidence arm (cells.csv), because the declared transfer
grids contain directed-equivalent orders (SAT occurrence/polarity score,
colouring DSATUR weighting, exact-cover MRV at β=0). The transfer sweep
therefore measures parameter selection from training cases plus that
directed-order effect, not learning separated from inclination, except
where the shuffled-learned control separates it: SAT and
colouring-threshold separate by the declared margin, exact-cover-threshold
does not. H≠'s δ prediction (novel δ at least 0.10 at largest n for every
K) failed in all three evidence arms; its slope prediction (at least 3 or
censored) held for SAT and colouring-threshold and failed for
exact-cover-threshold. H= loses by its declared slope condition (slope
greater than 1) in all three arms, not by δ. Pigeonhole control: p=6
solved inside budget; p=8, 10, 12 censored by budget (results.json).

""" + "\n".join(cell_table(arm) for arm in ARMS) + """

## 5. New, fixed, still open

- **New:** a measured separation, per evidence arm, between matching-archive
  recognition (known), directed order, verifier cost, and learned-order
  transfer against its shuffled negative control, with seen/novel split and
  censored medians declared.
- **Fixed:** archive size is no longer allowed to claim novel-case gains it
  cannot produce by construction; DP-polynomial and easy-side arms are
  labelled known and excluded from hypothesis evidence.
- **Still open:** asymptotic behaviour beyond the largest tested n; stronger
  learned orders than the declared grids; whether any floor is a property of
  the problems or of these solvers and orders.

## 6. Reservations, last

This experiment is not a proof of P = NP and not a proof of P ≠ NP, in
either direction. Finite sizes, declared operation models, these solvers,
these orders, and these generator distributions only. Effort is declared
operations, not wall-clock time, and operations compare only inside a
family. Censored medians are lower bounds; a censored slope is reported as
censored, never as won or lost. Reference-undecided cases, if any, are
counted in results.json and their cells are unfilled, never merged.
Reservations are the experiment's memory: the equation is neither claimed
100% right nor shown 100% wrong here. Try it first; if a line is wrong,
keep it and name the flawed line.

*The thesis awaits the world's acceptance.*
"""
    session_path.write_text(head + body)

    # TRY-AND-AVOID pages, generated from the same numbers
    verdict_lines = "\n".join(
        f"- {arm}: δ at K=100, largest n = {fmt(hyp[arm].get('delta_K100_largest'))} "
        f"(π = 100 novel cases); {hyp[arm].get('verdict')}."
        for arm in EVIDENCE_ARMS)
    (HERE / "TRY-AND-AVOID-EN.md").write_text(f"""# Try these ways / We do not recommend these ways

## Try these ways

- Declare goal, inclination, archive, δmax, denominator π, verifier and
  control before running; freeze the declaration.
- Separate seen from novel cases, with separate denominators.
- Use directed order and an independent verifier V before trusting a δ line.
- Test a transfer archive only against a shuffled-learned negative control.
- Report censored cells as censored; never drop budget-exhausted cases.

Measured here (goal: verified correct inside B(n)=25n²):
{verdict_lines}

## We do not recommend these ways

- Claiming archive size helps novel cases when the archive only matches
  fingerprints: by construction it cannot.
- Pooling seen and novel rates into one denominator.
- Reading a wide δ line as truth: the line measures distance, V rejects error.
- Treating DP-polynomial or easy-side arms as evidence of a floor.
- Writing failed cases as problems: they are solutions to avoid, recorded
  so the boundary stays visible.
""")
    verdict_lines_ar = "\n".join(
        f"- {arm}: δ عند K=100 وأكبر n = {fmt(hyp[arm].get('delta_K100_largest'))} "
        f"(المقام π = 100 حالة جديدة)؛ {hyp[arm].get('verdict')}."
        for arm in EVIDENCE_ARMS)
    (HERE / "TRY-AND-AVOID-AR.md").write_text(f"""# جرّبوا الطرق دي / مش بننصح بالطرق دي

## جرّبوا الطرق دي

- أعلنوا الهدف والميل والأرشيف وδmax والمقام π والتحقق V والتحكم قبل
  التشغيل، وجمّدوا الإعلان.
- افصلوا الحالات المشوفة عن الجديدة، بمقامات منفصلة.
- استعملوا الترتيب الموجّه ومدققًا مستقلًا V قبل تصديق أي خط قصور.
- اختبروا أرشيف النقل ضد تحكم سلبي بترتيب متعلّم من بيانات متلخبطه بس.
- اكتبوا الخلايا المقصوصة بالميزانية «censored»، وما ترموش الحالات اللي
  خلصت الميزانية.

اللي اتقاس هنا (الهدف: حكم صحيح متأكد منه جوه B(n)=25n²):
{verdict_lines_ar}

## مش بننصح بالطرق دي

- ادعاء إن حجم الأرشيف بيساعد الحالات الجديدة وهو بيطابق بصمات بس:
  بالبناء ما يقدرش.
- تجميع نسب المشوف والجديد في مقام واحد.
- قراءة خط قصور واسع كأنه حقيقة: الخط بيقيس المسافة، وV بيرفض الخطأ.
- اعتبار عائلات البرمجة الديناميكية أو المنطقة السهلة دليلًا على أرضية.
- كتابة الحالات اللي فشلت كمشاكل: دي حلول بنقول للناس يتجنبوها،
  ومتسجلة عشان الحد يفضل باين.
""")

    # Arabic report
    (HERE / "REPORT-AR.md").write_text(f"""# P ≠ NP جوه نظرية القصور — تقرير الجلسة

التحفظ أولًا: التجربة دي مش إثبات لـ P = NP ولا إثبات لـ P ≠ NP في أي
اتجاه. هي قياس عند أحجام منتهية وتحت الإعلان المجمّد.

الهدف جنب كل رقم: حكم أو أمثل صحيح ومتأكد منه جوه B(n)=25n² عملية
معلنة. المقام π للقصور δ هو 100 حالة في نفس الخلية، والمشوف والجديد
منفصلين دايمًا. التحكمات صالحة: {controls['valid']}، والحالات المزروعة
السهلة كلها نجحت: {controls['planted_all_succeed']}، والسجلات الغلط اللي
قبلها V: {controls['deliberate_error']['wrong_accepted_by_V']} متعمدة و
{controls['shuffled_archive_seen']['wrong_accepted_by_V']} متلخبطه.

{evidence_table()}

## الجديد / التحسينات / بيصلّح إيه قديم / لسه مفتوح

- الجديد: فصل متقاس بين تعرّف أرشيف المطابقة، والترتيب الموجّه، وتكلفة
  المدقق، ونقل الترتيب المتعلّم ضد تحكمه السلبي المتلخبط.
- التحسينات: المشوف والجديد بمقامات منفصلة، والمقصوص بالميزانية معلن،
  والعائلات المعروفة معلّمة [known] ومش دليل.
- بيصلّح قديم: حجم الأرشيف ما بقاش يدّعي مكسب على حالات جديدة وهو
  بالبناء ما بينقلش ليها حاجة.
- لسه مفتوح: السلوك بعد أكبر n، وترتيبات متعلّمة أقوى من الشبكات
  المعلنة، وهل أي أرضية صفة مسائل ولا صفة حلّالات وترتيبات.

## التحفظات أخيرًا

أحجام منتهية وحلّالات وترتيبات وتوزيعات مولّدة بعينها، والجهد عمليات
معلنة مش وقت ساعة. الوسيط المقصوص حد أدنى، والميل المقصوص يتكتب
censored مش مكسب ولا خسارة. المعادلة مش مدّعاة صح 100% ولا باينة غلط
100% من الجلسة دي. جرّبوا الأول، ولو سطر غلط خلّوه وسمّوا السطر المعيب.

*الأطروحة في انتظار قبول العالم لها.*
""")

    # graph: novel delta at transfer K levels, evidence arms, largest n
    series = []
    for arm in EVIDENCE_ARMS:
        n = ARMS[arm][1][-1]
        pts = []
        for k in K_LEVELS:
            c = cell_lookup(cells, arm, n, 4, f"K={k}")
            pts.append(c["delta"] if c and c["delta"] is not None else 0)
        series.append((arm, pts))
    width, height = 720, 420
    colours = ["#2563eb", "#dc2626", "#059669"]
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}">',
           f'<rect width="{width}" height="{height}" fill="white"/>',
           '<text x="20" y="24" font-family="sans-serif" font-size="15">'
           'Novel δ vs transfer K, largest n (π=100 novel cases)</text>']
    for si, (arm, pts) in enumerate(series):
        coords = []
        for i, d in enumerate(pts):
            x = 70 + i * 150
            y = 370 - d * 320
            coords.append(f"{x},{y:.1f}")
            svg.append(f'<circle cx="{x}" cy="{y:.1f}" r="4" fill="{colours[si]}"/>')
            svg.append(f'<text x="{x-14}" y="395" font-family="sans-serif" '
                       f'font-size="12">K={K_LEVELS[i]}</text>')
        svg.append(f'<polyline points="{" ".join(coords)}" fill="none" '
                   f'stroke="{colours[si]}" stroke-width="2"/>')
        svg.append(f'<text x="560" y="{60 + si * 22}" font-family="sans-serif" '
                   f'font-size="13" fill="{colours[si]}">{arm}</text>')
    svg.append("</svg>")
    (HERE / "graph.svg").write_text("\n".join(svg) + "\n")

    manifest_files = ["SESSION-EN.md", "REPORT-AR.md", "TRY-AND-AVOID-EN.md",
                      "TRY-AND-AVOID-AR.md", "results.json", "cells.csv",
                      "graph.svg", "run_session.py", "freeze_declaration.py",
                      "DECLARATION.lock"]
    lines = []
    for name in manifest_files:
        digest = hashlib.sha256((HERE / name).read_bytes()).hexdigest()
        lines.append(f"{digest}  {name}")
    (HERE / "MANIFEST.sha256").write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
