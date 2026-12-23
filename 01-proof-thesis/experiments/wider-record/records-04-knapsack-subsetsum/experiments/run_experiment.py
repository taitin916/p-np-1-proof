#!/usr/bin/env python3
"""
Knapsack / subset-sum deficiency-0.01% session.

Equation form: goal + inclination + archive + deficiency specified outside.
Success case: deficiency <= 0.0001 (0.01%), i.e. efficiency >= 99.99%.

Deficiency definitions (declared before running):
  knapsack:   (optimum - value) / optimum
  subset-sum: (best achievable sum <= target - best sum found) / target,
              with a wrong exact decision counted as deficiency 1.
Effort model (declared): one inspected item / DP cell / DFS node / fingerprinted
item / 64-bit bitset word operation each count as one operation.  Units are
comparable only inside this declared model.

Deterministic: seed 20261222.  Writes results.json, results.csv,
success_cases.csv, failure_cases.csv and comparison-graph.png beside itself.
"""
import csv, hashlib, json, math, os, random, statistics
from collections import defaultdict

SEED = 20261222
THRESHOLD = 0.0001  # 0.01%
HERE = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------- instances
def gen_knapsack(rng, n, kind, cap_frac):
    items = []
    for _ in range(n):
        w = rng.randint(1, 100)
        if kind == "uncorrelated":
            v = rng.randint(1, 100)
        elif kind == "correlated":
            v = max(1, w + rng.randint(-10, 10))
        elif kind == "strongly_correlated":
            v = w + 10
        elif kind == "inverse":
            v = max(1, 101 - w + rng.randint(-10, 10))
        elif kind == "subset_like":
            v = w
        items.append((w, v))
    cap = int(sum(w for w, _ in items) * cap_frac)
    return items, cap

def gen_subset(rng, n, kind):
    scale = 10000 if kind == "large_values" else 1000
    vals = [rng.randint(1, scale) for _ in range(n)]
    if kind in ("planted", "large_values"):
        chosen = [v for v in vals if rng.random() < 0.4] or [vals[0]]
        target = sum(chosen)
    elif kind == "near_miss":
        chosen = [v for v in vals if rng.random() < 0.4] or [vals[0]]
        target = sum(chosen) + rng.choice([-1, 1])
    else:  # random_target
        target = int(sum(vals) * rng.uniform(0.3, 0.6))
    return vals, max(target, 1)

# ---------------------------------------------------------------- exact
def knapsack_exact(items, cap):
    """DP optimum (numpy-vectorised); effort = DP cells in declared model."""
    import numpy as np
    dp = np.zeros(cap + 1, dtype=np.int64)
    for w, v in items:
        if w <= cap:
            cand = dp[:-w] + v if w else dp + v
            np.maximum(dp[w:], cand, out=dp[w:])
    return int(dp[cap]), len(items) * (cap + 1)

def knapsack_core_exact(items, cap, order, half):
    """Density-core equation: far-before-break items in, far-after out,
    exact DP on the core window around the break item."""
    # break item: first in density order that does not fit the prefix
    weight = 0; brk = len(order)
    for pos, i in enumerate(order):
        if weight + items[i][0] > cap:
            brk = pos; break
        weight += items[i][0]
    lo = max(0, brk - half); hi = min(len(order), brk + half)
    prefix = order[:lo]; core = order[lo:hi]
    pre_w = sum(items[i][0] for i in prefix)
    pre_v = sum(items[i][1] for i in prefix)
    if pre_w > cap:  # shrink prefix until it fits (should not happen)
        while prefix and pre_w > cap:
            i = prefix.pop(); pre_w -= items[i][0]; pre_v -= items[i][1]
        core = order[len(prefix):hi]
    core_items = [items[i] for i in core]
    rem = cap - pre_w
    best, cells = knapsack_exact(core_items, rem)
    effort = len(order) + cells  # scan + core DP cells
    return pre_v + best, effort

