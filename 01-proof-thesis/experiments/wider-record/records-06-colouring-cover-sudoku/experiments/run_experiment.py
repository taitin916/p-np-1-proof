#!/usr/bin/env python3
"""
Deficiency 0.01% session: graph colouring, exact cover, Sudoku.

Equation form used throughout:
    Equation = Goal + Inclination + Archive + Deficiency
    Goal       : exact verdict (SAT/UNSAT equivalent for the problem) at least operations
    Inclination: the branching / selection rule of the method
    Archive    : the success archive built by this session (equation + instance
                 fingerprint + verdict), retained separately for reuse
    Deficiency : measured per case, defined below

Per-case deficiency (declared before running):
    result_deficiency = 0 if the verdict is correct and complete, else 1
    effort_deficiency = 1 - best_ops / method_ops
                        where best_ops is the fewest operations among the
                        correct, complete methods on the same instance
    deficiency        = max(result_deficiency, effort_deficiency)
    success case      : deficiency <= 0.0001   (0.01%, efficiency >= 99.99%)
    retained equation : median deficiency over its family <= 0.0001

Operations are counted in a declared model: selection scans, trials,
assignments and neighbour/peer updates each count as operations, so the
price of the inclination itself is included. First-arrival solving is
measured; archive recognition on repeats is not part of the operation count.

Deterministic: seed 20261222. One command reruns everything:
    python3 experiments/run_experiment.py
"""
import csv
import hashlib
import itertools
import json
import random
import statistics
import sys
from pathlib import Path

sys.setrecursionlimit(10000)

SEED = 20261222
TARGET = 0.0001  # 0.01%
HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
FIG = ROOT / "figures"


class Capped(Exception):
    pass


def fingerprint(obj) -> str:
    return hashlib.sha256(repr(obj).encode()).hexdigest()[:16]


# ---------------------------------------------------------------- colouring
def gen_colouring(rng, family):
    if family in ("planted-3col", "dense-3col", "clique-unsat"):
        n, k = 40, 3
        p = 0.55 if family == "dense-3col" else 0.35
        part = [i % k for i in range(n)]
        rng.shuffle(part)
        adj = [set() for _ in range(n)]
        for i, j in itertools.combinations(range(n), 2):
            if part[i] != part[j] and rng.random() < p:
                adj[i].add(j); adj[j].add(i)
        truth = "SAT"
        if family == "clique-unsat":
            clique = rng.sample(range(n), 4)
            for i, j in itertools.combinations(clique, 2):
                adj[i].add(j); adj[j].add(i)
            truth = "UNSAT"
        return n, k, adj, truth
    if family == "planted-4col":
        n, k, p = 48, 4, 0.25
        part = [i % k for i in range(n)]
        rng.shuffle(part)
        adj = [set() for _ in range(n)]
        for i, j in itertools.combinations(range(n), 2):
            if part[i] != part[j] and rng.random() < p:
                adj[i].add(j); adj[j].add(i)
        return n, k, adj, "SAT"
    if family == "interval":
        while True:
            n = 40
            iv = []
            for _ in range(n):
                s = rng.uniform(0, 30); iv.append((s, s + rng.uniform(2, 6)))
            events = sorted([(s, 1) for s, _ in iv] + [(e, -1) for _, e in iv],
                            key=lambda x: (x[0], x[1]))
            depth = cur = 0
            for _, d in events:
                cur += d; depth = max(depth, cur)
            if 3 <= depth <= 8:
                break
        adj = [set() for _ in range(n)]
        for i, j in itertools.combinations(range(n), 2):
            if iv[i][0] < iv[j][1] and iv[j][0] < iv[i][1]:
                adj[i].add(j); adj[j].add(i)
        return n, depth, adj, "SAT"
    raise ValueError(family)


