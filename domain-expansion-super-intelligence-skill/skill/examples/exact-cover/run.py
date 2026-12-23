#!/usr/bin/env python3
"""Runnable deficiency-equation example: Exact cover.
Usage: python3 run.py [problem.txt] [--delta-max 0.0001]
Equation: G=(mu,gamma,A,delta_max,pi); a case (problem x inclination) succeeds
when delta <= delta_max. delta definition for this type: effort deficiency 1 - reference_ops/ops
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
            if x in s:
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
        raw.append((name, f"cover={sol is not None}", ops))
    ref = min(r[2] for r in raw)
    print(f"problem: {a.problem}  universe={universe}  sets={len(sets)}  reference ops={ref}")
    report([(n, v, o, max(0.0, 1 - ref / o)) for n, v, o in raw], a.delta_max)
if __name__ == "__main__": main()
