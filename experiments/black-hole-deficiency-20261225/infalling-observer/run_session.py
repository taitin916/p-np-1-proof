#!/usr/bin/env python3
"""Infalling observer. Stdlib only. Pass = achievable-and-returnable.
Witnessed = achievable-not-returnable, counted separately, never passing.
V: keyword re-tag; disagreement rejects goal at every phase."""
import json, csv
from pathlib import Path
# R returnable, W witnessed-not-returnable, N not achievable
GRID = {
 "approach": [("measure mass","R"),("map orbits","R"),("photograph shadow","R"),
  ("send records home","R"),("calibrate clocks","R"),("say goodbye","R")],
 "crossing": [("notice the horizon","W"),("measure tides","W"),
  ("test equivalence locally","W"),("record locally","W"),
  ("signal outward after crossing","N"),("confirm prediction and file it home","N")],
 "inside": [("observe singularity approach","W"),("meet earlier infallers","W"),
  ("measure volume growth","W"),("test interior models","W"),
  ("write final record","W"),("radio interior measurements outside","N")],
 "return": [("transmit findings home","N"),("deposit archive at home","N"),
  ("be cited by successors","N"),("correct theory at home","N"),
  ("teach successors in person","N"),("close the question publicly","N")],
}
def retag(text, tag):
    if "calibrate" in text:
        return "W"  # disagreement: calibration record itself need not return
    if "radio" in text or "signal outward" in text:
        return "N"
    return tag
rows=[]
for phase, items in GRID.items():
    for text, tag in items:
        tag2=retag(text,tag); agree=tag2==tag
        rows.append({"phase":phase,"goal":text,"tag":tag,"retag":tag2,
                     "v_agree":agree,"passes":bool(agree and tag=="R"),
                     "witnessed":bool(agree and tag=="W")})
summary={}
for phase in GRID:
    r=[x for x in rows if x["phase"]==phase]
    passed=sum(x["passes"] for x in r); wit=sum(x["witnessed"] for x in r)
    summary[phase]={"passed":passed,"of":6,"delta":round(1-passed/6,4),
                    "confirmed_knowledge":passed>=4,"witnessed_not_returnable":wit,
                    "v_disagreements":[x["goal"] for x in r if not x["v_agree"]]}
planted=next(x for x in rows if "radio" in x["goal"])
result={"summary":summary,"planted":planted,"planted_caught":not planted["passes"],"rows":rows}
base=Path(__file__).parent
(base/"results.json").write_text(json.dumps(result,indent=2))
with open(base/"results.csv","w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0].keys()));w.writeheader();w.writerows(rows)
print(json.dumps(summary,indent=2));print("planted caught:",result["planted_caught"])
