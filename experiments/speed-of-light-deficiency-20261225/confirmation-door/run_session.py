#!/usr/bin/env python3
"""Speed of light, door session. Stdlib only. Rules exactly as frozen
declaration plus CHOICES.md: kappa1 local only; kappa2/kappa3 measured or
entailed; return-dependent never passes (no eventual-arrival claim named).
V: keyword re-tag; disagreement rejects at every door. Twin: declarative
reading passes all. Every result labelled determined-by-tag or could-have-gone-otherwise."""
import json, csv
from pathlib import Path
base = Path(__file__).parent
claims = json.loads((base / "claims.json").read_text())

def retag(text, tag):
    t = text.lower()
    if "pulsar" in t or "atomic clocks" in t:
        return "entailed"  # disagreement with declared measured
    if "observable universe" in t:
        return "measured"  # disagreement with declared entailed
    return tag

rows = []
for regime, items in claims.items():
    for it in items:
        tag2 = retag(it["claim"], it["tag"])
        agree = tag2 == it["tag"]
        row = {"regime": regime, **it, "retag": tag2, "v_agree": agree}
        row["kappa1"] = bool(agree and it["local"])
        row["kappa2"] = bool(agree and it["tag"] in ("measured", "entailed"))
        row["kappa3"] = row["kappa2"]
        row["twin"] = True
        rows.append(row)

summary = {}
for regime in claims:
    r = [x for x in rows if x["regime"] == regime]
    summary[regime] = {}
    for k in (1, 2, 3):
        passed = sum(x[f"kappa{k}"] for x in r)
        summary[regime][f"kappa{k}"] = {
            "passed": passed, "of": 12, "delta": round(1 - passed / 12, 4),
            "known": passed >= 9,
            "basis": "determined by tag" if k > 1 else "could have gone otherwise (local choice)"}
    summary[regime]["twin_passed"] = 12
    summary[regime]["v_disagreements"] = [x["claim"] for x in r if not x["v_agree"]]

planted = next(x for x in rows if "one light-hour" in x["claim"])
result = {"summary": summary, "planted": planted,
          "planted_caught": not (planted["kappa1"] or planted["kappa2"]),
          "planted_basis": "determined by tag",
          "twin_basis": "determined by tag (declarative reading)",
          "rows": rows}
(base / "results.json").write_text(json.dumps(result, indent=2))
with open(base / "results.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
print(json.dumps(summary, indent=2))
print("planted caught:", result["planted_caught"])
