#!/usr/bin/env python3
"""Measurement issue across delta_max 0.01% .. 1% (fractions 0.0001 .. 0.01)."""
import csv, json, pathlib
HERE=pathlib.Path(__file__).parent
SRC=HERE.parent/"emc2-measurement-deficiency-20261222"/"results.csv"
cases=[]
for r in csv.DictReader(open(SRC)):
    s=float(r["signed_residual_pct"])/100
    cases.append(dict(case=r["case"],s=s,delta=abs(s),kappa=float(r["kappa_implied"])))
primary=[c for c in cases if not c["case"].startswith("B3")]
# grid in percent: endpoints, decades, and the one in-range flip threshold (A3 delta)
grid_pct=[0.01,0.05,0.1,0.25,0.5,0.8502701782634743,0.9,1.0]
sweep=[]
for gp in grid_pct:
    g=gp/100
    sweep.append(dict(delta_max_pct=gp,delta_max=g,
        passes_primary=sum(c["delta"]<=g for c in primary),n_primary=len(primary),
        passing=[c["case"] for c in primary if c["delta"]<=g],
        kappa_band=[1/(1+g),1/(1-g)]))
out=dict(range_pct=[0.01,1.0],cases=cases,sweep=sweep,
  flip_thresholds_in_range=[dict(case=c["case"],delta_pct=c["delta"]*100)
                            for c in primary if 0.0001<=c["delta"]<=0.01],
  margin_factors_at_001pct={c["case"]:(0.0001/c["delta"] if c["delta"] else None) for c in cases})
(HERE/"range_results.json").write_text(json.dumps(out,indent=2))
with open(HERE/"range_sweep.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["delta_max_pct","passes_primary","n_primary","passing","kappa_lo","kappa_hi"])
    for x in sweep: w.writerow([x["delta_max_pct"],x["passes_primary"],x["n_primary"],";".join(x["passing"]),*x["kappa_band"]])
for c in cases: print(f"{c['case']:26s} delta={c['delta']*100:.6f}%  0.01%line/delta={0.0001/c['delta']:.1f}x")
print()
for x in sweep: print(f"delta_max={x['delta_max_pct']:.6f}%  {x['passes_primary']}/{x['n_primary']}  {x['passing']}")
