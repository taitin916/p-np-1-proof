#!/usr/bin/env python3
"""Extraction issue at delta_max = 0.01 exactly (fraction, = 1%).
Success iff delta <= 0.01 iff eta >= 99%. Method deltas inherited from
prior extraction sessions (input-prior-data.csv); only the line is set here.
"""
import csv
from pathlib import Path

here = Path(__file__).parent
T = 0.01
rows = list(csv.DictReader(open(here / "input-prior-data.csv")))
out = []
for r in rows:
    d = float(r["delta_percent"]) / 100
    canon = not ("lower estimate" in r["method"] or "electricity" in r["method"])
    out.append(dict(method=r["method"], canonical=canon,
                    eta_percent=float(r["eta_percent"]),
                    delta_percent=float(r["delta_percent"]),
                    verdict="SUCCESS" if d <= T else "FAILURE",
                    margin_percentage_points=(d - T) * 100))
    print(f"{out[-1]['verdict']:7s} delta={float(r['delta_percent']):9.4f}%  {r['method']}")
print(f"canonical successes: {sum(o['canonical'] and o['verdict']=='SUCCESS' for o in out)}/10; "
      f"all rows: {sum(o['verdict']=='SUCCESS' for o in out)}/12")
print(f"capture-loss allowance per e+e- pair: {T*1.0219979*1000:.2f} keV")
with open(here / "verdicts.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0].keys())); w.writeheader(); w.writerows(out)
