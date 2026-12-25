#!/usr/bin/env python3
"""Black-hole deficiency session. Python 3 stdlib only.
Scoring exactly as frozen declaration: kappa1 direct, kappa2 +indirect,
kappa3 +theory-entailed. V: independent keyword re-tag from claim text alone;
disagreement rejects claim at every door. Twin: unaided reading passes every
claim stated declaratively (no hedge words) -- a deliberately naive baseline.
"""
import json, csv
from pathlib import Path

base = Path(__file__).parent
claims = json.loads((base / "claims.json").read_text())
DIRECT_WORDS = ["orbit", "chirp", "ring surrounds", "jets", "emit", "lensed",
                "redshifted", "flares", "polarized"]
INDIRECT_WORDS = ["inferred", "follows from", "track", "echoes", "sets the",
                  "traps light", "exists as"]

def retag(text):
    t = text.lower()
    if any(w in t for w in DIRECT_WORDS):
        return "direct"
    if any(w in t for w in INDIRECT_WORDS):
        return "indirect"
    return "theory"

def passes(tag, entailed, kappa):
    if kappa == 1:
        return tag == "direct"
    if kappa == 2:
        return tag in ("direct", "indirect")
    return tag in ("direct", "indirect") or (tag == "theory" and entailed)

rows = []
for regime, items in claims.items():
    for text, tag, entailed in items:
        tag2 = retag(text)
        agree = tag2 == tag
        row = {"regime": regime, "claim": text, "tag": tag, "retag": tag2,
               "entailed": entailed, "v_agree": agree}
        for k in (1, 2, 3):
            row[f"kappa{k}"] = bool(agree and passes(tag, entailed, k))
        row["twin"] = not any(h in text.lower() for h in
                              ["maybe", "perhaps", "might", "possibly"])
        rows.append(row)

summary = {}
for regime in claims:
    r = [x for x in rows if x["regime"] == regime]
    summary[regime] = {}
    for k in (1, 2, 3):
        passed = sum(x[f"kappa{k}"] for x in r)
        summary[regime][f"kappa{k}"] = {
            "passed": passed, "of": 12,
            "delta": round(1 - passed / 12, 4),
            "known": (1 - passed / 12) <= 0.25}
    summary[regime]["twin_passed"] = sum(x["twin"] for x in r)
    summary[regime]["v_disagreements"] = [x["claim"] for x in r if not x["v_agree"]]

planted = next(r for r in rows if "solid crust" in r["claim"])
result = {"summary": summary, "planted_claim": planted,
          "planted_caught": not planted["kappa3"],
          "rows": rows}
(base / "results.json").write_text(json.dumps(result, indent=2))
with open(base / "results.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader(); w.writerows(rows)
print(json.dumps(summary, indent=2))
print("planted caught:", result["planted_caught"], planted)
