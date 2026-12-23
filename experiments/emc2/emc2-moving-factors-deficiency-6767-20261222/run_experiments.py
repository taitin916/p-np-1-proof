#!/usr/bin/env python3
"""E=mc^2 moving-factor experiments at one predeclared deficiency line.

Fixed before every calculation in this session:
    delta_max = 0.6767  (67.67%)
Success for a case: delta <= delta_max, where for a maximization/output
case delta = max(0, 1 - achieved/reference).  Excess above the reference
is reported separately; it is not hidden inside delta.

No result in this file moves delta_max.
"""
import csv
import json
import math
from pathlib import Path

DELTA_MAX = 0.6767
C = 299_792_458  # m/s, exact SI value
U_MEV = 931.49410242  # MeV/c^2 per atomic mass unit, approx.
ELECTRON_KEV = 510.99895069
OUT = Path(__file__).resolve().parent


def row(experiment, case, reference, achieved_ratio, note):
    delta = max(0.0, 1.0 - achieved_ratio)
    return {
        "experiment": experiment,
        "case": case,
        "reference": reference,
        "achieved_ratio": achieved_ratio,
        "delta": delta,
        "delta_percent": 100 * delta,
        "excess_ratio": max(0.0, achieved_ratio - 1.0),
        "verdict_at_67_67_percent": "SUCCESS" if delta <= DELTA_MAX else "FAILURE",
        "note": note,
    }


def main():
    rows = []

    # A. Hold E (and the 1 kg reference mass) and move c -> alpha*c.
    # Achieved/reference energy for the same mass is alpha^2.
    # Holding E instead, required mass scales as 1/alpha^2.
    for alpha in [0.10, 0.25, 0.50, math.sqrt(1 - DELTA_MAX), 0.75, 0.90, 1.00, 1.10, 1.50, 2.00]:
        rows.append(row(
            "A_hold_E_move_c", f"alpha={alpha:.6f}",
            "E_ref = (1 kg) c^2", alpha * alpha,
            f"mass needed for same E = {1/(alpha*alpha):.6f} kg",
        ))

    # B. Wrong-model discriminator: substitute phase speed c/n for c in
    # rest energy. Ratio = 1/n^2; predicted annihilation photon shown.
    for name, n in [("air", 1.0003), ("water", 1.333), ("crown glass", 1.52), ("diamond", 2.42)]:
        rows.append(row(
            "B_medium_speed_substitution", name,
            "electron rest energy 510.99895069 keV", 1 / (n * n),
            f"n={n}; predicted photon {ELECTRON_KEV/(n*n):.3f} keV; observed line ~511 keV",
        ))

    # C. Hold mass, goal = extract rest energy. Reference = m c^2.
    rows.append(row("C_hold_mass_extract_rest_energy", "TNT chemical energy",
                    "1 kg c^2", 4.184e6 / C**2, "4.184 MJ/kg"))
    rows.append(row("C_hold_mass_extract_rest_energy", "U-235 fission",
                    "235 u c^2", 200 / (235 * U_MEV), "about 200 MeV per fission"))
    rows.append(row("C_hold_mass_extract_rest_energy", "D-T fusion",
                    "5.030151 u c^2", 17.6 / (5.030151 * U_MEV), "17.6 MeV per reaction"))
    rows.append(row("C_hold_mass_extract_rest_energy", "electron-positron annihilation",
                    "pair rest energy", 1.0, "ideal at-rest pair, two 511 keV photons"))

    # D. Hold the energy entering a stage, move the goal:
    # produce / store / transfer. Reference = energy entering that stage.
    goal_cases = [
        ("produce electricity: nuclear heat rate 10443 Btu/kWh", 3412 / 10443,
         "EIA heat-rate example/table value"),
        ("produce electricity: commercial solar panel", 0.20,
         "representative 20% module efficiency"),
        ("produce motion: gasoline vehicle, upper end", 0.30,
         "12-30% fuel-to-wheels range; upper end used"),
        ("store: pumped hydro round trip", 0.80, "reference round-trip value"),
        ("store: lithium-ion round trip", 0.83, "PNNL reference AC-to-AC value"),
        ("store: hydrogen round trip, low power", 0.351, "NREL measured case"),
        ("store: hydrogen round trip, full power", 0.283, "NREL measured case"),
        ("transfer: electricity T&D", 0.95, "about 5% T&D loss"),
    ]
    for case, eta, note in goal_cases:
        rows.append(row("D_move_goal", case, "energy entering stage", eta, note))

    summary = {
        "delta_max": DELTA_MAX,
        "delta_max_percent": 67.67,
        "minimum_achieved_ratio": 1 - DELTA_MAX,
        "alpha_min_for_c_scaling": math.sqrt(1 - DELTA_MAX),
        "max_mass_factor_at_boundary": 1 / (1 - DELTA_MAX),
        "rest_energy_1kg_J": C**2,
        "cases": len(rows),
        "successes": sum(r["verdict_at_67_67_percent"] == "SUCCESS" for r in rows),
        "failures": sum(r["verdict_at_67_67_percent"] == "FAILURE" for r in rows),
        "by_experiment": {},
    }
    for exp in sorted({r["experiment"] for r in rows}):
        subset = [r for r in rows if r["experiment"] == exp]
        summary["by_experiment"][exp] = {
            "cases": len(subset),
            "successes": sum(r["verdict_at_67_67_percent"] == "SUCCESS" for r in subset),
            "failures": sum(r["verdict_at_67_67_percent"] == "FAILURE" for r in subset),
        }

    with (OUT / "results.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    (OUT / "results.json").write_text(
        json.dumps({"summary": summary, "rows": rows}, indent=2), encoding="utf-8")

    print(json.dumps(summary, indent=2))
    for r in rows:
        print(f"{r['experiment']:38s} {r['case']:52s} "
              f"ratio={r['achieved_ratio']:.8g} delta={r['delta_percent']:.6f}% "
              f"{r['verdict_at_67_67_percent']}")


if __name__ == "__main__":
    main()
