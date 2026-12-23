#!/usr/bin/env python3
"""What if P = NP - 1? Three declared meanings of minus one, measured.
Self-contained, deterministic. Writes results.json and cells.csv beside itself.
"""
import csv, json, random, statistics
from pathlib import Path

HERE = Path(__file__).parent
SIZES = [12, 16, 20, 24]
CASES = 100
RATIO = 4.26

def gen(n, rng):
    planted = [rng.random() < 0.5 for _ in range(n)]
    m = round(RATIO * n)
    clauses = []
    while len(clauses) < m:
        vs = rng.sample(range(n), 3)
        lits = [(v, rng.random() < 0.5) for v in vs]  # (var, is_positive)
        if any(planted[v] == pos for v, pos in lits):
            clauses.append(lits)
    return planted, clauses

def verify(assign, clauses):
    """Independent V. Returns (ok, literal_checks)."""
    checks = 0
    for lits in clauses:
        sat = False
        for v, pos in lits:
            checks += 1
            if assign[v] == pos:
                sat = True
                break
        if not sat:
            return False, checks
    return True, checks

def walksat(n, clauses, rng, budget_checks):
    """Directed local search (inclination): flip a var in a random unsat clause."""
    assign = [rng.random() < 0.5 for _ in range(n)]
    checks = 0
    while checks < budget_checks:
        unsat = []
        for lits in clauses:
            checks += 1
            if not any(assign[v] == pos for v, pos in lits):
                unsat.append(lits)
        if not unsat:
            ok, _ = verify(assign, clauses)
            return ok, checks
        lits = rng.choice(unsat)
        v, _ = rng.choice(lits)
        assign[v] = not assign[v]
    ok, _ = verify(assign, clauses)
    return ok, checks

def main():
    rows = []
    summary = {}
    for n in SIZES:
        budget = 25 * n * n
        one_op_ratios, verify_costs = [], []
        missing = {k: {"success": 0, "checks": []} for k in [0, 1, 2, 4, 8]}
        blind_positions = []
        factor = {"full": 0, "minus_archive": 0, "minus_inclination_checks": [],
                  "minus_confirmation_reported": 0, "minus_confirmation_verified": 0}
        controls = {"archive_seen": 0, "wrong_rejected": 0, "wrong_total": 0,
                    "shuffled_accepted": 0}
        certs = []
        instances = []
        for i in range(CASES):
            rng = random.Random(1_000_000 * n + i)
            planted, clauses = gen(n, rng)
            instances.append((planted, clauses))
            certs.append(planted)
        for i, (planted, clauses) in enumerate(instances):
            rng = random.Random(2_000_000 * n + i)
            ok, vcost = verify(planted, clauses)
            assert ok
            verify_costs.append(vcost)
            one_op_ratios.append(1.0 / vcost)
            # missing-k-bits arm: enumerate completions in fixed order
            for k in missing:
                withheld = list(range(k))
                tries = 0
                found = False
                for mask in range(1 << k):
                    cand = list(planted)
                    for j, v in enumerate(withheld):
                        cand[v] = bool((mask >> j) & 1)
                    tries += 1
                    okc, _ = verify(cand, clauses)
                    if okc:
                        found = True
                        break
                missing[k]["success"] += int(found)
                missing[k]["checks"].append(tries)
            # blind position of planted in full enumeration (analytic)
            pos = 0
            for j, b in enumerate(planted):
                if b:
                    pos |= (1 << j)
            blind_positions.append(pos + 1)
            # factor arm
            factor["full"] += 1  # archive cert + V
            okw, _ = walksat(n, clauses, rng, budget)
            factor["minus_archive"] += int(okw)
            # minus inclination: random order of the 2 completions of 1 missing bit
            order = [False, True]
            rng.shuffle(order)
            tries = 0
            for val in order:
                cand = list(planted); cand[0] = val; tries += 1
                okc, _ = verify(cand, clauses)
                if okc:
                    break
            factor["minus_inclination_checks"].append(tries)
            # minus confirmation: accept first completion without V
            cand = list(planted); cand[0] = order[0]
            factor["minus_confirmation_reported"] += 1
            okc, _ = verify(cand, clauses)  # external judgement only
            factor["minus_confirmation_verified"] += int(okc)
            # controls
            controls["archive_seen"] += int(verify(certs[i], clauses)[0])
            for v in range(n):
                wrong = list(planted); wrong[v] = not wrong[v]
                okw2, _ = verify(wrong, clauses)
                if not okw2:
                    controls["wrong_total"] += 1
                    controls["wrong_rejected"] += 1
            other = certs[(i + 1) % CASES]
            if verify(other, clauses)[0]:
                controls["shuffled_accepted"] += 1
        s = {
            "n": n, "cases": CASES, "budget_checks": budget,
            "verify_cost_median": statistics.median(verify_costs),
            "one_op_ratio_median": statistics.median(one_op_ratios),
            "missing_bits": {str(k): {"success": v["success"],
                                      "median_candidate_checks": statistics.median(v["checks"])}
                             for k, v in missing.items()},
            "blind_median_position": statistics.median(blind_positions),
            "blind_space": 1 << n,
            "factor": {"full_success": factor["full"],
                       "minus_archive_success": factor["minus_archive"],
                       "minus_inclination_median_checks": statistics.median(factor["minus_inclination_checks"]),
                       "minus_confirmation_reported": factor["minus_confirmation_reported"],
                       "minus_confirmation_verified": factor["minus_confirmation_verified"]},
            "controls": controls,
        }
        summary[str(n)] = s
        rows.append({"n": n, "verify_cost_median": s["verify_cost_median"],
                     "one_op_ratio_median": round(s["one_op_ratio_median"], 6),
                     "missing1_success": missing[1]["success"],
                     "missing1_median_checks": statistics.median(missing[1]["checks"]),
                     "missing8_median_checks": statistics.median(missing[8]["checks"]),
                     "blind_median_position": s["blind_median_position"],
                     "minus_archive_success": factor["minus_archive"],
                     "minus_confirmation_verified": factor["minus_confirmation_verified"],
                     "shuffled_accepted": controls["shuffled_accepted"]})
    pred = {
        "one_op_ratio_n24_below_0.01": summary["24"]["one_op_ratio_median"] < 0.01,
        "missing1_100_of_100_all_n": all(summary[str(n)]["missing_bits"]["1"]["success"] == 100 for n in SIZES),
        "archive_hurts_most": all(
            (100 - summary[str(n)]["factor"]["minus_archive_success"]) >=
            (100 - summary[str(n)]["factor"]["minus_confirmation_verified"]) for n in SIZES),
    }
    out = {"session": "p-eq-np-minus-one-20261223", "sizes": summary, "predictions": pred}
    (HERE / "results.json").write_text(json.dumps(out, indent=2, sort_keys=True) + "\n")
    with open(HERE / "cells.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader(); w.writerows(rows)
    print(json.dumps(pred, indent=2))
    for r in rows:
        print(r)

if __name__ == "__main__":
    main()
