#!/usr/bin/env python3
"""Runnable deficiency-equation example: Exact cover.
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
    universe, sets = None, []
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#"): continue
        if line.startswith("universe"): universe = int(line.split()[1])
        else: sets.append([int(x) for x in line.split()])
    return universe, sets
def solve(universe, sets, choose):
    ops = [0]
    def rec(uncovered, chosen):
        if not uncovered: return chosen
        x, cost = choose(uncovered, sets); ops[0] += cost
        for i, s in enumerate(sets):
            ops[0] += 1
            if x in s and set(s) <= uncovered:
                r = rec(uncovered - set(s), chosen + [i])
                if r is not None: return r
        return None
    sol = rec(set(range(universe)), [])
    return sol, ops[0]
def mrv(uncovered, sets):
    return min(uncovered, key=lambda x: sum(1 for s in sets if x in s)), len(sets)
def first(uncovered, sets): return min(uncovered), 1
def max_degree(uncovered, sets):
    return max(uncovered, key=lambda x: sum(1 for s in sets if x in s)), len(sets)
def main():
    a = main_args(); universe, sets = parse(open(a.problem).read())
    raw = []
    for name, fn in [("mrv", mrv), ("first", first), ("max-degree", max_degree)]:
        sol, ops = solve(universe, sets, fn)
        verified = sol is None or sorted(x for i in sol for x in sets[i]) == list(range(universe))
        raw.append((name, f"cover={sol is not None}", ops, sol is not None, verified))
    consensus = max({r[3] for r in raw}, key=lambda v: sum(1 for r in raw if r[3] == v))
    ref = min(r[2] for r in raw)
    print(f"problem: {a.problem}  universe={universe}  sets={len(sets)}  reference ops={ref}")
    # delta: 0 iff verdict agrees with the exact-solver consensus and, when a
    # cover is claimed, the chosen sets partition the universe exactly.
    report([(n, v, o, 0.0 if ok == consensus and ver else 1.0, max(0.0, o / ref - 1))
            for n, v, o, ok, ver in raw], a.delta_max)
if __name__ == "__main__": main()
