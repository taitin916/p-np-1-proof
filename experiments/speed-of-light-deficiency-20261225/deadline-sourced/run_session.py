#!/usr/bin/env python3
"""Deadline rule session. Stdlib only. Predict live iff n*d/v <= T.
Rivals get best possible cut after seeing answers. Shuffle control 10000,
seed 20261225. Verification: same hand re-derived T to order of magnitude;
no separate session, so not independent (declared in report)."""
import json, csv, random, hashlib
from pathlib import Path
base = Path(__file__).parent
inputs = [i for i in json.loads((base / "inputs.json").read_text()) if i.get("decided", True)]
practice = {p["case"]: p["practice"] for p in json.loads((base / "practice.json").read_text())}
lock = dict(line.split(": ", 1) for line in (base / "INPUTS.lock").read_text().splitlines() if ": " in line)
assert hashlib.sha256((base / "inputs.json").read_bytes()).hexdigest() == lock["sha256"], "inputs changed after lock"

rows = []
for it in inputs:
    row = {**it, "practice": practice[it["case"]]}
    for n in (1, 2, 4):
        row[f"delay_n{n}_s"] = round(n * it["d_km"] / it["v_km_s"], 6)
        row[f"predict_n{n}"] = "live" if n * it["d_km"] / it["v_km_s"] <= it["T_s"] else "local"
        row[f"agree_n{n}"] = row[f"predict_n{n}"] == row["practice"]
    rows.append(row)

summary = {}
for group in ("earth", "moon", "beyond"):
    r = [x for x in rows if x["group"] == group]
    summary[group] = {}
    for n in (1, 2, 4):
        disagree = sum(not x[f"agree_n{n}"] for x in r)
        summary[group][f"n{n}"] = {"disagree": disagree, "of": len(r),
                                   "delta": round(disagree / len(r), 4),
                                   "within_delta_max": disagree / len(r) <= 0.25}
total = {f"n{n}": sum(x[f"agree_n{n}"] for x in rows) for n in (1, 2, 4)}

def best_rival(key, live_below):
    vals = sorted(set(x[key] for x in rows))
    cuts = [vals[0] - 1] + [(a + b) / 2 for a, b in zip(vals, vals[1:])] + [vals[-1] + 1]
    best = max(sum((("live" if (x[key] < cut) == live_below else "local") == x["practice"])
                   for x in rows) for cut in cuts)
    return best

rivals = {"distance_alone_best_agree": best_rival("d_km", True),
          "deadline_alone_best_agree": best_rival("T_s", False),
          "of": len(rows)}
rng = random.Random(20261225)
deadlines = [x["T_s"] for x in rows]
shuffled_agree = []
for _ in range(10000):
    perm = deadlines[:]; rng.shuffle(perm)
    shuffled_agree.append(sum(
        (("live" if 2 * x["d_km"] / x["v_km_s"] <= t else "local") == x["practice"])
        for x, t in zip(rows, perm)))
shuffled_agree.sort()
p95 = shuffled_agree[int(0.95 * len(shuffled_agree))]
control = {"true_agree_n2": total["n2"], "shuffle_95th_percentile": p95,
           "shuffle_mean": round(sum(shuffled_agree) / len(shuffled_agree), 3),
           "passes": total["n2"] > p95}
disagreements = [x["case"] for x in rows if not x["agree_n2"]]
losing = (any(not summary[g]["n2"]["within_delta_max"] for g in summary)
          or rivals["distance_alone_best_agree"] >= total["n2"]
          or rivals["deadline_alone_best_agree"] >= total["n2"]
          or not control["passes"])
result = {"summary": summary, "total_agree": total, "rivals": rivals,
          "shuffle_control": control, "disagreements_n2": disagreements,
          "undecided": 24 - len(rows), "losing_condition_occurred": losing, "rows": rows}
(base / "results.json").write_text(json.dumps(result, indent=2))
with open(base / "results.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
print(json.dumps({k: result[k] for k in
      ("summary", "total_agree", "rivals", "shuffle_control",
       "disagreements_n2", "losing_condition_occurred")}, indent=2))
