#!/usr/bin/env python3
"""Deficiency 0.01% benchmark.

Deficiency delta = max(value_deficiency, effort_deficiency), where
value_deficiency is error/value gap against the exact optimum or verdict,
and effort_deficiency = max(0, ops/reference_ops - 1).  For SAT and other
decision problems the reference is the best tested complete method on the
same instance; for optimisation it is the exact solver.  A case succeeds
iff delta <= 0.0001 (0.01%), i.e. efficiency >= 99.99%.
SATLIB tarballs are read from a sibling package if present (not
redistributed); generated families always run.  Seed fixed.
"""
import random, json, hashlib, statistics, os, tarfile, sys, time
sys.setrecursionlimit(10000)
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
rng = random.Random(20261222)
NODE_CAP = 20000
FLIP_CAP = 200000

# ---------------- DPLL with inclinations ----------------
def dpll(clauses, n, inclination, seed=0):
    r = random.Random(seed)
    nodes = 0; scans = 0
    pos = [0]*(n+1); neg = [0]*(n+1); jw = [0.0]*(n+1)
    for c in clauses:
        w = 2.0**(-len(c))
        for l in c:
            if l > 0: pos[l] += 1
            else: neg[-l] += 1
            jw[abs(l)] += w
    def solve(assign):
        nonlocal nodes, scans
        nodes += 1
        if nodes > NODE_CAP: raise TimeoutError
        assign = assign[:]
        while True:
            unit = None; conflict = False; allsat = True
            for c in clauses:
                scans += 1
                sat = False; un = []
                for l in c:
                    v = assign[abs(l)]
                    if v == 0: un.append(l)
                    elif (v > 0) == (l > 0): sat = True; break
                if sat: continue
                allsat = False
                if not un: conflict = True; break
                if len(un) == 1: unit = un[0]
            if conflict: return None
            if allsat: return assign
            if unit is None: break
            assign[abs(unit)] = 1 if unit > 0 else -1
        unassigned = [i for i in range(1, n+1) if assign[i] == 0]
        if not unassigned: return assign
        if inclination == 'jw':
            var = max(unassigned, key=lambda i: jw[i])
        elif inclination == 'random':
            var = r.choice(unassigned)
        elif inclination == 'moms':
            # most occurrences in minimum-size unsatisfied clauses
            best = None; score = {}
            for c in clauses:
                scans += 1
                un = [l for l in c if assign[abs(l)] == 0]
                if any((assign[abs(l)] > 0) == (l > 0) for l in c if assign[abs(l)] != 0):
                    continue
                if not un: continue
                if best is None or len(un) < best:
                    best = len(un); score = {}
                if len(un) == best:
                    for l in un: score[abs(l)] = score.get(abs(l), 0) + 1
            var = max(unassigned, key=lambda i: score.get(i, 0))
        elif inclination == 'dynamic-jw':
            djw = [0.0]*(n+1)
            for c in clauses:
                scans += 1
                if any(assign[abs(l)] != 0 and (assign[abs(l)] > 0) == (l > 0) for l in c):
                    continue
                un = [l for l in c if assign[abs(l)] == 0]
                if un:
                    w = 2.0**(-len(un))
                    for l in un: djw[abs(l)] += w
            var = max(unassigned, key=lambda i: djw[i])
        else:
            var = max(unassigned, key=lambda i: pos[i]+neg[i])
        if inclination == 'opposite':
            first = -1 if pos[var] >= neg[var] else 1
        elif inclination == 'random':
            first = r.choice([1, -1])
        else:
            first = 1 if pos[var] >= neg[var] else -1
        for val in (first, -first):
            a2 = assign[:]; a2[var] = val
            res = solve(a2)
            if res is not None: return res
        return None
    try:
        sol = solve([0]*(n+1))
        return (sol is not None), sol, scans, nodes, False
    except TimeoutError:
        return None, None, scans, nodes, True

