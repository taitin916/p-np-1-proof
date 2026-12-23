#!/usr/bin/env python3
"""UNSAT deficiency sweep, delta_max from 0 to 1. Self-contained.

Declaration: SESSION-EN.md section 1, frozen in DECLARATION.lock before
this script was run. This script reads no sibling file; it regenerates
every case from the declared seeds and writes results.json, cases.csv,
sweep.csv, controls.csv, chart.png and chart.svg beside itself.
Rerunning a lone copy in a temporary folder reproduces those files
byte-identically.
"""
import csv
import json
import random
import statistics
from collections import Counter
from pathlib import Path

BASE_SEED = 20261223
N_VARS = 20
STRATA = [(4.3, 86), (6.0, 120), (10.0, 200), (20.0, 400)]
CASES_PER_STRATUM = 100
MAX_ATTEMPTS = 10000
V_NODE_CAP = 200000
GRID = [i / 100 for i in range(101)]
OUT = Path(__file__).resolve().parent


# ---------- generation (declared rules) ----------

def random_clause(rng, n):
    vs = rng.sample(range(n), 3)
    return tuple((v + 1) if rng.random() < 0.5 else -(v + 1) for v in vs)


def random_case(seed, n, m):
    rng = random.Random(seed)
    return [random_clause(rng, n) for _ in range(m)]


def planted_sat_case(seed, n, m):
    rng = random.Random(seed)
    planted = [rng.random() < 0.5 for _ in range(n)]
    clauses = []
    for _ in range(m):
        c = list(random_clause(rng, n))
        if not any(planted[abs(l) - 1] == (l > 0) for l in c):
            c[0] = -c[0]
        clauses.append(tuple(c))
    return clauses, planted


def known_delta_case(seed):
    rng = random.Random(seed)
    clauses = []
    for t in range(6):
        vs = [3 * t + 1, 3 * t + 2, 3 * t + 3]
        for mask in range(8):
            clauses.append(tuple(vs[i] if (mask >> i) & 1 else -vs[i]
                                 for i in range(3)))
    rng.shuffle(clauses)
    return clauses  # n=18, m=48, kmin=6, delta=0.125 by construction


def easy_unsat_case(seed):
    rng = random.Random(seed)
    return [(1,), (-1,)] + [random_clause(rng, N_VARS) for _ in range(84)]


# ---------- exact reference: bit-parallel exhaustion ----------

_MASK_CACHE = {}


def var_masks(n):
    if n not in _MASK_CACHE:
        total = 1 << n
        masks = []
        for i in range(n):
            block = 1 << i
            pattern = ((1 << block) - 1) << block
            size = block << 1
            while size < total:
                pattern |= pattern << size
                size <<= 1
            masks.append(pattern)
        _MASK_CACHE[n] = (masks, (1 << total) - 1)
    return _MASK_CACHE[n]


def exact_reference(clauses, n):
    """Return (kmin, witness assignment list of bool, clause-mask ops)."""
    masks, all_mask = var_masks(n)
    planes = []  # bit-planes of per-assignment violated-clause counts
    for clause in clauses:
        violated = all_mask
        for lit in clause:
            vm = masks[abs(lit) - 1]
            violated &= (~vm & all_mask) if lit > 0 else vm
        carry = violated
        j = 0
        while carry:
            if j == len(planes):
                planes.append(0)
            new_carry = planes[j] & carry
            planes[j] ^= carry
            carry = new_carry
            j += 1

    def exists_at_most(k):
        """Mask of assignments whose violated count is at most k."""
        target = k + 1  # count < k+1  <=>  count - (k+1) borrows out
        borrow = 0
        for j in range(max(len(planes), target.bit_length()) + 1):
            p = planes[j] if j < len(planes) else 0
            kj = all_mask if (target >> j) & 1 else 0
            borrow = ((~p & kj) | (~(p ^ kj) & borrow)) & all_mask
        return borrow

    lo, hi = 0, len(clauses)
    while lo < hi:
        mid = (lo + hi) // 2
        if exists_at_most(mid):
            hi = mid
        else:
            lo = mid + 1
    kmin = lo
    witness_mask = exists_at_most(kmin)
    idx = (witness_mask & -witness_mask).bit_length() - 1
    witness = [bool((idx >> i) & 1) for i in range(n)]
    return kmin, witness, len(clauses)


