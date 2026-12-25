#!/usr/bin/env python3
"""Black hole as archive. Python 3 stdlib only.
Pass = function performed in full AND the door admits a reader who could
confirm it. Partial performance does not pass (declaration named no group
where partial passes). Confirmability by door, declared in code before scoring:
kappa1 enter-test-return: library yes all groups, black hole no group
  (a reader who enters cannot return with a record).
kappa2 observe emissions: library yes all; black hole yes receiving/keeping/
  returning (inferred from what it emits), no admitting.
kappa3 theory only: both yes all groups.
V: keyword re-tag from wording; disagreement rejects at every door.
"""
import json, csv
from pathlib import Path

# (function, H tag, L tag)  full / partial / not
GRID = {
 "receiving": [
  ("receives matter", "full", "full"), ("receives light", "full", "full"),
  ("receives information", "full", "full"), ("receives records", "full", "full"),
  ("receives observers", "full", "full"), ("receives questions", "partial", "full")],
 "keeping": [
  ("keeps mass-energy", "full", "full"), ("keeps angular momentum", "full", "full"),
  ("keeps charge", "full", "partial"), ("keeps entropy account", "full", "full"),
  ("keeps correlations", "partial", "full"), ("keeps history", "partial", "full")],
 "returning": [
  ("returns radiation", "partial", "full"), ("returns jets or outflows", "partial", "full"),
  ("returns gravitational signals", "partial", "full"), ("returns an image or shadow", "partial", "full"),
  ("returns lensing evidence", "partial", "full"),
  ("catalogues infalling records by author and returns them on request", "not", "full")],
 "admitting": [
  ("admits outside readers", "not", "full"), ("admits infalling readers who return", "not", "full"),
  ("admits future readers", "not", "full"), ("admits machines as readers", "not", "full"),
  ("admits theory as reader", "partial", "full"), ("admits no one by design", "full", "not")],
}
CONFIRM = {
 ("L", 1): {"receiving", "keeping", "returning", "admitting"},
 ("L", 2): {"receiving", "keeping", "returning", "admitting"},
 ("L", 3): {"receiving", "keeping", "returning", "admitting"},
 ("H", 1): set(),
 ("H", 2): {"receiving", "keeping", "returning"},
 ("H", 3): {"receiving", "keeping", "returning", "admitting"},
}
def retag(archive, group, text, tag):
    # independent crude pass: catalogue-on-request is not performed by H;
    # 'admits no one' is not a library function; questions are not received by H
    if archive == "H" and "catalogues" in text:
        return "not"
    if archive == "L" and "admits no one" in text:
        return "not"
    if archive == "H" and "questions" in text:
        return "not"  # disagrees with declared partial -> V rejects
    return tag

rows = []
for group, items in GRID.items():
    for text, h, l in items:
        for archive, tag in (("H", h), ("L", l)):
            tag2 = retag(archive, group, text, tag)
            agree = tag2 == tag
            row = {"archive": archive, "group": group, "function": text,
                   "tag": tag, "retag": tag2, "v_agree": agree}
            for k in (1, 2, 3):
                row[f"kappa{k}"] = bool(agree and tag == "full"
                                        and group in CONFIRM[(archive, k)])
            rows.append(row)

summary = {}
for archive in ("H", "L"):
    summary[archive] = {}
    for k in (1, 2, 3):
        groups = {}
        for group in GRID:
            r = [x for x in rows if x["archive"] == archive and x["group"] == group]
            passed = sum(x[f"kappa{k}"] for x in r)
            groups[group] = {"passed": passed, "of": 6,
                             "delta": round(1 - passed / 6, 4),
                             "functioning": passed >= 4}
        summary[archive][f"kappa{k}"] = {
            "groups": groups,
            "knowledge": all(g["functioning"] for g in groups.values())}
planted = next(r for r in rows if r["archive"] == "H" and "catalogues" in r["function"])
result = {"summary": summary, "planted": planted,
          "planted_caught": not any(planted[f"kappa{k}"] for k in (1, 2, 3)),
          "rows": rows}
base = Path(__file__).parent
(base / "results.json").write_text(json.dumps(result, indent=2))
with open(base / "results.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
print(json.dumps(summary, indent=2))
print("planted caught:", result["planted_caught"])
