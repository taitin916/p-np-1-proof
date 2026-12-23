#!/usr/bin/env python3
"""Runnable deficiency-equation example: TSP (travelling salesman).
Usage: python3 run.py [problem.txt] [--delta-max 0.0001]
Equation: G=(mu,gamma,A,delta_max,pi); a case (problem x inclination) succeeds
when delta <= delta_max. delta definition for this type: value deficiency (tour - optimum)/optimum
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
    pts = []
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#"): continue
        x, y = line.split(); pts.append((float(x), float(y)))
    return pts
def dist(p, q): return math.hypot(p[0] - q[0], p[1] - q[1])
def length(pts, tour):
    return sum(dist(pts[tour[i]], pts[tour[(i + 1) % len(tour)]]) for i in range(len(tour)))
def nearest(pts):
    tour, left, ops = [0], set(range(1, len(pts))), 0
    while left:
        nxt = min(left, key=lambda j: dist(pts[tour[-1]], pts[j])); ops += len(left)
        tour.append(nxt); left.remove(nxt)
    return tour, ops
def savings(pts):
    n = len(pts); routes = [[i] for i in range(n)]; ops = 0
    pairs = sorted(((dist(pts[0], pts[i]) + dist(pts[0], pts[j]) - dist(pts[i], pts[j]), i, j)
                    for i in range(1, n) for j in range(i + 1, n)), reverse=True)
    def route_of(x): return next(r for r in routes if x in r)
    for _, i, j in pairs:
        ops += 1; ri, rj = route_of(i), route_of(j)
        if ri is rj: continue
        if ri[-1] == i and rj[0] == j: ri += rj; routes.remove(rj)
        elif rj[-1] == j and ri[0] == i: rj += ri; routes.remove(ri)
        elif ri[0] == i and rj[0] == j: ri.reverse(); ri += rj; routes.remove(rj)
        elif ri[-1] == i and rj[-1] == j: rj.reverse(); ri += rj; routes.remove(rj)
    tour = [0] + [x for r in routes if 0 not in r for x in r]
    return tour, ops
def two_opt(pts, tour):
    tour, ops, improved = tour[:], 0, True
    while improved:
        improved = False
        for i in range(len(tour) - 1):
            for j in range(i + 2, len(tour)):
                ops += 1
                cand = tour[:i + 1] + tour[i + 1:j + 1][::-1] + tour[j + 1:]
                if length(pts, cand) < length(pts, tour) - 1e-9:
                    tour, improved = cand, True
    return tour, ops
def or_opt(pts, tour):
    tour, ops, improved = tour[:], 0, True
    while improved:
        improved = False
        for seg in (1, 2, 3):
            for i in range(len(tour)):
                part = [tour[(i + k) % len(tour)] for k in range(seg)]
                rest = [x for x in tour if x not in part]
                for j in range(len(rest) + 1):
                    ops += 1
                    cand = rest[:j] + part + rest[j:]
                    if length(pts, cand) < length(pts, tour) - 1e-9:
                        tour, improved = cand, True; break
                if improved: break
            if improved: break
    return tour, ops
def exact(pts):
    n = len(pts); best, ops = None, 0
    for perm in itertools.permutations(range(1, n)):
        ops += 1; L = length(pts, [0] + list(perm))
        if best is None or L < best: best = L
    return best, ops
def main():
    a = main_args(); pts = parse(open(a.problem).read())
    opt, eops = exact(pts); rows = []
    t, o = nearest(pts); rows.append(("nearest", f"tour={length(pts,t):.2f}", o, (length(pts,t)-opt)/opt))
    t, o = savings(pts); rows.append(("savings", f"tour={length(pts,t):.2f}", o, (length(pts,t)-opt)/opt))
    t2, o2 = two_opt(pts, t); rows.append(("savings+2opt", f"tour={length(pts,t2):.2f}", o+o2, (length(pts,t2)-opt)/opt))
    t3, o3 = or_opt(pts, t2); rows.append(("savings+2opt+or-opt", f"tour={length(pts,t3):.2f}", o+o2+o3, (length(pts,t3)-opt)/opt))
    rows.append(("exact(reference)", f"tour={opt:.2f}", eops, 0.0))
    print(f"problem: {a.problem}  cities={len(pts)}  optimum={opt:.4f}")
    report(rows, a.delta_max)
if __name__ == "__main__": main()
