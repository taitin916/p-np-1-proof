#!/usr/bin/env python3
"""Sweep permitted deficiency delta_max from -0.025 to 0.058 (fractions)
over the extraction methods measured in the prior session.

delta = 1 - eta, eta = E_usable/(m_reactants c^2). Success iff delta <= delta_max.
A negative delta_max demands eta > 1: more usable energy out than the total
rest energy counted in the denominator.
"""
import csv
from pathlib import Path

here = Path(__file__).parent
rows = list(csv.DictReader(open(here / "input-prior-data.csv")))
for r in rows:
    r["delta"] = float(r["delta_percent"]) / 100
    r["eta"] = float(r["eta_percent"]) / 100
    # canonical = one row per method; the p-antiproton lower estimate and the
    # fission-electricity layer are variants of rows already counted
    r["canonical"] = not ("lower estimate" in r["method"] or "electricity" in r["method"])

thresholds = [-0.025, -0.01, -0.001, 0.0, 0.00065, 0.01, 0.025, 0.058]
out = []
for t in thresholds:
    succ = [r["method"] for r in rows if r["delta"] <= t]
    succ_c = [r["method"] for r in rows if r["canonical"] and r["delta"] <= t]
    out.append(dict(delta_max=t, delta_max_percent=t*100,
                    required_eta_percent=(1-t)*100,
                    successes_all_rows=len(succ), total_rows=len(rows),
                    successes_canonical=len(succ_c),
                    total_canonical=sum(r["canonical"] for r in rows),
                    successful_methods="; ".join(succ) or "none"))
    print(f"delta_max={t:+.5f} ({t*100:+.3f}%)  required eta>={(1-t)*100:.3f}%  "
          f"success {len(succ_c)}/{sum(r['canonical'] for r in rows)} canonical "
          f"({len(succ)}/{len(rows)} rows)  {succ or 'none'}")

with open(here / "sweep.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0].keys())); w.writeheader(); w.writerows(out)

# Per-method verdict across the whole range: a method enters only when
# delta_max reaches its own delta. None except e+e- has delta <= 0.058.
print("\nEntry point of each method (delta_max at which it would first succeed):")
for r in sorted(rows, key=lambda r: r["delta"]):
    inside = -0.025 <= r["delta"] <= 0.058
    print(f"  delta={r['delta']*100:12.6f}%  {'INSIDE range' if inside else 'outside range'}  {r['method']}")

# What a negative measured delta would mean, in energy:
# eta = 1 - delta, so delta=-0.025 means usable = 102.5% of counted rest energy.
for d in (-0.025, -0.058):
    extra_keV = -d * 1.0219979 * 1000
    print(f"measured delta={d:+.3f} on an e+e- pair = {extra_keV:.2f} keV beyond the "
          f"1.022 MeV rest energy (e.g. uncounted kinetic energy of the pair)")

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
xs = [t*100 for t in thresholds]
ys = [o["successes_canonical"] for o in out]
fig, ax = plt.subplots(figsize=(9, 4.6))
ax.step(xs, ys, where="post", color="#2e7d32", linewidth=2)
ax.plot(xs, ys, "o", color="#2e7d32")
ax.axvline(0, color="#c62828", linestyle="--", label="delta_max = 0 (eta = 100%)")
ax.set_xlabel("permitted deficiency delta_max (%)")
ax.set_ylabel("successful canonical methods (of 10)")
ax.set_title("Extraction sweep, delta_max from -2.5% to +5.8%")
ax.set_ylim(-0.15, 1.6); ax.set_yticks([0, 1])
ax.annotate("only e+e- annihilation (delta = 0)\nsucceeds, and only at delta_max >= 0",
            xy=(0.4, 1), xytext=(1.2, 1.25),
            arrowprops=dict(arrowstyle="->", color="#555555"))
ax.annotate("nearest other method: delta = 46.28%\n(off this scale)", xy=(5.8, 0.02),
            xytext=(2.6, 0.35), arrowprops=dict(arrowstyle="->", color="#555555"))
ax.legend(loc="center right"); fig.tight_layout()
fig.savefig(here / "graph.png", dpi=160)
print("wrote sweep.csv and graph.png")
