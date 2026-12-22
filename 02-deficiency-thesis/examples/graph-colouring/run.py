#!/usr/bin/env python3
"""Runnable deficiency-equation example: Graph colouring.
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
    ok = rec(); return ok, ops[0], dict(colour)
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
        ok, ops, colour = solve(k, adj, fn)
        verified = (not ok) or (len(colour) == len(adj) and
                                all(colour[u] != colour[v] for u in adj for v in adj[u]))
        raw.append((name, f"{k}-colourable={ok}", ops, ok, verified))
    consensus = max({r[3] for r in raw}, key=lambda v: sum(1 for r in raw if r[3] == v))
    ref = min(r[2] for r in raw)
    print(f"problem: {a.problem}  vertices={len(adj)}  colours={k}  reference ops={ref}")
    # delta: 0 iff verdict agrees with the exact-solver consensus and, when
    # colourable, the colouring verifies edge by edge.
    report([(n, v, o, 0.0 if ok == consensus and ver else 1.0, max(0.0, o / ref - 1))
            for n, v, o, ok, ver in raw], a.delta_max)
if __name__ == "__main__": main()