def recount_audit(clauses, n):
    """Second exhaustive route: explicit per-assignment counts (numpy)."""
    import numpy as np
    masks, all_mask = var_masks(n)
    total = 1 << n
    counts = np.zeros(total, dtype=np.uint16)
    for clause in clauses:
        violated = all_mask
        for lit in clause:
            vm = masks[abs(lit) - 1]
            violated &= (~vm & all_mask) if lit > 0 else vm
        raw = violated.to_bytes(total // 8, "little")
        counts += np.unpackbits(np.frombuffer(raw, dtype=np.uint8),
                                 bitorder="little")
    return int(counts.min())


# ---------- verification V: DPLL search + clause-by-clause check ----------

class VCensored(Exception):
    pass


def violated_count(clauses, assignment):
    return sum(1 for c in clauses
               if not any(assignment[abs(l) - 1] == (l > 0) for l in c))


def _simplify(clauses, lit):
    out = []
    for c in clauses:
        if lit in c:
            continue
        if -lit in c:
            nc = tuple(x for x in c if x != -lit)
            if not nc:
                return None
            out.append(nc)
        else:
            out.append(c)
    return out


def dpll(clauses, n):
    """Return (sat_bool, assignment_or_None, nodes). Raises VCensored."""
    nodes = [0]

    def solve(cls, assign):
        nodes[0] += 1
        if nodes[0] > V_NODE_CAP:
            raise VCensored
        while True:
            if any(len(c) == 0 for c in cls):
                return None
            units = [c[0] for c in cls if len(c) == 1]
            if not units:
                break
            lit = units[0]
            assign[abs(lit) - 1] = lit > 0
            cls = _simplify(cls, lit)
            if cls is None:
                return None
        if not cls:
            return assign
        lits = set()
        for c in cls:
            lits.update(c)
        pure = [l for l in lits if -l not in lits]
        if pure:
            lit = pure[0]
            assign[abs(lit) - 1] = lit > 0
            nxt = _simplify(cls, lit)
            return None if nxt is None else solve(nxt, assign)
        var = Counter(abs(l) for c in cls for l in c).most_common(1)[0][0]
        for val in (True, False):
            branch = dict(assign)
            branch[var - 1] = val
            nxt = _simplify(cls, var if val else -var)
            if nxt is None:
                continue
            got = solve(nxt, branch)
            if got is not None:
                return got
        return None

    got = solve([tuple(c) for c in clauses], {})
    if got is None:
        return False, None, nodes[0]
    assignment = [got.get(i, False) for i in range(n)]
    return True, assignment, nodes[0]


# ---------- session ----------

def main():
    strata_results = []
    case_rows = []
    sweep_counts = {}  # ratio -> list of passing counts per grid line

    for s_idx, (ratio, m) in enumerate(STRATA):
        collected = []
        attempts = 0
        sat_discarded = 0
        while len(collected) < CASES_PER_STRATUM and attempts < MAX_ATTEMPTS:
            seed = BASE_SEED + 1000000 * s_idx + attempts
            attempts += 1
            clauses = random_case(seed, N_VARS, m)
            kmin, witness, ops = exact_reference(clauses, N_VARS)
            if kmin == 0:
                sat_discarded += 1
                continue
            collected.append(dict(seed=seed, clauses=clauses, kmin=kmin,
                                  witness=witness, ops=ops))
        verified = []
        v_censored = 0
        v_nodes = []
        for j, case in enumerate(collected):
            try:
                sat, _assign, nodes = dpll(case["clauses"], N_VARS)
                v_nodes.append(nodes)
                v1_unsat = not sat
            except VCensored:
                v_censored += 1
                v1_unsat = False
            v2_ok = violated_count(case["clauses"], case["witness"]) == case["kmin"]
            ok = bool(v1_unsat and v2_ok)
            delta = case["kmin"] / m
            verified.append(ok)
            case_rows.append(dict(
                stratum_ratio=ratio, case_index=j, seed=case["seed"],
                n=N_VARS, m=m, kmin=case["kmin"], delta=round(delta, 10),
                verified_unsat=ok,
                witness="".join("1" if b else "0" for b in case["witness"])))
        deltas = [c["kmin"] / m for c in collected]
        counts = [sum(1 for d, ok in zip(deltas, verified)
                      if ok and d <= line + 1e-12) for line in GRID]
        sweep_counts[ratio] = counts
        strata_results.append(dict(
            ratio=ratio, m=m, n=N_VARS, attempts=attempts,
            sat_discarded=sat_discarded, collected=len(collected),
            verified=sum(verified), v_censored=v_censored,
            v_nodes_max=max(v_nodes) if v_nodes else None,
            v_nodes_median=statistics.median(v_nodes) if v_nodes else None,
            delta_min=min(deltas), delta_median=statistics.median(deltas),
            delta_max=max(deltas),
            kmin_min=min(c["kmin"] for c in collected),
            kmin_median=statistics.median([c["kmin"] for c in collected]),
            kmin_max=max(c["kmin"] for c in collected),
            pass_at={f"{line:.2f}": counts[i]
                     for i, line in enumerate(GRID)
                     if line in (0.0, 0.01, 0.02, 0.03, 0.04, 0.05, 0.06,
                                 0.08, 0.10, 0.11, 0.12, 0.13, 0.15, 0.20,
                                 0.50, 1.00)},
            first_line_all_pass=next(
                (GRID[i] for i, c in enumerate(counts)
                 if c == len(collected)), None),
            _cases=collected))

    all_deltas = [r["delta"] for r in case_rows if r["verified_unsat"]]
    all_pass_line = next(
        (GRID[i] for i in range(len(GRID))
         if sum(sweep_counts[r][i] for r, _ in STRATA) == len(case_rows)),
        None)

    # ---- controls ----
    # C1/C4: planted SAT claimed UNSAT; V must reject, delta-only passes.
    c1_v_rejected = 0
    c1_delta_only_pass = {f"{line:.2f}": 0 for line in GRID}
    c4_sat_decided = 0
    for j in range(100):
        clauses, _planted = planted_sat_case(BASE_SEED + 5000000 + j,
                                             N_VARS, 86)
        kmin, _w, _ops = exact_reference(clauses, N_VARS)
        delta = kmin / 86
        for line in GRID:
            if delta <= line + 1e-12:
                c1_delta_only_pass[f"{line:.2f}"] += 1
        sat, assign, _nodes = dpll(clauses, N_VARS)
        if sat and violated_count(clauses, assign) == 0:
            c1_v_rejected += 1
            c4_sat_decided += 1
    # C2: kmin witness of r=4.3 stratum claimed satisfying; checker rejects.
    c2_rejected = 0
    for case in strata_results[0]["_cases"]:
        if violated_count(case["clauses"], case["witness"]) > 0:
            c2_rejected += 1
    # C3: known-delta disjoint triples.
    c3_exact = 0
    for j in range(20):
        clauses = known_delta_case(BASE_SEED + 6000000 + j)
        kmin, witness, _ops = exact_reference(clauses, 18)
        if kmin == 6 and violated_count(clauses, witness) == 6:
            c3_exact += 1
    # C4 easy UNSAT.
    c4_unsat_decided = 0
    for j in range(20):
        clauses = easy_unsat_case(BASE_SEED + 7000000 + j)
        kmin, _w, _ops = exact_reference(clauses, N_VARS)
        sat, _a, _nodes = dpll(clauses, N_VARS)
        if kmin >= 1 and not sat:
            c4_unsat_decided += 1
    # C5 recount audit, first 5 per stratum.
    c5_agree = 0
    for s in strata_results:
        for case in s["_cases"][:5]:
            if recount_audit(case["clauses"], N_VARS) == case["kmin"]:
                c5_agree += 1

    controls = dict(
        C1_planted_sat_claimed_unsat=dict(
            denominator=100, v_rejected=c1_v_rejected,
            delta_only_pass_at_0_00=c1_delta_only_pass["0.00"],
            delta_only_pass_at_0_05=c1_delta_only_pass["0.05"],
            delta_only_pass_at_1_00=c1_delta_only_pass["1.00"],
            v_filtered_pass=100 - c1_v_rejected),
        C2_witness_claimed_satisfying=dict(denominator=100,
                                           checker_rejected=c2_rejected),
        C3_known_delta_0_125=dict(denominator=20, exact_kmin_6=c3_exact),
        C4_easy=dict(planted_sat_denominator=100,
                     sat_decided_with_checked_witness=c4_sat_decided,
                     easy_unsat_denominator=20,
                     unsat_decided=c4_unsat_decided),
        C5_recount_audit=dict(denominator=20, agree=c5_agree))
    gates_pass = (c1_v_rejected == 100 and c2_rejected == 100
                  and c3_exact == 20 and c4_sat_decided == 100
                  and c4_unsat_decided == 20 and c5_agree == 20)

    med = {s["ratio"]: s["delta_median"] for s in strata_results}
    p1_count = sweep_counts[4.3][GRID.index(0.05)]
    predictions = dict(
        P1_open=dict(line=0.05, stratum_ratio=4.3, passing=p1_count,
                     denominator=100,
                     verdict=("win" if p1_count >= 80 else
                              "lose" if p1_count < 50 else "undecided")),
        P2_open=dict(median_delta_r20=med[20.0],
                     median_delta_r4_3=med[4.3],
                     difference=med[20.0] - med[4.3],
                     denominator_each=100,
                     verdict=("win" if med[20.0] - med[4.3] >= 0.03 else
                              "lose" if med[20.0] - med[4.3] < 0.01
                              else "undecided")),
        P3_open=dict(first_grid_line_all_400_pass=all_pass_line,
                     verdict=("win" if all_pass_line is not None
                              and all_pass_line <= 0.10 else
                              "lose" if all_pass_line is None
                              or all_pass_line >= 0.12 else "undecided")),
        P4_known=dict(theoretical_ceiling_delta=0.125,
                      observed_delta_max=max(all_deltas),
                      lines_0_13_to_1_00_identical=all(
                          sweep_counts[r][GRID.index(0.13)]
                          == sweep_counts[r][GRID.index(1.00)]
                          for r, _ in STRATA)),
        P5_known=dict(monotone=all(
            all(sweep_counts[r][i] <= sweep_counts[r][i + 1]
                for i in range(len(GRID) - 1)) for r, _ in STRATA)))

    for s in strata_results:
        del s["_cases"]
    results = dict(
        session="unsat-deficiency-range-20261223",
        date="2026-12-23",
        declaration="SESSION-EN.md section 1, frozen before the run",
        denominator_pi="m clauses per case; delta = kmin / m",
        grid_lines=101, grid_step=0.01, grid_range=[0.0, 1.0],
        strata=strata_results,
        all_cases=dict(collected=len(case_rows),
                       verified=sum(r["verified_unsat"] for r in case_rows),
                       delta_min=min(all_deltas),
                       delta_median=statistics.median(all_deltas),
                       delta_max=max(all_deltas),
                       first_grid_line_all_pass=all_pass_line),
        controls=controls, control_gates_pass=gates_pass,
        predictions=predictions)
    (OUT / "results.json").write_text(
        json.dumps(results, indent=2, sort_keys=True) + "\n",
        encoding="utf-8")

    with open(OUT / "cases.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(case_rows[0].keys()))
        w.writeheader()
        w.writerows(case_rows)
    with open(OUT / "sweep.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["delta_max_line"] +
                   [f"pass_r{r}_of_100" for r, _ in STRATA] +
                   ["planted_wrong_delta_only_pass_of_100",
                    "planted_wrong_v_filtered_pass_of_100"])
        for i, line in enumerate(GRID):
            w.writerow([f"{line:.2f}"] +
                       [sweep_counts[r][i] for r, _ in STRATA] +
                       [c1_delta_only_pass[f"{line:.2f}"],
                        100 - c1_v_rejected])
    with open(OUT / "controls.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["control", "denominator", "passed_gate_count"])
        w.writerow(["C1 planted SAT claimed UNSAT, V rejects", 100,
                    c1_v_rejected])
        w.writerow(["C2 witness claimed satisfying, checker rejects", 100,
                    c2_rejected])
        w.writerow(["C3 known delta 0.125, reference exact", 20, c3_exact])
        w.writerow(["C4 planted SAT decided SAT, witness checked", 100,
                    c4_sat_decided])
        w.writerow(["C4 easy UNSAT decided UNSAT", 20, c4_unsat_decided])
        w.writerow(["C5 recount audit agrees with kmin", 20, c5_agree])

    make_chart(sweep_counts, c1_delta_only_pass, 100 - c1_v_rejected,
               all_pass_line)
    print(json.dumps({k: results[k] for k in
                      ("all_cases", "controls", "control_gates_pass",
                       "predictions")}, indent=2, sort_keys=True))
    for s in strata_results:
        print(s["ratio"], "attempts", s["attempts"], "sat_discarded",
              s["sat_discarded"], "delta median", round(s["delta_median"], 6),
              "min", round(s["delta_min"], 6), "max",
              round(s["delta_max"], 6), "pass@0.05", s["pass_at"]["0.05"],
              "all-pass line", s["first_line_all_pass"])


def make_chart(sweep_counts, wrong_delta_only, wrong_v_filtered,
               all_pass_line):
    import matplotlib
    matplotlib.use("Agg")
    matplotlib.rcParams["svg.hashsalt"] = "unsat-deficiency-20261223"
    matplotlib.rcParams["font.family"] = "DejaVu Sans"
    import matplotlib.pyplot as plt

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5.2),
                                   gridspec_kw={"width_ratios": [1.35, 1]})
    styles = {4.3: ("o", "-"), 6.0: ("s", "-"), 10.0: ("^", "-"),
              20.0: ("D", "-")}
    for ratio, m in STRATA:
        frac = [c / 100 for c in sweep_counts[ratio]]
        marker, ls = styles[ratio]
        label = f"r={ratio:g} (m={m}, denominator 100 cases)"
        ax1.plot(GRID, frac, marker=marker, ms=3, ls=ls, lw=1.6,
                 label=label, markevery=5)
        ax2.plot(GRID, frac, marker=marker, ms=3, ls=ls, lw=1.6,
                 label=label, markevery=2)
    wrong = [wrong_delta_only[f"{line:.2f}"] / 100 for line in GRID]
    ax2.plot(GRID, wrong, color="crimson", ls="--", lw=1.6,
             label="planted wrong UNSAT claim, δ line only "
                   "(denominator 100 claims)")
    ax2.plot(GRID, [wrong_v_filtered / 100] * len(GRID), color="crimson",
             ls=":", lw=2.0,
             label="planted wrong claim after verification V "
                   "(denominator 100 claims)")
    for ax in (ax1, ax2):
        ax.axvline(0.125, color="gray", lw=1.0, ls="-.")
        ax.set_ylim(-0.04, 1.08)
        ax.set_ylabel("passing fraction\n(denominator: 100 cases per stratum)",
                      fontsize=9)
        ax.grid(alpha=0.3)
        ax.tick_params(labelsize=9)
    ax1.set_xlim(0, 1)
    ax1.set_xlabel("δmax line — permitted deficiency, shortfall allowance\n"
                   "(δ = kmin / π, π = m clauses; line swept 0 to 1)",
                   fontsize=9)
    ax1.set_title("Full range 0 to 1: entry stops, line keeps loosening",
                  fontsize=10)
    ax1.annotate("δ = 0.125 ceiling\n(known: 7/8 argument)",
                 xy=(0.125, 0.55), xytext=(0.30, 0.42), fontsize=8.5,
                 arrowprops={"arrowstyle": "->", "lw": 0.9})
    if all_pass_line is not None:
        ax1.annotate(f"all 400 verified cases pass\nby δmax = {all_pass_line:.2f}",
                     xy=(all_pass_line, 1.0), xytext=(0.42, 0.86),
                     fontsize=8.5,
                     arrowprops={"arrowstyle": "->", "lw": 0.9})
    ax1.legend(fontsize=8, loc="lower right")
    ax2.set_xlim(0, 0.15)
    ax2.set_xlabel("δmax line (zoom 0 to 0.15)\n"
                   "(δ = kmin / π, π = m clauses)", fontsize=9)
    ax2.set_title("Zoom: where cases enter, and what V removes", fontsize=10)
    ax2.legend(fontsize=7.5, loc="center right")
    fig.suptitle("Verified UNSAT cases across the deficiency range 0 to 1 "
                 "(n = 20, exact reference, V before δ)", fontsize=11.5)
    fig.tight_layout(rect=[0, 0, 1, 0.94])
    fig.savefig(OUT / "chart.png", dpi=200)
    fig.savefig(OUT / "chart.svg", metadata={"Date": None})
    plt.close(fig)


if __name__ == "__main__":
    main()