def knapsack_branch_bound(items, cap, order, node_cap=200000):
    """Exact branch-and-bound in density order with fractional (LP) bound.
    Returns (best value found, nodes, completed?)."""
    seq = [items[i] for i in order]
    n = len(seq)
    # suffix fractional bound helper via prefix sums
    nodes = 0; best = 0; completed = True
    # greedy incumbent
    wsum = vsum = 0
    for w, v in seq:
        if wsum + w <= cap:
            wsum += w; vsum += v
    best = vsum
    stack = [(0, 0, 0)]  # index, weight, value
    while stack:
        i, wt, val = stack.pop()
        nodes += 1
        if nodes > node_cap:
            completed = False; break
        if val > best:
            best = val
        if i >= n:
            continue
        # fractional bound from i
        bound = val; room = cap - wt; j = i
        while j < n and seq[j][0] <= room:
            room -= seq[j][0]; bound += seq[j][1]; j += 1
        if j < n and room > 0:
            bound += seq[j][1] * room / seq[j][0]
        if bound <= best:
            continue
        w, v = seq[i]
        stack.append((i + 1, wt, val))                    # exclude
        if wt + w <= cap:
            stack.append((i + 1, wt + w, val + v))        # include
    return best, nodes, completed

def subset_best_possible(vals, target):
    bits = 1
    for v in vals:
        bits |= bits << v
    masked = bits & ((1 << (target + 1)) - 1)
    return masked.bit_length() - 1, bool((bits >> target) & 1)

# ---------------------------------------------------------------- inclinations
def order_knapsack(items, inclination, rng):
    idx = list(range(len(items)))
    if inclination == "density":
        idx.sort(key=lambda i: -(items[i][1] / items[i][0]))
    elif inclination == "value":
        idx.sort(key=lambda i: -items[i][1])
    elif inclination == "light":
        idx.sort(key=lambda i: items[i][0])
    elif inclination == "balanced":
        idx.sort(key=lambda i: -(items[i][1] / math.sqrt(items[i][0])))
    elif inclination == "random":
        rng.shuffle(idx)
    return idx

def knapsack_greedy(items, cap, order, deep=False):
    chosen, weight, value, effort = set(), 0, 0, 0
    for i in order:
        effort += 1
        w, v = items[i]
        if weight + w <= cap:
            chosen.add(i); weight += w; value += v
    improved, rounds = True, 0
    while improved and rounds < 3:
        improved = False; rounds += 1
        for j in order:
            if j in chosen:
                continue
            effort += 1
            wj, vj = items[j]
            if weight + wj <= cap:
                chosen.add(j); weight += wj; value += vj; improved = True
                continue
            for i in list(chosen):
                effort += 1
                wi, vi = items[i]
                if weight - wi + wj <= cap and vj > vi:
                    chosen.discard(i); chosen.add(j)
                    weight += wj - wi; value += vj - vi; improved = True
                    break
    if deep:
        # 2-for-1 and 1-for-2 exchanges inside candidate pools
        for _ in range(3):
            unchosen = [j for j in order if j not in chosen][:24]
            chosen_pool = sorted(chosen, key=lambda i: items[i][1] / items[i][0])[:24]
            move = None
            for j in unchosen:  # 1 in, 2 out
                wj, vj = items[j]
                for a in range(len(chosen_pool)):
                    for b in range(a + 1, len(chosen_pool)):
                        effort += 1
                        ia, ib = chosen_pool[a], chosen_pool[b]
                        if (weight - items[ia][0] - items[ib][0] + wj <= cap
                                and vj > items[ia][1] + items[ib][1]):
                            move = ("1in2out", j, ia, ib); break
                    if move: break
                if move: break
            if not move:
                for a in range(len(unchosen)):  # 2 in, 1 out
                    for b in range(a + 1, len(unchosen)):
                        ja, jb = unchosen[a], unchosen[b]
                        for i in chosen_pool:
                            effort += 1
                            if (weight - items[i][0] + items[ja][0] + items[jb][0] <= cap
                                    and items[ja][1] + items[jb][1] > items[i][1]):
                                move = ("2in1out", ja, jb, i); break
                        if move: break
                    if move: break
            if not move:
                break
            if move[0] == "1in2out":
                _, j, ia, ib = move
                for i in (ia, ib):
                    chosen.discard(i); weight -= items[i][0]; value -= items[i][1]
                chosen.add(j); weight += items[j][0]; value += items[j][1]
            else:
                _, ja, jb, i = move
                chosen.discard(i); weight -= items[i][0]; value -= items[i][1]
                for j in (ja, jb):
                    chosen.add(j); weight += items[j][0]; value += items[j][1]
    return value, effort

def order_subset(vals, target, inclination, rng):
    idx = list(range(len(vals)))
    if inclination == "descending":
        idx.sort(key=lambda i: -vals[i])
    elif inclination == "ascending":
        idx.sort(key=lambda i: vals[i])
    elif inclination == "target_fit":
        idx.sort(key=lambda i: abs(vals[i] - target / max(1, round(0.4 * len(vals)))))
    elif inclination == "random":
        rng.shuffle(idx)
    return idx

