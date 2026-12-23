#!/usr/bin/env python3
"""Extraction issue across delta_max = 0.01 (1%) to 99.99%.
Success iff delta <= delta_max. Thresholds: round lines plus every method's
entry point (its own delta) inside the range, so each verdict change is shown.
Method deltas inherited from prior extraction sessions.
"""
import csv
from pathlib import Path

here = Path(__file__).parent
rows = list(csv.DictReader(open(here / "input-prior-data.csv")))
for r in rows:
    r["delta"] = float(r["delta_percent"]) / 100
    r["canonical"] = not ("lower estimate" in r["method"] or "electricity" in r["method"])

round_lines = [0.01, 0.05, 0.10, 0.25, 0.50, 0.75, 0.90, 0.99, 0.9999]
entries = sorted({r["delta"] for r in rows if 0.01 < r["delta"] < 0.9999})
thresholds = sorted(set(round_lines) | set(entries))

summary, verdicts = [], []
prev = None
for t in thresholds:
    succ = [r for r in rows if r["delta"] <= t]
    succ_c = [r for r in succ if r["canonical"]]
    entered = [r["method"] for r in succ if prev is not None and r["delta"] > prev]
    summary.append(dict(delta_max_percent=t*100, required_eta_percent=(1-t)*100,
                        successes_canonical=len(succ_c), total_canonical=10,
                        successes_all_rows=len(succ), total_rows=len(rows),
                        entered_at_this_line="; ".join(entered) or "-"))
    print(f"delta_max={t*100:9.4f}%  success {len(succ_c)}/10 canonical "
          f"({len(succ)}/12 rows)  entered: {entered or '-'}")
    for r in rows:
        verdicts.append(dict(delta_max_percent=t*100, method=r["method"],
                             canonical=r["canonical"], delta_percent=r["delta"]*100,
                             verdict="SUCCESS" if r["delta"] <= t else "FAILURE"))
    prev = t

for name, data in [("summary.csv", summary), ("verdicts.csv", verdicts)]:
    with open(here / name, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(data[0].keys())); w.writeheader(); w.writerows(data)

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
xs = [s["delta_max_percent"] for s in summary]
ys = [s["successes_canonical"] for s in summary]
fig, ax = plt.subplots(figsize=(9, 4.8))
ax.step(xs, ys, where="post", color="#2e7d32", linewidth=2)
ax.plot(xs, ys, "o", color="#2e7d32", markersize=4)
ax.set_xlabel("permitted deficiency delta_max (%)")
ax.set_ylabel("successful canonical methods (of 10)")
ax.set_title("Extraction, delta_max 1% to 99.99%: verdict changes at each entry point")
ax.set_ylim(0, 10.6)
for x, y, s in zip(xs, ys, summary):
    entered = s["entered_at_this_line"]
    if entered != "-" and "lower estimate" not in entered and "electricity" not in entered:
        ha = "right" if x > 90 else "left"
        dx = -4 if x > 90 else 4
        ax.annotate(entered.split(",")[0], xy=(x, y), ha=ha,
                    xytext=(dx, 6), textcoords="offset points", fontsize=7)
fig.tight_layout(); fig.savefig(here / "graph.png", dpi=160)
print("wrote summary.csv, verdicts.csv, graph.png")