def solve_colouring(n, k, adj, method, rng, cap=5000):
    degree = [len(a) for a in adj]
    if method == "degree":
        order = sorted(range(n), key=lambda v: (-degree[v], v))
    elif method == "random":
        order = list(range(n)); rng.shuffle(order)
    else:
        order = list(range(n))
    color = [-1] * n
    counts = [[0] * k for _ in range(n)]  # counts[v][c] = coloured neighbours with c
    saturation = [0] * n
    ops = [0]; nodes = [0]

    def rec(depth):
        if depth == n:
            return True
        nodes[0] += 1
        if nodes[0] > cap:
            raise Capped
        if method == "dsatur":
            v, best = -1, None
            for u in range(n):
                if color[u] < 0:
                    ops[0] += 1
                    key = (saturation[u], degree[u], -u)
                    if best is None or key > best:
                        best, v = key, u
        else:
            v = order[depth]; ops[0] += 1
        for c in range(k):
            ops[0] += 1
            if counts[v][c] > 0:
                continue
            color[v] = c
            for u in adj[v]:
                ops[0] += 1
                if counts[u][c] == 0: saturation[u] += 1
                counts[u][c] += 1
            if rec(depth + 1):
                return True
            for u in adj[v]:
                ops[0] += 1; counts[u][c] -= 1
                if counts[u][c] == 0: saturation[u] -= 1
            color[v] = -1
        return False

    try:
        sat = rec(0)
    except Capped:
        return {"verdict": "CAPPED", "ops": ops[0], "nodes": nodes[0], "witness_ok": False}
    witness_ok = True
    if sat:
        witness_ok = all(color[i] != color[j] for i in range(n) for j in adj[i]) \
            and all(0 <= c < k for c in color)
    return {"verdict": "SAT" if sat else "UNSAT", "ops": ops[0],
            "nodes": nodes[0], "witness_ok": witness_ok}


# ---------------------------------------------------------------- exact cover
def gen_exact_cover(rng, family):
    if family in ("planted-30", "planted-42-dense"):
        n = 42 if family == "planted-42-dense" else 30
        extra = 110 if family == "planted-42-dense" else 40
        perm = list(range(n)); rng.shuffle(perm)
        subsets = [tuple(sorted(perm[i:i + 3])) for i in range(0, n, 3)]
        seen = set(subsets)
        while len(subsets) < n // 3 + extra:
            s = tuple(sorted(rng.sample(range(n), 3)))
            if s not in seen:
                seen.add(s); subsets.append(s)
        truth = "SAT"
        rng.shuffle(subsets)
        return n, subsets, truth
    if family == "random-30":
        n = 30
        subsets, seen = [], set()
        while len(subsets) < 70:
            s = tuple(sorted(rng.sample(range(n), 3)))
            if s not in seen:
                seen.add(s); subsets.append(s)
        return n, subsets, None  # labelled by consensus of complete methods
    if family == "counting-unsat":
        # Universe 24, special set S of 9 elements; every triple holds exactly
        # one element of S. An exact cover needs 8 triples, covering only 8 of
        # the 9 special elements: UNSAT by counting, with real search.
        n = 24
        subsets, seen = [], set()
        while len(subsets) < 70:
            s = tuple(sorted([rng.randrange(9)] + rng.sample(range(9, 24), 2)))
            if s not in seen:
                seen.add(s); subsets.append(s)
        return n, subsets, "UNSAT"
    raise ValueError(family)


def solve_exact_cover(n, subsets, method, rng, cap=5000):
    masks=[0]*len(subsets)
    by_elem=[[] for _ in range(n)]
    for idx,sub in enumerate(subsets):
        m=0
        for e in sub:
            m|=1<<e; by_elem[e].append(idx)
        masks[idx]=m
    order=list(range(n))
    if method=="random": rng.shuffle(order)
    chosen=[]; ops=[0]; nodes=[0]
    full=(1<<n)-1
    def rec(covered_mask):
        if covered_mask==full: return True
        nodes[0]+=1
        if nodes[0]>cap: raise Capped
        if method in ("mrv","max-degree"):
            best_cands=None
            for e in range(n):
                if covered_mask>>e & 1: continue
                ops[0]+=1
                cands=[]
                for idx in by_elem[e]:
                    ops[0]+=1
                    if masks[idx] & covered_mask == 0: cands.append(idx)
                if best_cands is None or (len(cands)<len(best_cands) if method=="mrv" else len(cands)>len(best_cands)):
                    best_cands=cands
                    if method=="mrv" and len(cands)==0: break
            cands=best_cands
        else:
            e=None
            for x in order:
                ops[0]+=1
                if not (covered_mask>>x & 1): e=x; break
            cands=[]
            for idx in by_elem[e]:
                ops[0]+=1
                if masks[idx] & covered_mask == 0: cands.append(idx)
        for idx in cands:
            ops[0]+=1+len(subsets[idx])
            chosen.append(idx)
            if rec(covered_mask | masks[idx]): return True
            chosen.pop()
        return False
    try:
        sat=rec(0)
    except Capped:
        return {"verdict":"CAPPED","ops":ops[0],"nodes":nodes[0],"witness_ok":False}
    witness_ok=True
    if sat:
        elems=[e for i in chosen for e in subsets[i]]
        witness_ok=sorted(elems)==list(range(n))
    return {"verdict":"SAT" if sat else "UNSAT","ops":ops[0],"nodes":nodes[0],"witness_ok":witness_ok}


