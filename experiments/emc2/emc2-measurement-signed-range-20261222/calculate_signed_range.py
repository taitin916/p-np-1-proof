#!/usr/bin/env python3
"""Re-run measurement session under signed deficiency range [-0.025, 0.058].
s = (E_pred-E_meas)/E_meas  (signed residual; negative = prediction short)
d = -s = (E_meas-E_pred)/E_meas (signed deficiency; positive = shortfall, negative = excess)
delta = |s| = |d| (magnitude; can never be negative)
"""
import csv, json, pathlib
HERE = pathlib.Path(__file__).parent
SRC = HERE.parent/"emc2-measurement-deficiency-20261222"/"results.csv"
LO, HI = -0.025, 0.058
rows=[]
for r in csv.DictReader(open(SRC)):
    s=float(r["signed_residual_pct"])/100; d=-s; delta=abs(s)
    rows.append(dict(case=r["case"], s=s, d_signed=d, delta=delta,
        in_band_d=LO<=d<=HI, in_band_s=LO<=s<=HI,
        kappa=float(r["kappa_implied"]),
        margin_to_nearest_edge_d=min(d-LO, HI-d)))
# sweep of symmetric magnitude gate delta_max across and beyond the range
grid=[-0.025,-0.01,0.0,1.4e-7,2.1e-7,9.7e-7,0.001,0.008502701782634743,0.01,
      0.025,0.025180589130232502,0.04,0.058,0.06767]
primary=[r for r in rows if not r["case"].startswith("B3")]  # B3 is B1+B2 combined, not independent
sweep=[dict(delta_max=g, passes_primary=sum(r["delta"]<=g for r in primary),
            n_primary=len(primary),
            passing=[r["case"] for r in primary if r["delta"]<=g]) for g in grid]
out=dict(range=[LO,HI], rows=rows, sweep=sweep,
  kappa_band_if_d_in_range=[1/(1-LO),1/(1-HI)],   # d=1-1/kappa approx via s=-d, kappa=1/(1+s)=1/(1-d)
  kappa_band_if_s_in_range=[1/(1+HI),1/(1+LO)],
  a2_distance_outside_s_band=abs(rows[1]["s"]-LO))
# fix ordering of kappa bands ascending
out["kappa_band_if_d_in_range"]=sorted(out["kappa_band_if_d_in_range"])
out["kappa_band_if_s_in_range"]=sorted(out["kappa_band_if_s_in_range"])
(HERE/"signed_range_results.json").write_text(json.dumps(out,indent=2))
with open(HERE/"signed_range_results.csv","w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
with open(HERE/"delta_max_sweep.csv","w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=["delta_max","passes_primary","n_primary","passing"])
    w.writeheader()
    for x in sweep: w.writerow({**x,"passing":";".join(x["passing"])})
for r in rows:
    print(f"{r['case']:26s} s={r['s']*100:+12.6f}% d={r['d_signed']*100:+12.6f}% delta={r['delta']*100:.6f}% "
          f"band_d={'PASS' if r['in_band_d'] else 'FAIL'} band_s={'PASS' if r['in_band_s'] else 'FAIL'} kappa={r['kappa']:.8f}")
print("\nsweep delta_max -> passes of",len(primary),"primary cases (B3 combined excluded)")
for x in sweep: print(f"  {x['delta_max']:+.9f} ({x['delta_max']*100:+.6f}%)  {x['passes_primary']}/{x['n_primary']}")
print("\nkappa band if d in [-0.025,0.058]:",out["kappa_band_if_d_in_range"])
print("kappa band if s in [-0.025,0.058]:",out["kappa_band_if_s_in_range"])
print("A2 outside s-band by fraction",out["a2_distance_outside_s_band"])
