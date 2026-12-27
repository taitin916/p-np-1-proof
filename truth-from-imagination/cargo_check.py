from itertools import combinations
from csv import writer
with open('Cargo-Checks.csv','w',newline='') as f:
 w=writer(f)
 w.writerow(['E mass','port','starboard','port mass','starboard mass','absolute difference','allowed','accepted'])
 for e,t in [(6,0),(5,0),(5,1),(12,0)]:
  m=dict(zip('ABCDE',[1,2,3,4,e]))
  results=[]
  for p in combinations(m,2):
   q=[j for j in m if j not in p]
   x,y=sum(m[j] for j in p),sum(m[j] for j in q)
   d=abs(x-y)
   results.append((d,''.join(p)))
   w.writerow([e,''.join(p),''.join(q),x,y,d,t,int(d<=t)])
  print(e,t,results)