# ---------------------------------------------------------------- sudoku
def gen_sudoku(rng, family):
    base = 3
    rows = [g * base + r for g in rng.sample(range(base), base)
            for r in rng.sample(range(base), base)]
    cols = [g * base + c for g in rng.sample(range(base), base)
            for c in rng.sample(range(base), base)]
    nums = rng.sample(range(1, 10), 9)
    sol = [nums[(base * (r % base) + r // base + c) % 9] for r in rows for c in cols]
    clues = {"clues-45": 45, "clues-32": 32, "clues-26": 26, "wrong-given": 32}[family]
    cells = list(range(81)); rng.shuffle(cells)
    grid = sol[:]
    for cell in cells[:81 - clues]:
        grid[cell] = 0
    if family == "wrong-given":
        empties = [i for i in range(81) if grid[i] == 0]
        rng.shuffle(empties)
        for cell in empties:
            r, c = divmod(cell, 9)
            used = {grid[r * 9 + j] for j in range(9)} | {grid[j * 9 + c] for j in range(9)} \
                | {grid[(r // 3 * 3 + dr) * 9 + c // 3 * 3 + dc]
                   for dr in range(3) for dc in range(3)}
            wrong = [d for d in range(1, 10) if d not in used and d != sol[cell]]
            if wrong:
                grid[cell] = rng.choice(wrong)
                break
    return grid, None  # labelled by consensus of complete methods


def solve_sudoku(grid0, method, rng, cap=5000):
    grid = grid0[:]
    row_mask = [0] * 9; col_mask = [0] * 9; box_mask = [0] * 9
    for i, d in enumerate(grid):
        if d:
            r, c = divmod(i, 9); b = (r // 3) * 3 + c // 3
            bit = 1 << d
            if row_mask[r] & bit or col_mask[c] & bit or box_mask[b] & bit:
                return {"verdict": "UNSAT", "ops": 81, "nodes": 0, "witness_ok": True}
            row_mask[r] |= bit; col_mask[c] |= bit; box_mask[b] |= bit
    order = list(range(81))
    if method == "random":
        rng.shuffle(order)
    ops = [0]; nodes = [0]
    peers = []
    for i in range(81):
        r, c = divmod(i, 9)
        ps = {r * 9 + j for j in range(9)} | {j * 9 + c for j in range(9)} \
            | {(r // 3 * 3 + dr) * 9 + c // 3 * 3 + dc for dr in range(3) for dc in range(3)}
        peers.append(ps - {i})

    def candidates(i):
        r, c = divmod(i, 9); b = (r // 3) * 3 + c // 3
        return 0x3FE & ~(row_mask[r] | col_mask[c] | box_mask[b])

    def rec(filled):
        if filled == 81:
            return True
        nodes[0] += 1
        if nodes[0] > cap:
            raise Capped
        if method in ("mrv", "mrv-degree"):
            cell, best = -1, None
            for i in range(81):
                if grid[i] == 0:
                    ops[0] += 1
                    cand = candidates(i)
                    cnt = bin(cand).count("1")
                    deg = 0
                    if method == "mrv-degree":
                        deg = sum(1 for p in peers[i] if grid[p] == 0)
                        ops[0] += len(peers[i])
                    key = (cnt, -deg, i)
                    if best is None or key < best:
                        best, cell = key, i
                        if cnt == 0:
                            break
        else:
            cell = -1
            for i in order:
                ops[0] += 1
                if grid[i] == 0:
                    cell = i; break
        cand = candidates(cell)
        r, c = divmod(cell, 9); b = (r // 3) * 3 + c // 3
        for d in range(1, 10):
            ops[0] += 1
            bit = 1 << d
            if not cand & bit:
                continue
            grid[cell] = d
            row_mask[r] |= bit; col_mask[c] |= bit; box_mask[b] |= bit
            ops[0] += 3
            if rec(filled + 1):
                return True
            grid[cell] = 0
            row_mask[r] &= ~bit; col_mask[c] &= ~bit; box_mask[b] &= ~bit
            ops[0] += 3
        return False

    filled0 = sum(1 for d in grid if d)
    try:
        sat = rec(filled0)
    except Capped:
        return {"verdict": "CAPPED", "ops": ops[0], "nodes": nodes[0], "witness_ok": False}
    witness_ok = True
    if sat:
        units = ([[grid[r * 9 + j] for j in range(9)] for r in range(9)]
                 + [[grid[j * 9 + c] for j in range(9)] for c in range(9)]
                 + [[grid[(br * 3 + dr) * 9 + bc * 3 + dc] for dr in range(3) for dc in range(3)]
                    for br in range(3) for bc in range(3)])
        witness_ok = all(sorted(u) == list(range(1, 10)) for u in units) \
            and all(grid0[i] in (0, grid[i]) for i in range(81))
    return {"verdict": "SAT" if sat else "UNSAT", "ops": ops[0],
            "nodes": nodes[0], "witness_ok": witness_ok}


# ---------------------------------------------------------------- driver
PROBLEMS = {
    "colouring": {
        "families": ["planted-3col", "dense-3col", "planted-4col", "interval", "clique-unsat"],
        "methods": ["dsatur", "degree", "input", "random"],
        "per_family": 16,
    },
    "exact-cover": {
        "families": ["planted-30", "planted-42-dense", "random-30", "counting-unsat"],
        "methods": ["mrv", "first", "max-degree", "random"],
        "per_family": 20,
    },
    "sudoku": {
        "families": ["clues-45", "clues-32", "clues-26", "wrong-given"],
        "methods": ["mrv", "first", "mrv-degree", "random"],
        "per_family": 20,
    },
}

INCLINATION = {
    "dsatur": "choose the uncoloured vertex of greatest saturation (tie: degree)",
    "degree": "static descending-degree vertex order",
    "input": "input vertex order",
    "first": "first uncovered element / first empty cell in input order",
    "mrv": "minimum remaining values: fewest candidates first",
    "max-degree": "element with most available subsets first (anti-inclination)",
    "mrv-degree": "minimum remaining values, tie broken by most empty peers",
    "random": "seeded random static order",
}


def run():
    rows = []
    for problem, cfg in PROBLEMS.items():
        for family in cfg["families"]:
            print("RUN", problem, family, flush=True)
            for t in range(cfg["per_family"]):
                rng = random.Random(f"{SEED}-{problem}-{family}-{t}")
                if problem == "colouring":
                    n, k, adj, truth = gen_colouring(rng, family)
                    fp = fingerprint((n, k, sorted((i, j) for i in range(n) for j in adj[i] if i < j)))
                    results = {m: solve_colouring(n, k, adj, m,
                                                  random.Random(f"{SEED}-m-{problem}-{family}-{t}-{m}"))
                               for m in cfg["methods"]}
                    size = f"n={n},k={k}"
                elif problem == "exact-cover":
                    n, subsets, truth = gen_exact_cover(rng, family)
                    fp = fingerprint((n, subsets))
                    results = {m: solve_exact_cover(n, subsets, m,
                                                    random.Random(f"{SEED}-m-{problem}-{family}-{t}-{m}"))
                               for m in cfg["methods"]}
                    size = f"n={n},subsets={len(subsets)}"
                else:
                    grid, truth = gen_sudoku(rng, family)
                    fp = fingerprint(grid)
                    results = {m: solve_sudoku(grid, m,
                                               random.Random(f"{SEED}-m-{problem}-{family}-{t}-{m}"))
                               for m in cfg["methods"]}
                    size = f"clues={sum(1 for d in grid if d)}"
                complete = {m: r for m, r in results.items() if r["verdict"] != "CAPPED"}
                if truth is None:
                    verdicts = {r["verdict"] for r in complete.values()}
                    assert len(verdicts) == 1, (problem, family, t, verdicts)
                    truth = verdicts.pop()
                correct = {m: r for m, r in complete.items()
                           if r["verdict"] == truth and r["witness_ok"]}
                best_ops = min(r["ops"] for r in correct.values())
                for m in cfg["methods"]:
                    r = results[m]
                    is_correct = m in correct
                    effort_def = 1 - best_ops / r["ops"] if is_correct else 1.0
                    deficiency = effort_def if is_correct else 1.0
                    rows.append({
                        "problem": problem, "family": family, "instance": t,
                        "size": size, "fingerprint": fp, "truth": truth,
                        "method": m, "inclination": INCLINATION[m],
                        "verdict": r["verdict"], "correct": is_correct,
                        "ops": r["ops"], "nodes": r["nodes"], "best_ops": best_ops,
                        "efficiency": round(1 - deficiency, 8),
                        "deficiency": round(deficiency, 8),
                        "deficiency_percent": round(deficiency * 100, 6),
                        "success": deficiency <= TARGET,
                        "failure_reason": "" if deficiency <= TARGET else
                            ("capped" if r["verdict"] == "CAPPED" else
                             "wrong-or-incomplete" if not is_correct else
                             "effort-deficiency-above-0.01%"),
                    })
    return rows


def aggregate(rows):
    equations = []
    keys = sorted({(r["problem"], r["family"], r["method"]) for r in rows})
    for problem, family, method in keys:
        rs = [r for r in rows if (r["problem"], r["family"], r["method"]) == (problem, family, method)]
        defs = sorted(r["deficiency"] for r in rs)
        med = statistics.median(defs)
        equations.append({
            "problem": problem, "family": family, "method": method,
            "inclination": INCLINATION[method],
            "goal": "exact verdict at least operations",
            "archive": "success archive (equation + fingerprint + verdict)",
            "n": len(rs),
            "success_cases": sum(r["success"] for r in rs),
            "success_rate": round(sum(r["success"] for r in rs) / len(rs), 4),
            "median_deficiency_percent": round(med * 100, 6),
            "mean_deficiency_percent": round(statistics.mean(defs) * 100, 6),
            "p90_deficiency_percent": round(defs[min(len(defs) - 1, int(0.9 * len(defs)))] * 100, 6),
            "median_ops": statistics.median(r["ops"] for r in rs),
            "capped": sum(r["verdict"] == "CAPPED" for r in rs),
            "wrong": sum(not r["correct"] and r["verdict"] != "CAPPED" for r in rs),
            "retained": med <= TARGET,
        })
    overall = []
    for problem, cfg in PROBLEMS.items():
        for method in cfg["methods"]:
            rs = [r for r in rows if r["problem"] == problem and r["method"] == method]
            defs = sorted(r["deficiency"] for r in rs)
            overall.append({
                "problem": problem, "method": method, "n": len(rs),
                "success_cases": sum(r["success"] for r in rs),
                "success_rate": round(sum(r["success"] for r in rs) / len(rs), 4),
                "median_deficiency_percent": round(statistics.median(defs) * 100, 6),
                "mean_deficiency_percent": round(statistics.mean(defs) * 100, 6),
                "median_ops": statistics.median(r["ops"] for r in rs),
                "capped": sum(r["verdict"] == "CAPPED" for r in rs),
            })
    return equations, overall


def figures(rows, equations, overall):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np

    FIG.mkdir(parents=True, exist_ok=True)
    # 1) success-rate heatmaps: family x method per problem
    fig, axes = plt.subplots(1, 3, figsize=(15, 4.6))
    for ax, (problem, cfg) in zip(axes, PROBLEMS.items()):
        mat = np.zeros((len(cfg["families"]), len(cfg["methods"])))
        for i, fam in enumerate(cfg["families"]):
            for j, m in enumerate(cfg["methods"]):
                eq = next(e for e in equations
                          if (e["problem"], e["family"], e["method"]) == (problem, fam, m))
                mat[i, j] = eq["success_rate"] * 100
        im = ax.imshow(mat, vmin=0, vmax=100, cmap="YlGn")
        ax.set_xticks(range(len(cfg["methods"])), cfg["methods"], rotation=30, ha="left", fontsize=8)
        ax.set_yticks(range(len(cfg["families"])), cfg["families"], fontsize=8)
        ax.set_title(problem, fontsize=11)
        for i in range(mat.shape[0]):
            for j in range(mat.shape[1]):
                ax.text(j, i, f"{mat[i, j]:.0f}", ha="center", va="center", fontsize=8)
    fig.suptitle("Success cases at deficiency <= 0.01%  (percent of instances)")
    fig.tight_layout()
    fig.savefig(FIG / "success-rate-heatmap.png", dpi=160)
    plt.close(fig)

    # 2) median deficiency by method, log scale, target line
    fig, axes = plt.subplots(1, 3, figsize=(15, 4.6), sharey=True)
    for ax, (problem, cfg) in zip(axes, PROBLEMS.items()):
        vals = []
        for m in cfg["methods"]:
            o = next(x for x in overall if x["problem"] == problem and x["method"] == m)
            vals.append(max(o["median_deficiency_percent"], 1e-4))
        colors = ["#2e7d32" if v <= 0.01 else "#b0bec5" for v in vals]
        ax.bar(cfg["methods"], vals, color=colors)
        ax.axhline(0.01, color="#c62828", linestyle="--", label="0.01% target")
        ax.set_yscale("log")
        ax.set_title(problem, fontsize=11)
        ax.tick_params(axis="x", rotation=30, labelsize=8)
        for i, v in enumerate(vals):
            label = "0%" if v <= 1e-4 else f"{v:.4g}%"
            ax.text(i, v * 1.25, label, ha="center", fontsize=8)
    axes[0].set_ylabel("median deficiency (%)  [log scale]")
    axes[0].legend(fontsize=8)
    fig.suptitle("Median deficiency by inclination (all families pooled)")
    fig.tight_layout()
    fig.savefig(FIG / "median-deficiency-by-method.png", dpi=160)
    plt.close(fig)

    # 3) deficiency distribution per problem (all methods), log histogram
    fig, axes = plt.subplots(1, 3, figsize=(15, 4.2), sharey=True)
    for ax, problem in zip(axes, PROBLEMS):
        vals = [max(r["deficiency_percent"], 1e-4) for r in rows if r["problem"] == problem]
        bins = np.logspace(-4, 2, 25)
        ax.hist(vals, bins=bins, color="#1565c0", alpha=0.8)
        ax.axvline(0.01, color="#c62828", linestyle="--", label="0.01% target")
        ax.set_xscale("log")
        ax.set_title(problem, fontsize=11)
        ax.set_xlabel("deficiency (%)  [log scale]")
    axes[0].set_ylabel("cases (instance x method)")
    axes[0].legend(fontsize=8)
    fig.suptitle("Distribution of per-case deficiency")
    fig.tight_layout()
    fig.savefig(FIG / "deficiency-distribution.png", dpi=160)
    plt.close(fig)


def main():
    rows = run()
    equations, overall = aggregate(rows)
    success = [r for r in rows if r["success"]]
    failure = [r for r in rows if not r["success"]]
    summary = {
        "seed": SEED, "target_deficiency": TARGET,
        "instances": len({(r["problem"], r["family"], r["instance"]) for r in rows}),
        "cases": len(rows), "success_cases": len(success), "failure_cases": len(failure),
        "retained_equations": [e for e in equations if e["retained"]],
        "equations": equations, "overall_by_method": overall,
    }
    fields = list(rows[0].keys())
    for name, data in (("results.csv", rows), ("success_cases.csv", success),
                       ("failure_cases.csv", failure)):
        with open(HERE / name, "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=fields)
            w.writeheader(); w.writerows(data)
    with open(HERE / "summary.json", "w") as f:
        json.dump(summary, f, indent=2)
    figures(rows, equations, overall)
    print(json.dumps({k: summary[k] for k in
                      ("instances", "cases", "success_cases", "failure_cases")}, indent=2))
    print("retained equations:", len(summary["retained_equations"]))
    for e in summary["retained_equations"]:
        print(" RETAINED", e["problem"], e["family"], e["method"],
              f"success {e['success_cases']}/{e['n']}",
              f"median deficiency {e['median_deficiency_percent']}%")
    for o in overall:
        print(" OVERALL", o["problem"], o["method"],
              f"success {o['success_cases']}/{o['n']} ({o['success_rate']:.1%})",
              f"median deficiency {o['median_deficiency_percent']}%",
              f"median ops {o['median_ops']}", f"capped {o['capped']}")


if __name__ == "__main__":
    main()
