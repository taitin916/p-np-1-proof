#!/usr/bin/env python3
"""Extraction issue across delta_max = 0.01% to 1% (fractions 0.0001..0.01).
delta = 1 - eta; success iff delta <= delta_max. Method deltas inherited
from the prior extraction session (input-prior-data.csv); only the line moves.
"""
import csv
from pathlib import Path

here = Path(__file__).parent
rows = list(csv.DictReader(open(here / "input-prior-data.csv")))
for r in rows:
    r["delta"] = float(r["delta_percent"]) / 100
    r["canonical"] = not ("lower estimate" in r["method"] or "electricity" in r["method"])

thresholds = [0.0001, 0.00065, 0.001, 0.0025, 0.005, 0.01]  # 0.01% .. 1%
summary, verdicts = [], []
for t in thresholds:
    succ = [r for r in rows if r["delta"] <= t]
    succ_c = [r for r in succ if r["canonical"]]
    nearest = min((r for r in rows if r["canonical"] and r["delta"] > t), key=lambda r: r["delta"])
    summary.append(dict(delta_max=t, delta_max_percent=t*100, required_eta_percent=(1-t)*100,
                        successes_canonical=len(succ_c), total_canonical=10,
                        successes_all_rows=len(succ), total_rows=len(rows),
                        successful_methods="; ".join(r["method"] for r in succ) or "none",
                        nearest_failure_delta_percent=nearest["delta"]*100,
                        margin_percentage_points=(nearest["delta"]-t)*100,
                        allowed_loss_per_ee_pair_eV=t*1.0219979*1e6))
    print(f"delta_max={t*100:.3f}% required eta>={(1-t)*100:.3f}% success "
          f"{len(succ_c)}/10 canonical ({len(succ)}/12 rows) "
          f"allowed loss/pair={t*1.0219979*1e6:.1f} eV margin to nearest failure="
          f"{(nearest['delta']-t)*100:.2f} pp")
    for r in rows:
        verdicts.append(dict(delta_max_percent=t*100, method=r["method"], canonical=r["canonical"],
                             delta_percent=r["delta"]*100,
                             verdict="SUCCESS" if r["delta"] <= t else "FAILURE"))

for name, data in [("summary.csv", summary), ("verdicts.csv", verdicts)]:
    with open(here / name, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(data[0].keys())); w.writeheader(); w.writerows(data)

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
xs = [t*100 for t in thresholds]
fig, ax = plt.subplots(figsize=(8.5, 4.6))
ax.step(xs, [s["successes_canonical"] for s in summary], where="post",
        color="#2e7d32", linewidth=2)
ax.plot(xs, [s["successes_canonical"] for s in summary], "o", color="#2e7d32")
ax.set_xscale("log"); ax.set_xlabel("permitted deficiency delta_max (%) — log scale")
ax.set_ylabel("successful canonical methods (of 10)")
ax.set_title("Extraction, delta_max 0.01% to 1%: 1 of 10 at every line")
ax.set_ylim(-0.15, 1.6); ax.set_yticks([0, 1])
ax.annotate("only e+e- annihilation (delta = 0);\nnearest other method delta = 46.28%, far off-scale",
            xy=(0.05, 1), xytext=(0.03, 1.3),
            arrowprops=dict(arrowstyle="->", color="#555555"))
fig.tight_layout(); fig.savefig(here / "graph.png", dpi=160)
print("wrote summary.csv, verdicts.csv, graph.png")
