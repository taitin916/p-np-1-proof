#!/usr/bin/env python3
"""Runnable deficiency-equation example: UNSAT (unsatisfiability).
Usage: python3 run.py [problem.txt] [--delta-max 0.0001]
Equation: G=(mu,gamma,A,delta_max,pi); a case (problem x inclination) succeeds
when delta <= delta_max. delta definition for this type (SPEC 3.1): delta = 0 if the
verdict is correct and verified, otherwise delta = 1. Effort comparison is effort
loss lambda = max(0, ops/reference_ops - 1), reference = fewest ops among the tested
inclinations; lambda is not delta and does not decide SUCCESS/FAILURE.
"""
import argparse, itertools, math, random, sys
def main_args():
    p = argparse.ArgumentParser()
    p.add_argument("problem", nargs="?", default="problem.txt")
    p.add_argument("--delta-max", type=float, default=0.0001,
                   help="allowed deficiency, default 0.0001 = 0.01%%")
    return p.parse_args()
def report(rows, delta_max):
    # rows: (name, result, ops, delta, lambda); delta decides SUCCESS/FAILURE,
    # lambda (effort loss vs reference ops) is reported beside it, never as delta.
    print(f"{'inclination':<28} {'result':<22} {'ops':>10} {'delta %':>10} {'eta %':>9} {'lambda':>10}  verdict")
    for name, result, ops, delta, lam in rows:
        verdict = "SUCCESS" if delta <= delta_max else "FAILURE"
        print(f"{name:<28} {str(result):<22} {ops:>10} {delta*100:>10.4f} {(1-delta)*100:>9.4f} {lam:>10.4f}  {verdict}")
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
        verified = sol is None or all(any(l in set(sol) for l in c) for c in clauses)
        raw.append((name, verdict, ops, verified))
    consensus = max({r[1] for r in raw}, key=lambda v: sum(1 for r in raw if r[1] == v))
    ref = min(r[2] for r in raw)
    print(f"problem: {a.problem}  clauses={len(clauses)}  verdict={consensus}  reference ops={ref}")
    # delta: 0 iff verdict agrees with the exact-solver consensus and, for SAT,
    # the witness verifies clause by clause (UNSAT rests on exact exhaustion).
    report([(n, v, o, 0.0 if v == consensus and ok else 1.0, max(0.0, o / ref - 1))
            for n, v, o, ok in raw], a.delta_max)
if __name__ == "__main__": main()
