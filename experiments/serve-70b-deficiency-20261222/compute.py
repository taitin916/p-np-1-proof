#!/usr/bin/env python3
import csv, json, math
from pathlib import Path
OUT=Path(__file__).parent
USERS=10000; HBM=80.0; USABLE_FRAC=0.90
LAYERS=80; KV_HEADS=8; HEAD_DIM=128
COMPUTE_CAP=3000//15
weights={'FP16':140.0,'FP8':70.0,'INT4':35.0}
kv_bytes={'FP16':2,'FP8':1,'INT4':1}
contexts=[2048,4096,8192]

def kv_gb(prec,ctx):
    # K and V, decimal GB
    return 2*LAYERS*KV_HEADS*HEAD_DIM*kv_bytes[prec]*ctx/1e9

rows=[]
for prec,w in weights.items():
  for tp in [1,2,4,8]:
    usable=tp*HBM*USABLE_FRAC
    pool=usable-w
    row={'precision':prec,'tp':tp,'weights_gb':w,'usable_hbm_gb':usable,'kv_pool_gb':round(pool,3)}
    for ctx in contexts:
        per=kv_gb(prec,ctx)
        kv_users=math.floor(pool/per) if pool>0 else 0
        conc=min(kv_users,COMPUTE_CAP) if kv_users>0 else 0
        row[f'kv_per_user_{ctx}_gb']=round(per,6)
        row[f'kv_users_{ctx}']=kv_users
        row[f'concurrent_{ctx}']=conc
        row[f'replicas_{ctx}']=math.ceil(USERS/conc) if conc else None
        row[f'total_gpus_{ctx}']=row[f'replicas_{ctx}']*tp if conc else None
    conc=row['concurrent_4096']
    row['deficiency_4096']=round(1-conc/USERS,6)
    row['users_per_gpu_4096']=round(conc/tp,3) if conc else 0
    row['feasible_4096']=conc>0
    # verification
    alloc=w+conc*kv_gb(prec,4096)
    row['allocated_gb_4096']=round(alloc,3)
    row['verification_pass']=bool(conc and alloc<=usable+1e-9 and row['replicas_4096']*conc>=USERS)
    rows.append(row)

with open(OUT/'results.csv','w',newline='') as f:
    wr=csv.DictWriter(f,fieldnames=rows[0].keys());wr.writeheader();wr.writerows(rows)
(OUT/'results.json').write_text(json.dumps(rows,indent=2))

lines=[0.90,0.95,0.98,0.99,0.999]
entry=[]
for line in lines:
    passing=[r for r in rows if r['deficiency_4096']<=line]
    entered=[r for r in rows if r['deficiency_4096']<=line and (line==lines[0] or r['deficiency_4096']>lines[lines.index(line)-1])]
    entry.append({'line':line,'passing':len(passing),'entered':[f"{r['precision']} TP{r['tp']}" for r in entered]})
(OUT/'entry_points.json').write_text(json.dumps(entry,indent=2))
print(json.dumps({'rows':rows,'entry':entry},indent=2))
