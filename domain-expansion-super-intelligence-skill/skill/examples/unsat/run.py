#!/usr/bin/env python3
"""Runnable deficiency-equation example: UNSAT (unsatisfiability).
Usage: python3 run.py [problem.txt] [--delta-max 0.0001]
Equation: G=(mu,gamma,A,delta_max,pi); a case (problem x inclination) succeeds
when delta <= delta_max. delta definition for this type: effort deficiency 1 - reference_ops/ops, wrong verdict = 1
"""
import argparse, itertools, math, random, sys
def main_args():
    p = argparse.ArgumentParser()
    p.add_argument("problem", nargs="?", default="problem.txt")
    p.add_argument("--delta-max", type=float, default=0.0001,
                   help="allowed deficiency, default 0.0001 = 0.01%%")
    p.add_argument("--budget", type=int, default=None, help="optional effort budget in operations; separate from delta-max")
    a = p.parse_args()
    if not 0 <= a.delta_max <= 1:
        p.error('--delta-max must be a fraction in [0, 1] (0.0001 = 0.01%, 0.01 = 1%, 0.67 = 67%)')
    if a.budget is not None and a.budget < 0:
        p.error('--budget must be nonnegative')
    return a
def report(rows, delta_max):
    print(f"{'inclination':<28} {'result':<22} {'ops':>10} {'delta %':>10} {'eta %':>9}  verdict")
    for name, result, ops, delta in rows:
        verdict = "SUCCESS" if delta <= delta_max else "FAILURE"
        print(f"{name:<28} {str(result):<22} {ops:>10} {delta*100:>10.4f} {(1-delta)*100:>9.4f}  {verdict}")
    ok = sum(1 for r in rows if r[3] <= delta_max)
    print(f"cases: {len(rows)}  success: {ok}  failure: {len(rows)-ok}  delta_max: {delta_max*100:g}%")

def parse(text):
    clauses = []
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith(("c", "p", "#")): continue
        lits = [int(x) for x in line.split() if x != "0"]
        if lits: clauses.append(lits)
    return clauses
def dpll(clauses, order_fn):
    ops = [0]
    def simplify(cls, lit):
        out = []
        for c in cls:
            ops[0] += 1
            if lit in c: continue
            out.append([l for l in c if l != -lit])
        return out
    def solve(cls, assign):
        while True:
            if not cls: return assign
            if any(len(c) == 0 for c in cls): return None
            unit = next((c[0] for c in cls if len(c) == 1), None)
            if unit is None: break
            assign = assign + [unit]; cls = simplify(cls, unit)
        var = order_fn(cls)
        for lit in (var, -var):
            r = solve(simplify(cls, lit), assign + [lit])
            if r is not None: return r
        return None
    sol = solve([list(c) for c in clauses], [])
    return sol, ops[0]
def majority(cls):
    score = {}
    for c in cls:
        for l in c: score[abs(l)] = score.get(abs(l), 0) + 1
    return max(score, key=score.get)
def jw(cls):
    score = {}
    for c in cls:
        for l in c: score[abs(l)] = score.get(abs(l), 0) + 2 ** -len(c)
    return max(score, key=score.get)
def first(cls): return abs(cls[0][0])
def main():
    a = main_args()
    clauses = parse(open(a.problem).read())
    rng = random.Random(20261222)
    methods = [("majority", majority), ("jeroslow-wang", jw), ("first", first),
               ("random(seed=20261222)", lambda cls: rng.choice(sorted({abs(l) for c in cls for l in c})))]
    raw = []
    for name, fn in methods:
        sol, ops = dpll(clauses, fn)
        verdict = "SAT" if sol is not None else "UNSAT"
        if sol is not None:
            s = set(sol)
            assert all(any(l in s for l in c) for c in clauses), "witness check failed"
        raw.append((name, verdict, ops))
    assert len({r[1] for r in raw}) == 1, "methods disagree"
    ref = min(r[2] for r in raw)
    print(f"problem: {a.problem}  clauses={len(clauses)}  verdict={raw[0][1]}  reference ops={ref}")
    report([(n, v, o, max(0.0, 1 - ref / o)) for n, v, o in raw], a.delta_max)
if __name__ == "__main__": main()
