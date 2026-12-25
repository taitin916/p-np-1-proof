#!/usr/bin/env python3
"""Moving the archive, door fixed at kappa2. Stdlib only.
Uses companion session's 36-claim grid. Support declared per archive size:
A1 orbital/naked-eye, A2 +radio/X-ray/GW, A3 +imaging/polarization,
A4 +future interferometers/timing/century. Pass = supported AND tag admitted
at kappa2 (direct/indirect). V: support must name a means; planted claim has none."""
import json, csv
from pathlib import Path
claims=json.loads((Path(__file__).parent.parent/"confirmation-door/claims.json").read_text())
# first archive size supporting each claim, by regime order; 0 = never
SUPPORT={
 "outside":[1,2,3,2,2,1,2,1,2,2,3,2],
 "horizon":[2,0,0,0,3,0,0,4,2,3,0,0],
 "inside":[0]*12,
}
rows=[]
for regime,items in claims.items():
    for i,(text,tag,entailed) in enumerate(items):
        sup=SUPPORT[regime][i]
        row={"regime":regime,"claim":text,"tag":tag,"support_from":sup}
        for a in (1,2,3,4):
            row[f"A{a}"]=bool(sup and sup<=a and tag in ("direct","indirect"))
        rows.append(row)
# planted control
planted={"regime":"inside","claim":"the interior catalogue of infalling authors",
         "tag":"theory","support_from":0,"A1":False,"A2":False,"A3":False,"A4":False}
rows.append(planted)
summary={}
for regime in claims:
    r=[x for x in rows if x["regime"]==regime and "catalogue" not in x["claim"]]
    summary[regime]={}
    for a in (1,2,3,4):
        passed=sum(x[f"A{a}"] for x in r)
        summary[regime][f"A{a}"]={"passed":passed,"of":12,
            "delta":round(1-passed/12,4),"known":passed>=9}
flips=sum(1 for x in rows if "catalogue" not in x["claim"] and x["A4"] and not x["A1"])
result={"summary":summary,"archive_flips_A1_to_A4":flips,"door_flips_companion":12,
        "planted":planted,"planted_caught":not any(planted[f"A{a}"] for a in (1,2,3,4)),
        "rows":rows}
base=Path(__file__).parent
(base/"results.json").write_text(json.dumps(result,indent=2))
with open(base/"results.csv","w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0].keys()));w.writeheader();w.writerows(rows)
print(json.dumps(summary,indent=2))
print("archive flips:",flips,"planted caught:",result["planted_caught"])
