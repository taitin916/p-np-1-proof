#!/usr/bin/env python3
"""Extraction issue, denominator (pi) experiment.

Same sweep as the 0.01-99.99% run, same ten canonical methods, same usable
energies. Only the denominator changes:
  A: total reactant rest energy (prior sessions)
  B: total released energy Q = dm c^2, neutrinos included
  C: fuel mass only (no oxygen, no antimatter, no incident neutron)
delta = 1 - eta; negative delta = surplus over the denominator.
Predeclaration: PREDECLARATION.md, written and hashed before this run.
"""
import csv, math
from pathlib import Path

here = Path(__file__).parent
U = 931.49410242  # MeV per u
C_LIGHT = 299_792_458

# method, usable (MeV unless noted), denom A, denom B (Q), denom C (fuel)
M = [
    ("Electron-positron annihilation", 2*0.51099895, 2*0.51099895, 2*0.51099895, 0.51099895),
    ("Proton-antiproton annihilation (usable share)",
     2*938.27208816*1010/1880, 2*938.27208816, 2*938.27208816, 938.27208816),
    ("Extremal Kerr accretion (theoretical)",
     100*(1-1/math.sqrt(3)), 100.0, 100*(1-1/math.sqrt(3)), 100.0),
    ("Schwarzschild accretion (theoretical)",
     100*(1-math.sqrt(8/9)), 100.0, 100*(1-math.sqrt(8/9)), 100.0),
    ("Iron-peak binding ceiling (bound)", 8.795, 938.9, 8.795, 938.9),
    ("Proton-proton chain", 26.732*0.978, 4*1.007825*U, 26.732, 4*1.007825*U),
    ("Deuterium-tritium fusion", 17.6, (2.014102+3.016049)*U, 17.6, (2.014102+3.016049)*U),
    ("Deuterium-deuterium fusion", 3.65, 2*2.014102*U, 3.65, 2*2.014102*U),
    ("Uranium-235 fission, heat", 202.5, (235.043928+1.008665)*U, 211.3, 235.043928*U),
]
# methane in SI: usable 890.8 kJ/mol; A: 80.043 g/mol, B: Q = 890.8 kJ/mol, C: 16.043 g/mol
methane_eta = {"A": 890_800/(0.080043*C_LIGHT**2), "B": 1.0,
               "C": 890_800/(0.016043*C_LIGHT**2)}

methods = []
for name, usable, dA, dB, dC in M:
    methods.append(dict(method=name, eta={"A": usable/dA, "B": usable/dB, "C": usable/dC}))
methods.append(dict(method="Methane combustion", eta=methane_eta))
for m in methods:
    m["delta"] = {k: 1-v for k, v in m["eta"].items()}

print("Entry points (delta %) per denominator:")
for m in methods:
    print(f"  {m['method']:48s} A={m['delta']['A']*100:12.6f}  "
          f"B={m['delta']['B']*100:12.6f}  C={m['delta']['C']*100:12.6f}")

round_lines = [0.01, 0.05, 0.10, 0.25, 0.50, 0.75, 0.90, 0.99, 0.9999]
entries = {m["delta"][k] for m in methods for k in "ABC" if 0.01 < m["delta"][k] < 0.9999}
thresholds = sorted(set(round_lines) | entries)

summary, verdicts = [], []
for t in thresholds:
    row = dict(delta_max_percent=t*100)
    for k in "ABC":
        row[f"successes_{k}"] = sum(m["delta"][k] <= t for m in methods)
    summary.append(row)
    print(f"delta_max={t*100:9.4f}%  A={row['successes_A']}/10  "
          f"B={row['successes_B']}/10  C={row['successes_C']}/10")
    for m in methods:
        for k in "ABC":
            verdicts.append(dict(delta_max_percent=t*100, denominator=k,
                                 method=m["method"], delta_percent=m["delta"][k]*100,
                                 verdict="SUCCESS" if m["delta"][k] <= t else "FAILURE"))

entry_rows = [dict(method=m["method"],
                   delta_A_percent=m["delta"]["A"]*100,
                   delta_B_percent=m["delta"]["B"]*100,
                   delta_C_percent=m["delta"]["C"]*100) for m in methods]
for name, data in [("summary.csv", summary), ("verdicts.csv", verdicts),
                   ("entry_points.csv", entry_rows)]:
    with open(here/name, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(data[0].keys())); w.writeheader(); w.writerows(data)

neg = [(m["method"], k, m["delta"][k]*100) for m in methods for k in "ABC" if m["delta"][k] < 0]
print("Negative delta rows:", neg)

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
xs = [t*100 for t in thresholds]
fig, ax = plt.subplots(figsize=(9.5, 5))
for k, color, label in [("A", "#2e7d32", "A: total reactant rest energy"),
                        ("B", "#1565c0", "B: released energy Q (neutrinos incl.)"),
                        ("C", "#c62828", "C: fuel mass only")]:
    ys = [s[f"successes_{k}"] for s in summary]
    ax.step(xs, ys, where="post", color=color, linewidth=2, label=label)
    ax.plot(xs, ys, "o", color=color, markersize=3.5)
ax.set_xlabel("permitted deficiency delta_max (%)")
ax.set_ylabel("successful methods (of 10)")
ax.set_title("Extraction ladders under three denominators (pi), delta_max 1% to 99.99%")
ax.set_ylim(0, 10.7); ax.legend(loc="lower right", fontsize=8)
fig.tight_layout(); fig.savefig(here/"graph.png", dpi=160)
print("wrote summary.csv, verdicts.csv, entry_points.csv, graph.png")
