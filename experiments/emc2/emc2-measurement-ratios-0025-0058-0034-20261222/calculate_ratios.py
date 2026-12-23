#!/usr/bin/env python3
"""Measurement issue at delta_max = 0.025, 0.058, 0.034 separately. delta=|s|."""
import csv, json, pathlib
HERE=pathlib.Path(__file__).parent
SRC=HERE.parent/"emc2-measurement-deficiency-20261222"/"results.csv"
RATIOS=[0.025,0.058,0.034]
cases=[]
for r in csv.DictReader(open(SRC)):
    s=float(r["signed_residual_pct"])/100
    cases.append(dict(case=r["case"],s=s,d_signed=-s,delta=abs(s),kappa=float(r["kappa_implied"])))
primary=[c for c in cases if not c["case"].startswith("B3")]
out={}
for g in RATIOS:
    rows=[dict(**c,verdict="PASS" if c["delta"]<=g else "FAIL",margin=g-c["delta"]) for c in cases]
    out[str(g)]=dict(delta_max=g,
        passes_primary=sum(c["delta"]<=g for c in primary),n_primary=len(primary),
        passes_all_rows=sum(c["delta"]<=g for c in cases),n_rows=len(cases),
        kappa_band=[1/(1+g),1/(1-g)],rows=rows)
(HERE/"ratios_results.json").write_text(json.dumps(out,indent=2))
with open(HERE/"ratios_results.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["delta_max","case","s_pct","d_signed_pct","delta_pct","verdict","margin_pct","kappa"])
    for g in RATIOS:
        for r in out[str(g)]["rows"]:
            w.writerow([g,r["case"],r["s"]*100,r["d_signed"]*100,r["delta"]*100,r["verdict"],r["margin"]*100,r["kappa"]])
for g in RATIOS:
    o=out[str(g)]
    print(f"\ndelta_max={g} ({g*100}%): primary {o['passes_primary']}/{o['n_primary']}  all rows {o['passes_all_rows']}/{o['n_rows']}  kappa band [{o['kappa_band'][0]:.6f},{o['kappa_band'][1]:.6f}]")
    for r in o["rows"]:
        print(f"  {r['case']:26s} delta={r['delta']*100:12.6f}% {r['verdict']} margin={r['margin']*100:+.6f}pp")
