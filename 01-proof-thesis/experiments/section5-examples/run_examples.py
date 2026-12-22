#!/usr/bin/env python3
"""Greatest value from an equation with deficiency at most 1%.

Three applications, one rule: declare goal and inclination, measure deficiency
against an exact/reference value, keep only methods with deficiency <= 0.01,
then take the greatest value (least effort among equal value).
Deterministic, seed 20261222. Writes results.json and results.csv beside itself.
"""
import csv, hashlib, itertools, json, math, os, random, statistics

ROOT = os.path.dirname(os.path.abspath(__file__))
BUDGET = 0.01

def med(xs): return statistics.median(xs) if xs else None

# ---------- Knapsack: value maximisation ----------
def knapsack_exact(items, cap):
    dp = [0]*(cap+1); ops = 0
    for w, v in items:
        for c in range(cap, w-1, -1):
            ops += 1
            if dp[c-w]+v > dp[c]: dp[c] = dp[c-w]+v
    return dp[cap], ops

def knapsack_greedy(items, cap, key):
    order = sorted(range(len(items)), key=lambda i: key(items[i]), reverse=True)
    chosen, weight, value, ops = [], 0, 0, len(items)
    for i in order:
        ops += 1
        w, v = items[i]
        if weight + w <= cap:
            chosen.append(i); weight += w; value += v
    return chosen, weight, value, ops

def knapsack_repair(items, cap, chosen, weight, value):
    """One-swap local repair: the archive of the current choice is improved
    only while the declared deficiency budget is not yet met by value alone;
    here applied always, effort counted."""
    chosen = set(chosen); ops = 0; improved = True
    while improved:
        improved = False
        for i in list(chosen):
            for j in range(len(items)):
                if j in chosen: continue
                ops += 1
                nw = weight - items[i][0] + items[j][0]
                nv = value - items[i][1] + items[j][1]
                if nw <= cap and nv > value:
                    chosen.remove(i); chosen.add(j); weight, value = nw, nv
                    improved = True; break
            if improved: break
        if not improved:
            for j in range(len(items)):
                if j in chosen: continue
                ops += 1
                if weight + items[j][0] <= cap:
                    chosen.add(j); weight += items[j][0]; value += items[j][1]
                    improved = True
    return value, ops

def run_knapsack(rng, trials=200):
    methods = {
        "density": lambda it: it[1]/it[0],
        "value": lambda it: it[1],
        "light": lambda it: -it[0],
        "balanced": lambda it: it[1]/math.sqrt(it[0]),
    }
    per = {m: {"def": [], "ops": [], "within": 0} for m in methods}
    per["density+repair"] = {"def": [], "ops": [], "within": 0}
    selected = {"feasible": 0, "def": [], "ops_ratio": [], "chosen": {}}
    exact_ops = []
    for _ in range(trials):
        n = 40
        items = []
        for _ in range(n):
            w = rng.randint(5, 60)
            v = max(1, int(w*rng.uniform(0.6, 1.8) + rng.uniform(-8, 8)))
            items.append((w, v))
        cap = int(0.45*sum(w for w, v in items))
        opt, eops = knapsack_exact(items, cap); exact_ops.append(eops)
        cands = []
        for name, key in methods.items():
            chosen, weight, value, ops = knapsack_greedy(items, cap, key)
            d = 1 - value/opt
            per[name]["def"].append(d); per[name]["ops"].append(ops)
            per[name]["within"] += d <= BUDGET
            cands.append((name, value, d, ops))
            if name == "density":
                rv, rops = knapsack_repair(items, cap, chosen, weight, value)
                rd = 1 - rv/opt; tops = ops + rops
                per["density+repair"]["def"].append(rd)
                per["density+repair"]["ops"].append(tops)
                per["density+repair"]["within"] += rd <= BUDGET
                cands.append(("density+repair", rv, rd, tops))
        feasible = [c for c in cands if c[2] <= BUDGET]
        if feasible:
            best = max(feasible, key=lambda c: (c[1], -c[3]))
            selected["feasible"] += 1
            selected["def"].append(best[2])
            selected["ops_ratio"].append(best[3]/eops)
            selected["chosen"][best[0]] = selected["chosen"].get(best[0], 0) + 1
    return {
        "trials": trials, "exact_ops_median": med(exact_ops),
        "methods": {m: {"deficiency_median": med(v["def"]),
                        "within_1pct": v["within"]/trials,
                        "ops_median": med(v["ops"])} for m, v in per.items()},
        "selected_within_budget": {
            "coverage": selected["feasible"]/trials,
            "deficiency_median": med(selected["def"]),
            "ops_ratio_vs_exact_median": med(selected["ops_ratio"]),
            "chosen_counts": selected["chosen"]},
    }

# ---------- Delivery route: cost minimisation ----------
def tour_cost(dist, tour):
    return sum(dist[tour[i]][tour[(i+1) % len(tour)]] for i in range(len(tour)))

def tsp_exact(dist):
    n = len(dist); ops = 0
    INF = float("inf")
    dp = {(1 << i, i): dist[0][i] for i in range(1, n)}
    for size in range(2, n):
        for subset in itertools.combinations(range(1, n), size):
            mask = sum(1 << i for i in subset)
            for last in subset:
                prev = mask ^ (1 << last); best = INF
                for p in subset:
                    if p == last: continue
                    ops += 1
                    val = dp.get((prev, p), INF) + dist[p][last]
                    if val < best: best = val
                dp[(mask, last)] = best
    full = (1 << n) - 1; best = INF
    for last in range(1, n):
        ops += 1
        best = min(best, dp[(full ^ 1, last)] + dist[last][0])
    return best, ops