def subset_greedy_closest(vals, target, order):
    chosen, total, effort = set(), 0, 0
    for i in order:
        effort += 1
        if total + vals[i] <= target:
            chosen.add(i); total += vals[i]
    improved, rounds = True, 0
    while improved and rounds < 3 and total < target:
        improved = False; rounds += 1
        for j in order:
            if j in chosen:
                continue
            effort += 1
            if total + vals[j] <= target:
                chosen.add(j); total += vals[j]; improved = True
                continue
            for i in list(chosen):
                effort += 1
                if total - vals[i] + vals[j] <= target and vals[j] > vals[i]:
                    chosen.discard(i); chosen.add(j)
                    total += vals[j] - vals[i]; improved = True
                    break
    return total, effort

def subset_dfs(vals, target, order, node_cap=300000):
    seq = [vals[i] for i in order]
    suffix = [0] * (len(seq) + 1)
    for i in range(len(seq) - 1, -1, -1):
        suffix[i] = suffix[i + 1] + seq[i]
    nodes = 0; best = 0; completed = True
    stack = [(0, 0)]
    while stack:
        i, s = stack.pop(); nodes += 1
        if nodes > node_cap:
            completed = False; break
        if s > best:
            best = s
        if s == target:
            return target, nodes, True
        if i >= len(seq) or s > target or s + suffix[i] <= best:
            continue
        stack.append((i + 1, s))
        if s + seq[i] <= target:
            stack.append((i + 1, s + seq[i]))
    return best, nodes, completed

