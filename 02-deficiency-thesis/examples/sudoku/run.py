#!/usr/bin/env python3
"""Runnable deficiency-equation example: Sudoku.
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
    ok = rec(); return ok, ops[0], grid
def mrv(grid, empties): return min(empties, key=lambda rc: len(candidates(grid, *rc)))
def first(grid, empties): return empties[0]
def main():
    a = main_args(); grid = parse(open(a.problem).read())
    raw = []
    for name, fn in [("mrv", mrv), ("first-cell", first)]:
        ok, ops, solved = solve(grid, fn)
        units = ([solved[r] for r in range(9)] + [[solved[r][c] for r in range(9)] for c in range(9)] +
                 [[solved[r][c] for r in range(br, br + 3) for c in range(bc, bc + 3)]
                  for br in (0, 3, 6) for bc in (0, 3, 6)])
        verified = (not ok) or (all(sorted(u) == list(range(1, 10)) for u in units) and
                                all(not grid[r][c] or grid[r][c] == solved[r][c]
                                    for r in range(9) for c in range(9)))
        raw.append((name, f"solved={ok}", ops, ok, verified))
    consensus = max({r[3] for r in raw}, key=lambda v: sum(1 for r in raw if r[3] == v))
    ref = min(r[2] for r in raw)
    givens = sum(1 for row in grid for x in row if x)
    print(f"problem: {a.problem}  givens={givens}  reference ops={ref}")
    # delta: 0 iff verdict agrees with the exact-solver consensus and, when
    # solved, the grid verifies unit by unit and keeps every given.
    report([(n, v, o, 0.0 if ok == consensus and ver else 1.0, max(0.0, o / ref - 1))
            for n, v, o, ok, ver in raw], a.delta_max)
if __name__ == "__main__": main()