# ---------------- CDCL (VSIDS + 1UIP learning), optional phase saving ----------------
class CDCL:
    def __init__(self, clauses, n, phase_saving=False):
        self.clauses = [list(c) for c in clauses]; self.n = n
        self.activity = [0.0]*(n+1); self.decisions = 0; self.conflicts = 0
        self.propagations = 0; self.phase_saving = phase_saving
        self.saved_phase = [0]*(n+1)
        for c in clauses:
            for l in c: self.activity[abs(l)] += 1
    def ops(self): return self.propagations + self.decisions
    def solve(self):
        assign = [0]*(self.n+1); trail = []; level = [0]*(self.n+1)
        reason = [None]*(self.n+1); dl = 0; clauses = self.clauses
        def lit_val(l):
            v = assign[abs(l)]; return v if l > 0 else -v
        def propagate():
            changed = True
            while changed:
                changed = False
                for ci, c in enumerate(clauses):
                    self.propagations += 1
                    un = []; sat = False
                    for l in c:
                        v = lit_val(l)
                        if v == 1: sat = True; break
                        if v == 0: un.append(l)
                    if sat: continue
                    if not un: return ci
                    if len(un) == 1:
                        l = un[0]; assign[abs(l)] = 1 if l > 0 else -1
                        level[abs(l)] = dl; reason[abs(l)] = ci; trail.append(l)
                        changed = True
            return None
        while True:
            confl = propagate()
            if confl is not None:
                self.conflicts += 1
                if dl == 0: return False, None
                learnt = list(clauses[confl])
                while True:
                    cur = [l for l in learnt if level[abs(l)] == dl]
                    if len(cur) <= 1: break
                    cand = None
                    for l in reversed(trail):
                        if (l in learnt or -l in learnt) and level[abs(l)] == dl:
                            cand = abs(l); break
                    if cand is None or reason[cand] is None: break
                    rc = clauses[reason[cand]]
                    learnt = list({l for l in learnt if abs(l) != cand} |
                                  {l for l in rc if abs(l) != cand})
                for l in learnt: self.activity[abs(l)] += 1
                clauses.append(learnt)
                levels = sorted({level[abs(l)] for l in learnt if level[abs(l)] < dl},
                                reverse=True)
                bj = levels[0] if levels else 0
                while trail and level[abs(trail[-1])] > bj:
                    l = trail.pop()
                    if self.phase_saving: self.saved_phase[abs(l)] = assign[abs(l)]
                    assign[abs(l)] = 0; level[abs(l)] = 0; reason[abs(l)] = None
                dl = bj; continue
            if all(assign[i] != 0 for i in range(1, self.n+1)):
                return True, assign[:]
            var = max((i for i in range(1, self.n+1) if assign[i] == 0),
                      key=lambda i: self.activity[i])
            dl += 1; self.decisions += 1
            if self.phase_saving and self.saved_phase[var] != 0:
                l = var if self.saved_phase[var] > 0 else -var
            else:
                pos = sum(1 for c in clauses for x in c if x == var)
                neg = sum(1 for c in clauses for x in c if x == -var)
                self.propagations += len(clauses)
                l = var if pos >= neg else -var
            assign[var] = 1 if l > 0 else -1; level[var] = dl
            reason[var] = None; trail.append(l)

# ---------------- WalkSAT (incomplete, SAT witness only) ----------------
def walksat(clauses, n, seed=0, p=0.5):
    r = random.Random(seed)
    assign = [0] + [r.choice([1, -1]) for _ in range(n)]
    occ = [[] for _ in range(n+1)]
    for ci, c in enumerate(clauses):
        for l in c: occ[abs(l)].append(ci)
    def clause_sat(ci):
        return any((assign[abs(l)] > 0) == (l > 0) for l in clauses[ci])
    checks = 0; flips = 0
    unsat = [ci for ci in range(len(clauses)) if not clause_sat(ci)]
    checks += len(clauses)
    while unsat and flips < FLIP_CAP:
        ci = r.choice(unsat)
        cands = [abs(l) for l in clauses[ci]]
        if r.random() < p:
            var = r.choice(cands)
        else:
            best = None; best_break = None
            for var in cands:
                br = 0
                for cj in occ[var]:
                    checks += 1
                    if clause_sat(cj):
                        assign[var] = -assign[var]
                        if not clause_sat(cj): br += 1
                        assign[var] = -assign[var]
                if best_break is None or br < best_break:
                    best_break = br; best = var
            var = best
        assign[var] = -assign[var]; flips += 1
        unsat = [cj for cj in range(len(clauses)) if not clause_sat(cj)]
        checks += len(clauses)
    return (len(unsat) == 0), assign if not unsat else None, checks, flips