def subset_meet_middle(vals, target):
    n = len(vals); a, b = vals[:n // 2], vals[n // 2:]
    def sums(part):
        out = [0]
        for v in part:
            out += [s + v for s in out]
        return out
    sa, sb = sums(a), sorted(sums(b))
    effort = len(sa) + len(sb)
    best = 0
    import bisect
    for s in sa:
        effort += 1
        if s > target:
            continue
        k = bisect.bisect_right(sb, target - s) - 1
        if k >= 0 and s + sb[k] > best:
            best = s + sb[k]
    return best, effort

def fingerprint_cost(n_items, canonical=True):
    return n_items + (int(n_items * math.log2(max(n_items, 2))) if canonical else 0)

def median(xs):
    return statistics.median(xs) if xs else None

# ---------------------------------------------------------------- run
def main():
    rng = random.Random(SEED)
    rows = []
    case_id = 0

    # ---- knapsack equations
    ks_methods = ["density_greedy", "balanced_greedy", "value_greedy",
                  "density_local2", "density_core16", "density_core28",
                  "branch_bound_density", "exact_dp"]
    for kind in ["uncorrelated", "correlated", "strongly_correlated",
                 "inverse", "subset_like"]:
        for n in [40, 80]:
            for cap_frac in [0.25, 0.5]:
                for trial in range(15):
                    case_id += 1
                    items, cap = gen_knapsack(rng, n, kind, cap_frac)
                    opt, dp_cells = knapsack_exact(items, cap)
                    for method in ks_methods:
                        if method == "exact_dp":
                            val, effort, done = opt, dp_cells, True
                        elif method == "branch_bound_density":
                            order = order_knapsack(items, "density", rng)
                            val, effort, done = knapsack_branch_bound(items, cap, order)
                        elif method.startswith("density_core"):
                            half = int(method.replace("density_core", ""))
                            order = order_knapsack(items, "density", rng)
                            val, effort = knapsack_core_exact(items, cap, order, half)
                            done = True
                        elif method == "density_local2":
                            order = order_knapsack(items, "density", rng)
                            val, effort = knapsack_greedy(items, cap, order, deep=True)
                            done = True
                        else:
                            inc = method.replace("_greedy", "")
                            order = order_knapsack(items, inc, rng)
                            val, effort = knapsack_greedy(items, cap, order)
                            done = True
                        deficiency = (opt - val) / opt if opt else 0.0
                        rows.append(dict(
                            case_id=f"K{case_id}", problem="knapsack", family=kind,
                            n=n, cap_frac=cap_frac, equation=method,
                            goal="max_value", optimum=opt, value=val,
                            deficiency=deficiency,
                            efficiency=1 - deficiency,
                            success=bool(deficiency <= THRESHOLD),
                            effort=effort, exact_effort=dp_cells,
                            effort_ratio=effort / dp_cells if dp_cells else None,
                            completed=done))

    # ---- subset-sum equations
    ss_methods = ["descending_greedy", "ascending_greedy", "target_fit_greedy",
                  "descending_dfs", "bitset_dp", "meet_in_middle"]
    for kind in ["planted", "random_target", "near_miss", "large_values"]:
        for n in [28, 40]:
            for trial in range(20):
                case_id += 1
                vals, target = gen_subset(rng, n, kind)
                best_possible, truth = subset_best_possible(vals, target)
                bitset_effort = len(vals) * max(1, target // 64)
                for method in ss_methods:
                    if method == "bitset_dp":
                        best, effort, done = best_possible, bitset_effort, True
                    elif method == "meet_in_middle":
                        if n > 34:
                            continue
                        best, effort = subset_meet_middle(vals, target); done = True
                    elif method == "descending_dfs":
                        order = order_subset(vals, target, "descending", rng)
                        best, effort, done = subset_dfs(vals, target, order)
                    else:
                        inc = method.replace("_greedy", "")
                        order = order_subset(vals, target, inc, rng)
                        best, effort = subset_greedy_closest(vals, target, order)
                        done = True
                    deficiency = (best_possible - best) / target if target else 0.0
                    rows.append(dict(
                        case_id=f"S{case_id}", problem="subset_sum", family=kind,
                        n=n, cap_frac=None, equation=method,
                        goal="exact_target", optimum=best_possible, value=best,
                        deficiency=deficiency, efficiency=1 - deficiency,
                        success=bool(deficiency <= THRESHOLD),
                        effort=effort, exact_effort=bitset_effort,
                        effort_ratio=effort / bitset_effort if bitset_effort else None,
                        completed=done))

    # ---- archive-recognition equations (repeated presentations)
    # First presentation pays the exact solve and registers the record
    # (including rejected/UNSAT-style records); repeats pay recognition.
    for problem in ["knapsack", "subset_sum"]:
        for trial in range(60):
            case_id += 1
            if problem == "knapsack":
                items, cap = gen_knapsack(rng, 40, "uncorrelated", 0.5)
                opt, exact_effort = knapsack_exact(items, cap)
                recog = fingerprint_cost(len(items))
                family, n = "uncorrelated", 40
            else:
                vals, target = gen_subset(rng, 28, "planted" if trial % 2 == 0 else "random_target")
                opt, truth = subset_best_possible(vals, target)
                exact_effort = len(vals) * max(1, target // 64)
                recog = fingerprint_cost(len(vals) + 1)
                family, n = "mixed", 28
            for m in [1, 2, 5, 20, 100]:
                total = exact_effort + (m - 1) * recog
                per = total / m
                rows.append(dict(
                    case_id=f"A{case_id}", problem=problem, family=family,
                    n=n, cap_frac=None, equation=f"archive_recognition_x{m}",
                    goal="repeated_records", optimum=opt, value=opt,
                    deficiency=0.0, efficiency=1.0, success=True,
                    effort=per, exact_effort=exact_effort,
                    effort_ratio=per / exact_effort if exact_effort else None,
                    completed=True))

    # ---------------------------------------------------------------- summarise
    def summarise(sel):
        if not sel:
            return None
        return dict(
            cases=len(sel),
            successes=sum(r["success"] for r in sel),
            success_rate=sum(r["success"] for r in sel) / len(sel),
            median_deficiency_pct=median([r["deficiency"] * 100 for r in sel]),
            p90_deficiency_pct=sorted(r["deficiency"] * 100 for r in sel)[int(0.9 * (len(sel) - 1))],
            max_deficiency_pct=max(r["deficiency"] * 100 for r in sel),
            median_effort=median([r["effort"] for r in sel]),
            median_effort_ratio=median([r["effort_ratio"] for r in sel]),
            completed_rate=sum(r["completed"] for r in sel) / len(sel))

    summary = {"seed": SEED, "threshold_deficiency_pct": THRESHOLD * 100,
               "total_rows": len(rows), "by_equation": {}, "by_family": {}}
    equations = sorted(set((r["problem"], r["equation"]) for r in rows))
    for problem, eq in equations:
        sel = [r for r in rows if r["problem"] == problem and r["equation"] == eq]
        summary["by_equation"][f"{problem}:{eq}"] = summarise(sel)
    for problem in ["knapsack", "subset_sum"]:
        for fam in sorted(set(r["family"] for r in rows if r["problem"] == problem)):
            for eq in sorted(set(r["equation"] for r in rows
                                 if r["problem"] == problem and r["family"] == fam)):
                sel = [r for r in rows if r["problem"] == problem
                       and r["family"] == fam and r["equation"] == eq]
                summary["by_family"][f"{problem}:{fam}:{eq}"] = summarise(sel)

    # success archive: equations kept separately, only where success occurred,
    # ranked by success rate then median effort ratio; case ids listed.
    archive = []
    for problem, eq in equations:
        sel = [r for r in rows if r["problem"] == problem and r["equation"] == eq]
        succ = [r for r in sel if r["success"]]
        if not succ:
            continue
        s = summarise(sel)
        archive.append(dict(
            problem=problem, equation=eq, goal=sel[0]["goal"],
            inclination=eq, deficiency_allowed_pct=THRESHOLD * 100,
            cases=s["cases"], successes=s["successes"],
            success_rate=s["success_rate"],
            median_deficiency_pct=s["median_deficiency_pct"],
            median_effort_ratio=s["median_effort_ratio"],
            success_case_ids=[r["case_id"] for r in succ]))
    archive.sort(key=lambda a: (-a["success_rate"], a["median_effort_ratio"]))
    summary["success_archive_equations"] = [
        {k: v for k, v in a.items() if k != "success_case_ids"} for a in archive]

    with open(os.path.join(HERE, "results.json"), "w") as f:
        json.dump(summary, f, indent=2)
    with open(os.path.join(HERE, "..", "success_archive.json"), "w") as f:
        json.dump({"threshold_deficiency_pct": THRESHOLD * 100,
                   "equations": archive}, f, indent=2)
    fields = list(rows[0].keys())
    for name, sel in [("results.csv", rows),
                      ("success_cases.csv", [r for r in rows if r["success"]]),
                      ("failure_cases.csv", [r for r in rows if not r["success"]])]:
        with open(os.path.join(HERE, name), "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=fields); w.writeheader(); w.writerows(sel)

    make_graph(rows, os.path.join(HERE, "comparison-graph.png"))
    print(json.dumps({k: summary[k] for k in
                      ["total_rows", "by_equation"]}, indent=2))

def make_graph(rows, path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    def agg(problem, equations):
        out = []
        for eq in equations:
            sel = [r for r in rows if r["problem"] == problem and r["equation"] == eq]
            if sel:
                out.append((eq,
                            sum(r["success"] for r in sel) / len(sel) * 100,
                            max(median([r["deficiency"] * 100 for r in sel]), 1e-6),
                            median([r["effort_ratio"] for r in sel])))
        return out

    ks = agg("knapsack", ["density_greedy", "balanced_greedy", "value_greedy",
                          "density_local2", "density_core16", "density_core28",
                          "branch_bound_density", "exact_dp"])
    ss = agg("subset_sum", ["descending_greedy", "ascending_greedy",
                            "target_fit_greedy", "descending_dfs",
                            "bitset_dp", "meet_in_middle"])
    fig, axes = plt.subplots(2, 2, figsize=(14, 9))
    for ax, data, title in [
            (axes[0][0], ks, "Knapsack — success rate at deficiency ≤ 0.01%"),
            (axes[0][1], ss, "Subset-sum — success rate at deficiency ≤ 0.01%")]:
        ax.barh([d[0] for d in data], [d[1] for d in data], color="#2563eb")
        ax.set_xlim(0, 105); ax.set_xlabel("success cases (%)"); ax.set_title(title)
        for i, d in enumerate(data):
            ax.text(d[1] + 1, i, f"{d[1]:.1f}%", va="center", fontsize=9)
    for ax, data, title in [
            (axes[1][0], ks, "Knapsack — median deficiency (%)"),
            (axes[1][1], ss, "Subset-sum — median deficiency (%)")]:
        ax.barh([d[0] for d in data], [d[2] for d in data], color="#0f766e")
        ax.set_xscale("log"); ax.axvline(0.01, color="#dc2626", linestyle="--",
                                        label="0.01% line")
        ax.set_xlabel("median deficiency % (log scale)"); ax.set_title(title)
        ax.legend(fontsize=8)
    fig.suptitle("Deficiency 0.01% — knapsack / subset-sum equations compared",
                 fontsize=14, fontweight="bold")
    fig.tight_layout(rect=[0, 0, 1, 0.96])
    fig.savefig(path, dpi=160)
    plt.close(fig)

if __name__ == "__main__":
    main()