def two_opt(dist, tour):
    n = len(tour); ops = 0; improved = True
    tour = tour[:]
    while improved:
        improved = False
        for i in range(n-1):
            for j in range(i+2, n):
                if i == 0 and j == n-1: continue
                ops += 1
                a, b, c, d = tour[i], tour[i+1], tour[j], tour[(j+1) % n]
                if dist[a][c] + dist[b][d] < dist[a][b] + dist[c][d] - 1e-9:
                    tour[i+1:j+1] = reversed(tour[i+1:j+1]); improved = True
    return tour, ops

def nearest(dist, start):
    n = len(dist); tour = [start]; seen = {start}; ops = 0
    while len(tour) < n:
        cur = tour[-1]; nxt = None; best = None
        for j in range(n):
            if j in seen: continue
            ops += 1
            if best is None or dist[cur][j] < best: best, nxt = dist[cur][j], j
        tour.append(nxt); seen.add(nxt)
    # rotate so depot 0 first (cost unchanged)
    k = tour.index(0)
    return tour[k:] + tour[:k], ops

def run_route(rng, trials=60):
    per = {m: {"def": [], "ops": [], "within": 0}
           for m in ["nearest", "nearest+2opt", "multi-start+2opt"]}
    selected = {"feasible": 0, "def": [], "ops_ratio": [], "chosen": {}}
    exact_ops = []
    for _ in range(trials):
        n = 11
        pts = [(rng.uniform(0, 100), rng.uniform(0, 100)) for _ in range(n)]
        dist = [[math.hypot(pts[i][0]-pts[j][0], pts[i][1]-pts[j][1])
                 for j in range(n)] for i in range(n)]
        opt, eops = tsp_exact(dist); exact_ops.append(eops)
        cands = []
        t, o1 = nearest(dist, 0)
        cands.append(("nearest", tour_cost(dist, t), o1))
        t2, o2 = two_opt(dist, t)
        cands.append(("nearest+2opt", tour_cost(dist, t2), o1+o2))
        best_t, best_o = t2, o1+o2
        total_o = o1+o2
        for s in range(1, n):
            ts, os_ = nearest(dist, s)
            ts, os2 = two_opt(dist, ts)
            total_o += os_ + os2
            if tour_cost(dist, ts) < tour_cost(dist, best_t): best_t = ts
        cands.append(("multi-start+2opt", tour_cost(dist, best_t), total_o))
        rows = []
        for name, cost, ops in cands:
            d = cost/opt - 1
            per[name]["def"].append(d); per[name]["ops"].append(ops)
            per[name]["within"] += d <= BUDGET
            rows.append((name, cost, d, ops))
        feasible = [r for r in rows if r[2] <= BUDGET]
        if feasible:
            best = min(feasible, key=lambda r: (r[1], r[3]))
            selected["feasible"] += 1
            selected["def"].append(best[2])
            selected["ops_ratio"].append(best[3]/eops)
            selected["chosen"][best[0]] = selected["chosen"].get(best[0], 0) + 1
    return {
        "trials": trials, "exact_ops_median": med(exact_ops),
        "methods": {m: {"deficiency_median": med(v["def"]),
                        "within_1pct": v["within"]/trials,
                        "ops_median": med(v["ops"])} for m, v in per.items()},
        "selected_within_budget": {
            "coverage": selected["feasible"]/trials,
            "deficiency_median": med(selected["def"]),
            "ops_ratio_vs_exact_median": med(selected["ops_ratio"]),
            "chosen_counts": selected["chosen"]},
    }

# ---------- Archive recognition: repeated records, zero error ----------
def run_archive(rng, records=120, presentations=(1, 2, 5, 20, 100)):
    # Each record: solving from zero costs S (declared operation model);
    # recognition costs F. Exact fingerprint: error deficiency 0.
    costs = []
    for _ in range(records):
        s = rng.randint(200, 5000)
        f = rng.randint(20, 60)
        costs.append((s, f))
    out = {}
    for m in presentations:
        zero = sum(m*s for s, f in costs)
        arch = sum(s + (m-1)*f for s, f in costs)
        out[str(m)] = {"archive_vs_resolve": arch/zero, "error_deficiency": 0.0}
    return {"records": records, "presentations": out}

def main():
    rng = random.Random(20261222)
    results = {
        "seed": 20261222, "deficiency_budget": BUDGET,
        "rule": "greatest value among methods with deficiency <= 0.01; least effort among equal value",
        "knapsack": run_knapsack(rng),
        "delivery_route": run_route(rng),
        "archive_recognition": run_archive(rng),
    }
    blob = json.dumps(results, indent=2, sort_keys=True)
    with open(os.path.join(ROOT, "results.json"), "w") as fh: fh.write(blob + "\n")
    with open(os.path.join(ROOT, "results.csv"), "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["application", "method", "deficiency_median", "within_1pct", "ops_median"])
        for app in ["knapsack", "delivery_route"]:
            for m, v in results[app]["methods"].items():
                w.writerow([app, m, f"{v['deficiency_median']:.6f}",
                            f"{v['within_1pct']:.4f}", v["ops_median"]])
    print(blob)
    print("sha256", hashlib.sha256(blob.encode()).hexdigest())

if __name__ == "__main__":
    main()
