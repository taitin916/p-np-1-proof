#!/usr/bin/env python3
"""Runnable deficiency-equation example: Graph colouring.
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
    k, edges = None, []
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#"): continue
        if line.startswith("colours"): k = int(line.split()[1])
        else:
            u, v = line.split(); edges.append((int(u), int(v)))
    n = 1 + max(max(e) for e in edges)
    adj = {i: set() for i in range(n)}
    for u, v in edges: adj[u].add(v); adj[v].add(u)
    return k, adj
def solve(k, adj, choose):
    colour, ops = {}, [0]
    def rec():
        if len(colour) == len(adj): return True
        v = choose(adj, colour); ops[0] += len(adj)
        used = {colour[u] for u in adj[v] if u in colour}
        for c in range(k):
            if c in used: continue
            colour[v] = c
            if rec(): return True
            del colour[v]
        return False
    ok = rec(); return ok, ops[0]
def dsatur(adj, colour):
    return max((v for v in adj if v not in colour),
               key=lambda v: (len({colour[u] for u in adj[v] if u in colour}), len(adj[v])))
def input_order(adj, colour): return min(v for v in adj if v not in colour)
def degree(adj, colour): return max((v for v in adj if v not in colour), key=lambda v: len(adj[v]))
def main():
    a = main_args(); k, adj = parse(open(a.problem).read())
    rng = random.Random(20261222)
    methods = [("dsatur", dsatur), ("degree", degree), ("input-order", input_order),
               ("random(seed=20261222)", lambda adj, c: rng.choice([v for v in adj if v not in c]))]
    raw = []
    for name, fn in methods:
        ok, ops = solve(k, adj, fn); raw.append((name, f"{k}-colourable={ok}", ops))
    ref = min(r[2] for r in raw)
    print(f"problem: {a.problem}  vertices={len(adj)}  colours={k}  reference ops={ref}")
    report([(n, v, o, max(0.0, 1 - ref / o)) for n, v, o in raw], a.delta_max)
if __name__ == "__main__": main()
