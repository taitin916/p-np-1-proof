#!/usr/bin/env python3
"""Extraction issue re-judged at delta_max = 0.025, 0.058, 0.034 separately.
delta = 1 - eta; success iff delta <= delta_max iff eta >= 1 - delta_max.
Method deltas are the prior session's measured values (input-prior-data.csv).
"""
import csv
from pathlib import Path

here = Path(__file__).parent
rows = list(csv.DictReader(open(here / "input-prior-data.csv")))
for r in rows:
    r["delta"] = float(r["delta_percent"]) / 100
    r["eta"] = float(r["eta_percent"]) / 100
    r["canonical"] = not ("lower estimate" in r["method"] or "electricity" in r["method"])

ratios = [0.025, 0.058, 0.034]  # in the order given
summary, verdicts = [], []
for t in ratios:
    succ = [r for r in rows if r["delta"] <= t]
    succ_c = [r for r in succ if r["canonical"]]
    nearest_fail = min((r for r in rows if r["canonical"] and r["delta"] > t),
                       key=lambda r: r["delta"])
    summary.append(dict(
        delta_max=t, delta_max_percent=t*100, required_eta_percent=(1-t)*100,
        successes_canonical=len(succ_c), total_canonical=sum(r["canonical"] for r in rows),
        successes_all_rows=len(succ), total_rows=len(rows),
        successful_methods="; ".join(r["method"] for r in succ) or "none",
        nearest_failure=nearest_fail["method"],
        nearest_failure_delta_percent=nearest_fail["delta"]*100,
        margin_percentage_points=(nearest_fail["delta"]-t)*100,
        allowed_loss_per_ee_pair_keV=t*1.0219979*1000))
    print(f"delta_max={t:.3f} ({t*100:.1f}%) required eta>={(1-t)*100:.1f}%  "
          f"success {len(succ_c)}/10 canonical ({len(succ)}/12 rows): "
          f"{[r['method'] for r in succ]}  nearest failure "
          f"delta={nearest_fail['delta']*100:.2f}% margin={(nearest_fail['delta']-t)*100:.2f} pp  "
          f"allowed loss per e+e- pair={t*1.0219979*1000:.2f} keV")
    for r in rows:
        verdicts.append(dict(delta_max=t, method=r["method"], canonical=r["canonical"],
                             eta_percent=r["eta"]*100, delta_percent=r["delta"]*100,
                             verdict="SUCCESS" if r["delta"] <= t else "FAILURE"))

for name, data in [("summary.csv", summary), ("verdicts.csv", verdicts)]:
    with open(here / name, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(data[0].keys())); w.writeheader(); w.writerows(data)

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
labels = [f"{t:.3f}\n({t*100:.1f}%)" for t in ratios]
req = [(1-t)*100 for t in ratios]
fig, ax = plt.subplots(figsize=(8, 4.6))
ax.bar(labels, req, color="#b0bec5", label="required eta = 1 - delta_max")
ax.axhline(100, color="#2e7d32", linestyle="--", label="e+e- annihilation eta = 100% (only success)")
ax.axhline(53.72, color="#c62828", linestyle=":", label="nearest other method eta = 53.72% (p-antiproton usable)")
ax.set_ylabel("eta (%)"); ax.set_xlabel("permitted deficiency delta_max")
ax.set_title("Extraction at delta_max = 0.025, 0.058, 0.034: 1 of 10 succeeds at each")
ax.set_ylim(0, 112); ax.legend(loc="lower left", fontsize=8)
fig.tight_layout(); fig.savefig(here / "graph.png", dpi=160)
print("wrote summary.csv, verdicts.csv, graph.png")