def fingerprint(clauses):
    canon = sorted(tuple(sorted(c)) for c in clauses)
    return hashlib.sha256(repr(canon).encode()).hexdigest(), max(1, len(repr(canon))//8)

def parse_cnf(text):
    clauses = []; n = 0
    for line in text.splitlines():
        line = line.strip()
        if not line or line[0] in 'c%': continue
        if line.startswith('p'):
            n = int(line.split()[2]); continue
        nums = [int(x) for x in line.split() if x.lstrip('-').isdigit()]
        if nums and nums[-1] == 0: nums = nums[:-1]
        if nums: clauses.append(nums)
    return n, clauses

def load_satlib(fname, count):
    for base in (os.path.join(ROOT, 'data'),
                 os.path.join(os.path.dirname(ROOT),
                              'sat-unsat-objectives-20261222', 'data')):
        path = os.path.join(base, fname)
        if os.path.exists(path):
            out = []
            with tarfile.open(path) as t:
                names = sorted(m.name for m in t.getmembers() if m.name.endswith('.cnf'))
                step = max(1, len(names)//count)
                for name in names[::step][:count]:
                    n, cls = parse_cnf(t.extractfile(name).read().decode(errors='ignore'))
                    out.append((os.path.basename(name), n, cls))
            return out
    return []

def gen_random(n, ratio, planted=False):
    m = int(n*ratio); cls = []; sol = [rng.choice([1, -1]) for _ in range(n+1)]
    while len(cls) < m:
        vs = rng.sample(range(1, n+1), 3)
        c = [v if rng.random() < 0.5 else -v for v in vs]
        if planted and not any((sol[abs(l)] > 0) == (l > 0) for l in c): continue
        cls.append(c)
    return n, cls

def gen_php(pigeons, holes):
    def v(p, h): return p*holes + h + 1
    cls = []
    for p in range(pigeons): cls.append([v(p, h) for h in range(holes)])
    for h in range(holes):
        for p1 in range(pigeons):
            for p2 in range(p1+1, pigeons): cls.append([-v(p1, h), -v(p2, h)])
    return pigeons*holes, cls

def gen_colouring(nodes=14, edges_p=0.35, colours=3):
    def v(i, c): return i*colours + c + 1
    cls = []
    for i in range(nodes):
        cls.append([v(i, c) for c in range(colours)])
        for c1 in range(colours):
            for c2 in range(c1+1, colours): cls.append([-v(i, c1), -v(i, c2)])
    for i in range(nodes):
        for j in range(i+1, nodes):
            if rng.random() < edges_p:
                for c in range(colours): cls.append([-v(i, c), -v(j, c)])
    return nodes*colours, cls

def verify(clauses, sol):
    return sol is not None and all(
        any((sol[abs(l)] > 0) == (l > 0) for l in c) for c in clauses)


# ---------------- deficiency benchmark ----------------
import csv, itertools, math
THRESH = 0.0001  # 0.01%
CASES = []
def add_case(problem, family, instance, equation, goal, inclination,
             archive_policy, delta_value, ops, reference_ops, correct=True, note=''):
    d_eff = max(0.0, ops / reference_ops - 1.0) if reference_ops else float('inf')
    delta = max(delta_value, d_eff)
    CASES.append(dict(problem=problem, family=family, instance=instance,
                      equation=equation, goal=goal, inclination=inclination,
                      archive_policy=archive_policy,
                      delta_value=delta_value, delta_effort=d_eff, delta=delta,
                      efficiency_pct=min(100.0, 100.0 * (1.0 - delta)),
                      success=bool(correct and delta <= THRESH),
                      ops=ops, reference_ops=reference_ops, correct=bool(correct),
                      note=note))

def seed_of(name):
    return int(hashlib.sha256(name.encode()).hexdigest()[:8], 16) % 100000

# ---- SAT / UNSAT families ----
sat_meta = {}
_rows_path = os.path.join(os.path.dirname(HERE), 'data', 'sat_rows.json')
if os.path.exists(_rows_path):
    # SAT/UNSAT operation rows measured earlier today under the identical
    # operation model; reclassified here at the 0.01% threshold.  Delete
    # data/sat_rows.json to re-run the solvers from scratch.
    _data = json.load(open(_rows_path))
    for fam, rows in _data['families'].items():
        sat_meta[fam] = {'instances': len(rows),
                         'sat': sum(1 for r in rows if r['sat'])}
        for r in rows:
            vals = [v for v in r['ops'].values() if v is not None]
            best = min(vals); verdict = 'SAT' if r['sat'] else 'UNSAT'
            for meth, o in r['ops'].items():
                eq = f'SAT/{fam}/{meth}'
                if o is None:
                    add_case(verdict, fam, r['name'], eq,
                             'exact verdict, least effort', meth, 'none',
                             1.0, NODE_CAP, best, correct=False,
                             note='node cap reached')
                else:
                    add_case(verdict, fam, r['name'], eq,
                             'exact verdict, least effort', meth, 'none',
                             0.0, o, best)
            rec = r['repeated']['recognition_ops']
            warm_repeat = r['repeated']['warm_median_ops']
            cold = r['repeated']['cold_cdcl_ops']
            for R in (2, 5, 20, 100):
                total_archive = r['ops']['cdcl-phase-saving'] + (R - 1) * rec
                total_warm = cold + (R - 1) * warm_repeat
                add_case(verdict, fam, r['name'],
                         f'SAT-archive/{fam}/cdcl-phase+exact-recognition/R={R}',
                         f'exact verdict over {R} presentations',
                         'cdcl-phase-saving first solve',
                         'exact fingerprint, incl. rejected',
                         0.0, total_archive, total_warm,
                         note=f'recognition_ops={rec}; warm_repeat_median={warm_repeat}')
    print('SAT rows loaded', sat_meta, flush=True)
else:
    families = {}
    for fam, fname, cnt, sat in (('SATLIB-uf50', 'uf50-218.tar.gz', 20, True),
                                 ('SATLIB-uuf50', 'uuf50-218.tar.gz', 20, False),
                                 ('SATLIB-uf75', 'uf75-325.tar.gz', 6, True),
                                 ('SATLIB-uuf75', 'uuf75-325.tar.gz', 6, False)):
        got = load_satlib(fname, cnt)
        if got: families[fam] = [(nm, n, c, sat) for nm, n, c in got]
    for ratio in (3.0, 4.26, 5.0):
        fam = []
        for i in range(15):
            n, cls = gen_random(50, ratio)
            s, _ = CDCL(cls, n).solve(); fam.append((f'rand50-r{ratio}-{i}', n, cls, s))
        families[f'random50-ratio{ratio}'] = fam
    fam = []
    for i in range(15):
        n, cls = gen_random(75, 4.26, planted=True)
        fam.append((f'planted75-{i}', n, cls, True))
    families['planted75'] = fam
    families['pigeonhole'] = [(f'php{p}-{p-1}',) + gen_php(p, p-1) + (False,)
                              for p in (5, 6, 7, 8)]
    fam = []
    for i in range(15):
        n, cls = gen_colouring()
        s, _ = CDCL(cls, n).solve(); fam.append((f'colour-{i}', n, cls, s))
    families['colouring3-as-SAT'] = fam

    METHODS = ['dpll-majority', 'dpll-jw', 'dpll-moms', 'dpll-dynamic-jw',
                'dpll-opposite', 'dpll-random', 'cdcl', 'cdcl-phase-saving']
    sat_meta = {}
    for fam, insts in families.items():
        t0 = time.time(); sat_meta[fam] = {'instances': len(insts),
                                           'sat': sum(1 for x in insts if x[3])}
        for name, n, cls, expected in insts:
            ops = {}; capped = set()
            for meth in METHODS:
                if meth.startswith('dpll-'):
                    sat, sol, o, nodes, cap = dpll(cls, n, meth[5:], seed=seed_of(name))
                    if cap: capped.add(meth); ops[meth] = None; continue
                    assert sat == expected, (fam, name, meth)
                    if sat: assert verify(cls, sol)
                    ops[meth] = o
                else:
                    s = CDCL(cls, n, phase_saving=(meth == 'cdcl-phase-saving'))
                    sat, sol = s.solve(); assert sat == expected
                    if sat: assert verify(cls, sol)
                    ops[meth] = s.ops()
            best = min(v for v in ops.values() if v is not None)
            verdict = 'SAT' if expected else 'UNSAT'
            for meth in METHODS:
                eq = f'SAT/{fam}/{meth}'
                if ops[meth] is None:
                    add_case(verdict, fam, name, eq, 'exact verdict, least effort',
                             meth, 'none', 1.0, NODE_CAP, best, correct=False,
                             note='node cap reached')
                else:
                    add_case(verdict, fam, name, eq, 'exact verdict, least effort',
                             meth, 'none', 0.0, ops[meth], best)
            # archive equation: first solve once, recognise repeats exactly;
            # reference = warm CDCL resolving every presentation.
            fp, rec = fingerprint(cls)
            warm = CDCL(cls, n); warm_ops = []
            for _ in range(6):
                bsat, _ = warm.solve(); assert bsat == expected
                warm_ops.append(warm.ops()); warm.propagations = 0; warm.decisions = 0
            warm_repeat = statistics.median(warm_ops[1:])
            for R in (2, 5, 20, 100):
                total_archive = ops['cdcl-phase-saving'] + (R - 1) * rec
                total_warm = warm_ops[0] + (R - 1) * warm_repeat
                add_case(verdict, fam, name,
                         f'SAT-archive/{fam}/cdcl-phase+exact-recognition/R={R}',
                         f'exact verdict over {R} presentations',
                         'cdcl-phase-saving first solve', 'exact fingerprint, incl. rejected',
                         0.0, total_archive, total_warm,
                         note=f'recognition_ops={rec}; warm_repeat_median={warm_repeat}')
        print(fam, sat_meta[fam], f'{time.time()-t0:.1f}s', flush=True)

# ---- famous problems (fresh, exact optimum known) ----
frng = random.Random(20261222)

# Knapsack: value deficiency vs exact DP; effort reference = DP cells.
def knapsack_exact(items, cap):
    dp = [0] * (cap + 1)
    for w, v in items:
        for c in range(cap, w - 1, -1):
            if dp[c - w] + v > dp[c]: dp[c] = dp[c - w] + v
    return dp[cap], len(items) * (cap + 1)
def knapsack_greedy(items, cap, key):
    order = sorted(range(len(items)), key=lambda i: key(items[i]), reverse=True)
    ops = len(items) * math.ceil(math.log2(max(2, len(items)))) + len(items)
    chosen = set(); wsum = vsum = 0
    for i in order:
        w, v = items[i]
        if wsum + w <= cap: chosen.add(i); wsum += w; vsum += v
    return chosen, wsum, vsum, ops
def knapsack_local(items, cap):
    chosen, wsum, vsum, ops = knapsack_greedy(items, cap, lambda it: it[1] / it[0])
    improved = True; rounds = 0
    while improved and rounds < 30:
        improved = False; rounds += 1
        for i in list(chosen):
            for j in range(len(items)):
                if j in chosen: continue
                ops += 1
                nw = wsum - items[i][0] + items[j][0]
                nv = vsum - items[i][1] + items[j][1]
                if nw <= cap and nv > vsum:
                    chosen.remove(i); chosen.add(j); wsum, vsum = nw, nv
                    improved = True; break
            if improved: break
        if not improved:
            for j in range(len(items)):
                ops += 1
                if j not in chosen and wsum + items[j][0] <= cap:
                    chosen.add(j); wsum += items[j][0]; vsum += items[j][1]
                    improved = True
    return vsum, ops
for fam in ('uncorrelated', 'correlated', 'inverse'):
    for t in range(60):
        items = []
        for _ in range(40):
            w = frng.randint(1, 50)
            if fam == 'uncorrelated': v = frng.randint(1, 50)
            elif fam == 'correlated': v = max(1, w + frng.randint(-5, 5))
            else: v = max(1, 55 - w + frng.randint(-5, 5))
            items.append((w, v))
        cap = int(0.45 * sum(w for w, v in items))
        opt, exact_ops = knapsack_exact(items, cap)
        methods = {
            'density': knapsack_greedy(items, cap, lambda it: it[1] / it[0])[2:],
            'value-first': knapsack_greedy(items, cap, lambda it: it[1])[2:],
            'light-first': knapsack_greedy(items, cap, lambda it: -it[0])[2:],
            'density+swap': knapsack_local(items, cap),
        }
        for meth, (val, ops) in methods.items():
            add_case('knapsack', fam, f'knap-{fam}-{t}',
                     f'knapsack/{fam}/{meth}', 'maximum value', meth, 'none',
                     1.0 - val / opt, ops, exact_ops)

# TSP: tour-length deficiency vs Held-Karp optimum.
def tsp_exact(dist):
    n = len(dist); INF = float('inf')
    dp = {(1 << i, i): (dist[0][i], 1) for i in range(1, n)}
    ops = n
    for size in range(2, n):
        for subset in itertools.combinations(range(1, n), size):
            mask = sum(1 << i for i in subset)
            for last in subset:
                prev = mask ^ (1 << last); best = INF
                for k in subset:
                    if k == last: continue
                    ops += 1
                    cand = dp[(prev, k)][0] + dist[k][last]
                    if cand < best: best = cand
                dp[(mask, last)] = (best, ops)
    full = (1 << n) - 2
    opt = min(dp[(full, i)][0] + dist[i][0] for i in range(1, n))
    return opt, ops
def tour_len(dist, tour):
    return sum(dist[tour[i]][tour[(i + 1) % len(tour)]] for i in range(len(tour)))
def two_opt(dist, tour):
    ops = 0; improved = True
    while improved:
        improved = False
        for i in range(1, len(tour) - 1):
            for j in range(i + 1, len(tour)):
                ops += 1
                a, b, c, d = tour[i - 1], tour[i], tour[j], tour[(j + 1) % len(tour)]
                if dist[a][c] + dist[b][d] < dist[a][b] + dist[c][d] - 1e-12:
                    tour[i:j + 1] = reversed(tour[i:j + 1]); improved = True
    return tour, ops
def tsp_nearest(dist, start=0):
    n = len(dist); tour = [start]; left = set(range(n)) - {start}; ops = 0
    while left:
        ops += len(left)
        nxt = min(left, key=lambda i: dist[tour[-1]][i])
        tour.append(nxt); left.remove(nxt)
    return tour, ops
def tsp_insertion(dist):
    n = len(dist); tour = [0, max(range(1, n), key=lambda i: dist[0][i])]
    left = set(range(n)) - set(tour); ops = n
    while left:
        best = None
        for city in left:
            for pos in range(len(tour)):
                ops += 1
                a, b = tour[pos], tour[(pos + 1) % len(tour)]
                cost = dist[a][city] + dist[city][b] - dist[a][b]
                if best is None or cost < best[0]: best = (cost, city, pos)
        _, city, pos = best; tour.insert(pos + 1, city); left.remove(city)
    return tour, ops
for fam in ('uniform', 'clustered'):
    for t in range(40):
        pts = []
        for _ in range(10):
            if fam == 'uniform': pts.append((frng.random(), frng.random()))
            else:
                cx, cy = frng.choice([(0.25, 0.25), (0.75, 0.75), (0.25, 0.75)])
                pts.append((cx + frng.gauss(0, 0.08), cy + frng.gauss(0, 0.08)))
        dist = [[math.hypot(pts[i][0] - pts[j][0], pts[i][1] - pts[j][1])
                 for j in range(10)] for i in range(10)]
        opt, exact_ops = tsp_exact(dist)
        cand = {}
        tour, o1 = tsp_nearest(dist); cand['nearest'] = (tour, o1)
        tour2, o2 = two_opt(dist, tour[:]); cand['nearest+2opt'] = (tour2, o1 + o2)
        tour3, o3 = tsp_insertion(dist); cand['farthest-insertion'] = (tour3, o3)
        tour4, o4 = two_opt(dist, tour3[:]); cand['insertion+2opt'] = (tour4, o3 + o4)
        for meth, (tour, ops) in cand.items():
            add_case('TSP/delivery-route', fam, f'tsp-{fam}-{t}',
                     f'TSP/{fam}/{meth}', 'shortest tour', meth, 'none',
                     tour_len(dist, tour) / opt - 1.0, ops, exact_ops)

# Subset-sum decision: effort vs best tested inclination, verdict exact.
def subset_solve(nums, target, order):
    a = [nums[i] for i in order]
    suffix = [0] * (len(a) + 1)
    for i in range(len(a) - 1, -1, -1): suffix[i] = suffix[i + 1] + a[i]
    nodes = 0
    def rec(i, s):
        nonlocal nodes; nodes += 1
        if s == target: return True
        if i == len(a) or s > target or s + suffix[i] < target: return False
        return rec(i + 1, s + a[i]) or rec(i + 1, s)
    return rec(0, 0), nodes
for t in range(60):
    nums = [frng.randint(1, 100) for _ in range(28)]
    target = int(0.45 * sum(nums))
    orders = {
        'descending': sorted(range(28), key=lambda i: -nums[i]),
        'ascending': sorted(range(28), key=lambda i: nums[i]),
        'input': list(range(28)),
        'random': frng.sample(range(28), 28),
    }
    res = {m: subset_solve(nums, target, o) for m, o in orders.items()}
    verdicts = {v for v, _ in res.values()}; assert len(verdicts) == 1
    best = min(o for _, o in res.values())
    for meth, (verdict, ops) in res.items():
        add_case('subset-sum', 'random28', f'subset-{t}',
                 f'subset-sum/random28/{meth}', 'exact decision', meth, 'none',
                 0.0, ops, best)

# Graph colouring: colours deficiency vs exact chromatic number.
def colour_exact(adj):
    n = len(adj); best = [n + 1]; nodes = [0]
    order = sorted(range(n), key=lambda i: -len(adj[i]))
    colour = [-1] * n
    def rec(k, used):
        nodes[0] += 1
        if used >= best[0]: return
        if k == n: best[0] = used; return
        v = order[k]; forbidden = {colour[u] for u in adj[v] if colour[u] >= 0}
        for c in range(used + 1):
            if c not in forbidden:
                colour[v] = c; rec(k + 1, max(used, c + 1)); colour[v] = -1
    rec(0, 0)
    return best[0], nodes[0] * n
def colour_greedy(adj, order):
    colour = [-1] * len(adj); ops = 0
    for v in order:
        forbidden = set()
        for u in adj[v]:
            ops += 1
            if colour[u] >= 0: forbidden.add(colour[u])
        c = 0
        while c in forbidden: c += 1
        colour[v] = c
    return max(colour) + 1, ops
def colour_dsatur(adj):
    n = len(adj); colour = [-1] * n; ops = 0
    for _ in range(n):
        def sat(v):
            return len({colour[u] for u in adj[v] if colour[u] >= 0})
        v = max((i for i in range(n) if colour[i] < 0),
                key=lambda i: (sat(i), len(adj[i])))
        ops += n + len(adj[v])
        forbidden = {colour[u] for u in adj[v] if colour[u] >= 0}
        c = 0
        while c in forbidden: c += 1
        colour[v] = c
    return max(colour) + 1, ops
for fam, p in (('sparse', 0.25), ('dense', 0.45)):
    for t in range(40):
        n = 16; adj = [set() for _ in range(n)]
        for i in range(n):
            for j in range(i + 1, n):
                if frng.random() < p: adj[i].add(j); adj[j].add(i)
        opt, exact_ops = colour_exact(adj)
        cand = {
            'degree-order': colour_greedy(adj, sorted(range(n), key=lambda i: -len(adj[i]))),
            'input-order': colour_greedy(adj, list(range(n))),
            'random-order': colour_greedy(adj, frng.sample(range(n), n)),
            'dsatur': colour_dsatur(adj),
        }
        for meth, (used, ops) in cand.items():
            add_case('graph-colouring', fam, f'colour-{fam}-{t}',
                     f'colouring/{fam}/{meth}', 'fewest colours', meth, 'none',
                     used / opt - 1.0, ops, exact_ops)

# Sudoku decision: effort vs best tested inclination.
def sudoku_solve(grid, mode):
    g = [row[:] for row in grid]; nodes = [0]
    def candidates(r, c):
        used = set(g[r]) | {g[i][c] for i in range(9)} | {
            g[i][j] for i in range(r // 3 * 3, r // 3 * 3 + 3)
            for j in range(c // 3 * 3, c // 3 * 3 + 3)}
        return [d for d in range(1, 10) if d not in used]
    def rec():
        nodes[0] += 1
        if nodes[0] > 200000: raise TimeoutError
        empties = [(r, c) for r in range(9) for c in range(9) if g[r][c] == 0]
        if not empties: return True
        if mode == 'first': r, c = empties[0]; cand = candidates(r, c)
        else:
            scored = [(len(candidates(r, c)), r, c) for r, c in empties]
            _, r, c = min(scored); cand = candidates(r, c)
        for d in cand:
            g[r][c] = d
            if rec(): return True
            g[r][c] = 0
        return False
    try: return rec(), nodes[0]
    except TimeoutError: return None, nodes[0]
for t in range(40):
    base = [[(r * 3 + r // 3 + c) % 9 + 1 for c in range(9)] for r in range(9)]
    digits = frng.sample(range(1, 10), 9)
    grid = [[digits[base[r][c] - 1] for c in range(9)] for r in range(9)]
    cells = frng.sample([(r, c) for r in range(9) for c in range(9)], 42)
    for r, c in cells: grid[r][c] = 0
    res = {m: sudoku_solve(grid, m) for m in ('first', 'mrv')}
    best = min(o for v, o in res.values() if v)
    for meth, (verdict, ops) in res.items():
        add_case('Sudoku', 'planted-42-blank', f'sudoku-{t}',
                 f'Sudoku/planted/{meth}', 'exact decision', meth, 'none',
                 0.0 if verdict else 1.0, ops, best, correct=bool(verdict))

# Exact cover decision: effort vs best tested inclination.
def exact_cover(universe, subsets, mode):
    nodes = [0]
    def rec(uncovered, avail):
        nodes[0] += 1
        if nodes[0] > 200000: raise TimeoutError
        if not uncovered: return True
        if mode == 'mrv':
            elem = min(uncovered,
                       key=lambda e: sum(1 for s in avail if e in subsets[s]))
        else:
            elem = min(uncovered)
        cands = [s for s in avail if elem in subsets[s]]
        if mode == 'max-degree':
            cands.sort(key=lambda s: -len(subsets[s] & uncovered))
        for s in cands:
            if subsets[s] <= uncovered:
                if rec(uncovered - subsets[s],
                       [x for x in avail if x != s]): return True
        return False
    try: return rec(set(universe), list(range(len(subsets)))), nodes[0]
    except TimeoutError: return None, nodes[0]
for t in range(60):
    subsets = [set(frng.sample(range(24), 3)) for _ in range(36)]
    res = {m: exact_cover(range(24), subsets, m)
           for m in ('first', 'mrv', 'max-degree')}
    verdicts = {v for v, _ in res.values() if v is not None}
    assert len(verdicts) == 1
    best = min(o for v, o in res.values() if v is not None)
    for meth, (verdict, ops) in res.items():
        add_case('exact-cover', 'random3-uniform', f'cover-{t}',
                 f'exact-cover/random/{meth}', 'exact decision', meth, 'none',
                 0.0 if verdict is not None else 1.0, ops, best,
                 correct=verdict is not None)

# ---- summarise, archive successes, register failures ----
from collections import defaultdict
by_eq = defaultdict(list)
for c in CASES: by_eq[c['equation']].append(c)
equations = []
for eq, rows in sorted(by_eq.items()):
    deltas = sorted(r['delta'] for r in rows)
    succ = sum(1 for r in rows if r['success'])
    equations.append(dict(
        equation=eq, problem=rows[0]['problem'], family=rows[0]['family'],
        goal=rows[0]['goal'], inclination=rows[0]['inclination'],
        archive_policy=rows[0]['archive_policy'], cases=len(rows),
        successes=succ, success_rate=succ / len(rows),
        median_delta=statistics.median(deltas),
        mean_delta=statistics.mean(deltas), max_delta=max(deltas),
        median_delta_value=statistics.median([r['delta_value'] for r in rows]),
        median_delta_effort=statistics.median([r['delta_effort'] for r in rows]),
        archived=bool(succ / len(rows) >= 0.5 and
                      statistics.median(deltas) <= THRESH)))
archived = [e for e in equations if e['archived']]
failures = [e for e in equations if not e['archived']]
for e in failures:
    if e['median_delta_value'] > THRESH and e['median_delta_effort'] > THRESH:
        e['failure_reason'] = 'value and effort deficiency above 0.01%'
    elif e['median_delta_value'] > THRESH:
        e['failure_reason'] = 'value deficiency above 0.01%'
    else:
        e['failure_reason'] = 'effort deficiency above 0.01%'

success_archive = {
    'threshold_delta': THRESH, 'threshold_pct': 0.01,
    'definition': 'delta=max(value deficiency, effort deficiency); '
                  'archived iff success rate >=50% and median delta <=0.01%',
    'equations': archived,
    'success_cases': [c for c in CASES if c['success'] and
                      any(e['equation'] == c['equation'] for e in archived)],
}
summary = {
    'seed': 20261222, 'threshold_delta': THRESH,
    'sat_families': sat_meta, 'total_cases': len(CASES),
    'total_success_cases': sum(1 for c in CASES if c['success']),
    'equations_tested': len(equations), 'equations_archived': len(archived),
    'equations_failed': len(failures),
    'archived_equations': [e['equation'] for e in archived],
}
json.dump({'summary': summary, 'equations': equations, 'cases': CASES},
          open(os.path.join(HERE, 'results.json'), 'w'), indent=1)
json.dump(success_archive,
          open(os.path.join(os.path.dirname(HERE), 'archive',
                            'SUCCESS-ARCHIVE.json'), 'w'), indent=1)
with open(os.path.join(HERE, 'cases.csv'), 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(CASES[0].keys())); w.writeheader()
    w.writerows(CASES)
with open(os.path.join(os.path.dirname(HERE), 'FAILURE-REGISTER.csv'),
          'w', newline='') as f:
    fields = ['equation', 'problem', 'family', 'cases', 'successes',
              'success_rate', 'median_delta', 'mean_delta', 'max_delta',
              'median_delta_value', 'median_delta_effort', 'failure_reason']
    w = csv.DictWriter(f, fieldnames=fields); w.writeheader()
    for e in sorted(failures, key=lambda x: -x['success_rate']):
        w.writerow({k: e[k] for k in fields})
print(json.dumps(summary, indent=1))
