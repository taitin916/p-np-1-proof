#!/usr/bin/env python3
"""Runnable deficiency-equation example: Subset-sum.
Usage: python3 run.py [problem.txt] [--delta-max 0.0001]
Equation: G=(mu,gamma,A,delta_max,pi); a case (problem x inclination) succeeds
when delta <= delta_max. delta definition for this type: value deficiency (best_possible - found)/target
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
    target, nums = None, []
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#"): continue
        if line.startswith("target"): target = int(line.split()[1])
        else: nums += [int(x) for x in line.split()]
    return target, nums
def greedy(target, nums, reverse):
    s = ops = 0
    for x in sorted(nums, reverse=reverse):
        ops += 1
        if s + x <= target: s += x
    return s, ops
def exact(target, nums):
    reach = {0}; ops = 0
    for x in nums:
        reach |= {s + x for s in list(reach) if s + x <= target}; ops += len(reach)
    return max(reach), ops
def main():
    a = main_args(); target, nums = parse(open(a.problem).read())
    best, eops = exact(target, nums)
    rows = []
    for name, rev in [("descending-greedy", True), ("ascending-greedy", False)]:
        s, ops = greedy(target, nums, rev)
        rows.append((name, f"sum={s}", ops, (best - s) / target))
    rows.append(("exact-dp(reference)", f"sum={best}", eops, 0.0))
    print(f"problem: {a.problem}  numbers={len(nums)}  target={target}  best possible={best}")
    report(rows, a.delta_max)
if __name__ == "__main__": main()
