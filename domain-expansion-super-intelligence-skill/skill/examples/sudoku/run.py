#!/usr/bin/env python3
"""Runnable deficiency-equation example: Sudoku.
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
    rows = []
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#"): continue
        rows.append([int(ch) if ch.isdigit() else 0 for ch in line if ch.isdigit() or ch == "."])
    return rows
def candidates(grid, r, c):
    used = set(grid[r]) | {grid[i][c] for i in range(9)} | \
           {grid[i][j] for i in range(r//3*3, r//3*3+3) for j in range(c//3*3, c//3*3+3)}
    return [d for d in range(1, 10) if d not in used]
def solve(grid, choose):
    grid = [row[:] for row in grid]; ops = [0]
    def rec():
        empties = [(r, c) for r in range(9) for c in range(9) if grid[r][c] == 0]
        if not empties: return True
        r, c = choose(grid, empties); ops[0] += len(empties)
        for d in candidates(grid, r, c):
            grid[r][c] = d
            if rec(): return True
            grid[r][c] = 0
        return False
    ok = rec(); return ok, ops[0]
def mrv(grid, empties): return min(empties, key=lambda rc: len(candidates(grid, *rc)))
def first(grid, empties): return empties[0]
def main():
    a = main_args(); grid = parse(open(a.problem).read())
    raw = []
    for name, fn in [("mrv", mrv), ("first-cell", first)]:
        ok, ops = solve(grid, fn); raw.append((name, f"solved={ok}", ops))
    ref = min(r[2] for r in raw)
    givens = sum(1 for row in grid for x in row if x)
    print(f"problem: {a.problem}  givens={givens}  reference ops={ref}")
    report([(n, v, o, max(0.0, 1 - ref / o)) for n, v, o in raw], a.delta_max)
if __name__ == "__main__": main()
