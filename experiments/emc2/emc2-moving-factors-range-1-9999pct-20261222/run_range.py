#!/usr/bin/env python3
"""Sweep delta_max from -0.025 to 0.058 over the moving-factors cases.

Signed deficiency is required once delta_max can be negative:

    delta_signed = 1 - achieved/reference

delta_signed > 0: shortfall below the reference.
delta_signed = 0: exactly the reference.
delta_signed < 0: excess above the reference (surplus), by |delta_signed|.

A case passes the line when delta_signed <= delta_max.  Hence
delta_max = -0.025 demands achieved/reference >= 1.025: not a permitted
shortfall but a required surplus of at least 2.5%.

The earlier session used delta = max(0, 1 - ratio), which clips every
excess to 0 and therefore cannot express a negative line.  Input cases are
the 26 cases of that session (input-cases.json, copied unchanged).
"""
import csv
import json
import math
from pathlib import Path

OUT = Path(__file__).resolve().parent
THRESHOLDS = [0.01, 0.050000000000000044, 0.17000000000000004, 0.18999999999999995, 0.19999999999999996, 0.4372186444960827, 0.4375, 0.567174515235457, 0.649, 0.673273963420473, 0.6767, 0.7, 0.7170000000000001, 0.75, 0.8, 0.8292466361587323, 0.9375, 0.99, 0.9962437755445406, 0.999086345444833, 0.9999]


def main():
    cases = json.loads((OUT / "input-cases.json").read_text(encoding="utf-8"))["rows"]
    for c in cases:
        c["delta_signed"] = 1.0 - c["achieved_ratio"]

    sweep_rows = []
    summary = {"ratios": THRESHOLDS, "thresholds": []}
    for t in THRESHOLDS:
        passed = [c for c in cases if c["delta_signed"] <= t + 1e-15]
        entry = {
            "delta_max": t,
            "delta_max_percent": 100 * t,
            "minimum_achieved_ratio": 1 - t,
            "alpha_min_hold_E_move_c": math.sqrt(1 - t),
            "mass_factor_at_boundary": 1 / (1 - t),
            "passed": len(passed),
            "failed": len(cases) - len(passed),
            "by_experiment": {},
            "passed_cases": [f"{c['experiment']}: {c['case']}" for c in passed],
        }
        for exp in sorted({c["experiment"] for c in cases}):
            sub = [c for c in cases if c["experiment"] == exp]
            entry["by_experiment"][exp] = {
                "passed": sum(c["delta_signed"] <= t + 1e-15 for c in sub),
                "cases": len(sub),
            }
        summary["thresholds"].append(entry)
        for c in cases:
            sweep_rows.append({
                "delta_max": t,
                "experiment": c["experiment"],
                "case": c["case"],
                "achieved_ratio": c["achieved_ratio"],
                "delta_signed": c["delta_signed"],
                "verdict": "PASS" if c["delta_signed"] <= t + 1e-15 else "FAIL",
            })

    # Every verdict change inside the range happens at a case's own
    # delta_signed; list those flip points.
    flips = sorted({c["delta_signed"] for c in cases if min(THRESHOLDS) <= c["delta_signed"] <= max(THRESHOLDS)})
    summary["flip_points_in_range"] = flips

    with (OUT / "sweep.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(sweep_rows[0]))
        w.writeheader()
        w.writerows(sweep_rows)
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")

    for e in summary["thresholds"]:
        print(f"delta_max={e['delta_max']:+.6f} ({e['delta_max_percent']:+.4f}%) "
              f"min_ratio={e['minimum_achieved_ratio']:.6f} "
              f"alpha_min={e['alpha_min_hold_E_move_c']:.6f} "
              f"pass={e['passed']}/26 fail={e['failed']}/26")
    print("flip points in range:", flips)


if __name__ == "__main__":
    main()
