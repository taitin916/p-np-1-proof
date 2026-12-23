#!/usr/bin/env python3
"""Measurement issue at delta_max = 0.01 exactly (1%)."""
import csv, json, pathlib
HERE=pathlib.Path(__file__).parent
SRC=HERE.parent/"emc2-measurement-deficiency-20261222"/"results.csv"
G=0.01
rows=[]
for r in csv.DictReader(open(SRC)):
    s=float(r["signed_residual_pct"])/100; delta=abs(s)
    rows.append(dict(case=r["case"],s_pct=s*100,delta_pct=delta*100,
        verdict="PASS" if delta<=G else "FAIL",margin_pp=(G-delta)*100,
        kappa=float(r["kappa_implied"])))
primary=[r for r in rows if not r["case"].startswith("B3")]
out=dict(delta_max=G,delta_max_pct=1.0,passes_primary=sum(r["verdict"]=="PASS" for r in primary),
         n_primary=len(primary),passes_all=sum(r["verdict"]=="PASS" for r in rows),n_rows=len(rows),
         kappa_band=[1/(1+G),1/(1-G)],rows=rows)
(HERE/"ratio_001_results.json").write_text(json.dumps(out,indent=2))
with open(HERE/"ratio_001_results.csv","w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
print(f"delta_max=0.01 (1%): primary {out['passes_primary']}/{out['n_primary']}, all rows {out['passes_all']}/{out['n_rows']}, kappa band {out['kappa_band']}")
for r in rows: print(f"{r['case']:26s} delta={r['delta_pct']:12.6f}% {r['verdict']} margin={r['margin_pp']:+.6f}pp")
