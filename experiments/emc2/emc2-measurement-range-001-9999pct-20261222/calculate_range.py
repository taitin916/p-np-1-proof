#!/usr/bin/env python3
"""Measurement sweep delta_max 0.01 (1%) .. 99.99%."""
import csv, json, pathlib
HERE=pathlib.Path(__file__).parent
SRC=HERE.parent/"emc2-measurement-deficiency-20261222"/"results.csv"
cases=[]
for r in csv.DictReader(open(SRC)):
    s=float(r["signed_residual_pct"])/100
    cases.append(dict(case=r["case"],delta=abs(s),delta_pct=abs(s)*100,kappa=float(r["kappa_implied"])))
primary=[c for c in cases if not c["case"].startswith("B3")]
grid_pct=[1.0,2.0,2.5180589130232502,5.0,10.0,12.733048046089534,16.59878373669767,25.0,50.0,90.0,99.0,99.99]
sweep=[]
for gp in grid_pct:
    g=gp/100
    sweep.append(dict(delta_max_pct=gp,passes_primary=sum(c["delta"]<=g for c in primary),
        n_primary=len(primary),passing=[c["case"] for c in primary if c["delta"]<=g],
        kappa_band=[1/(1+g),1/(1-g)]))
out=dict(range_pct=[1.0,99.99],cases=cases,sweep=sweep,
  entry_thresholds=sorted([dict(case=c["case"],enters_at_pct=c["delta_pct"]) for c in primary],
                           key=lambda x:x["enters_at_pct"]))
(HERE/"range_results.json").write_text(json.dumps(out,indent=2))
with open(HERE/"range_sweep.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["delta_max_pct","passes_primary","n_primary","passing","kappa_lo","kappa_hi"])
    for x in sweep: w.writerow([x["delta_max_pct"],x["passes_primary"],x["n_primary"],";".join(x["passing"]),*x["kappa_band"]])
for x in sweep: print(f"delta_max={x['delta_max_pct']:.6f}%  {x['passes_primary']}/{x['n_primary']}  kappa=[{x['kappa_band'][0]:.6g},{x['kappa_band'][1]:.6g}]")
print("entry order:",[(e["case"],round(e["enters_at_pct"],6)) for e in out["entry_thresholds"]])
