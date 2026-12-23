#!/usr/bin/env python3
"""Runnable deficiency-equation example: Knapsack.
Usage: python3 run.py [problem.txt] [--delta-max 0.0001]
Equation: G=(mu,gamma,A,delta_max,pi); a case (problem x inclination) succeeds
when delta <= delta_max. delta definition for this type: value deficiency (optimum - value)/optimum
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
    cap, items = None, []
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#"): continue
        if line.startswith("capacity"): cap = int(line.split()[1])
        else:
            w, v = line.split(); items.append((int(w), int(v)))
    return cap, items
def greedy(cap, items, key):
    order = sorted(range(len(items)), key=lambda i: -key(items[i]))
    w = v = ops = 0
    for i in order:
        ops += 1
        if w + items[i][0] <= cap: w += items[i][0]; v += items[i][1]
    return v, ops
def exact(cap, items):
    dp = [0] * (cap + 1); ops = 0
    for w, v in items:
        for c in range(cap, w - 1, -1):
            ops += 1; dp[c] = max(dp[c], dp[c - w] + v)
    return dp[cap], ops
def main():
    a = main_args(); cap, items = parse(open(a.problem).read())
    opt, eops = exact(cap, items)
    methods = [("density-greedy", lambda it: it[1] / it[0]),
               ("value-greedy", lambda it: it[1]),
               ("weight-greedy", lambda it: -it[0])]
    rows = []
    for name, key in methods:
        v, ops = greedy(cap, items, key)
        rows.append((name, f"value={v}", ops, (opt - v) / opt))
    rows.append(("exact-dp(reference)", f"value={opt}", eops, 0.0))
    print(f"problem: {a.problem}  items={len(items)}  capacity={cap}  optimum={opt}")
    report(rows, a.delta_max)
if __name__ == "__main__": main()
