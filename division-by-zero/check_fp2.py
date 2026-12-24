# field F_{p^2}, inv(0)=t (t outside F_p): 17-identity suite + markers; archive-pair as calibration
from itertools import product
def suite(C,add,mul,inv,Z,O,neg,emb):
    div=lambda x,y:mul(x,inv(y)); r={}
    P=list(product(C,C)); T=list(product(C,C,C))
    r['ac']=all(add(x,y)==add(y,x) for x,y in P); r['mc']=all(mul(x,y)==mul(y,x) for x,y in P)
    r['aa']=all(add(add(x,y),z)==add(x,add(y,z)) for x,y,z in T)
    r['ma']=all(mul(mul(x,y),z)==mul(x,mul(y,z)) for x,y,z in T)
    r['d']=all(mul(x,add(y,z))==add(mul(x,y),mul(x,z)) for x,y,z in T)
    r['a0']=all(add(x,Z)==x for x in C); r['m1']=all(mul(x,O)==x for x in C)
    r['ss']=all(add(x,neg(x))==Z for x in C); r['z']=all(mul(Z,x)==Z for x in C)
    r['can']=all(add(x,y)!=add(x,z) or y==z for x,y,z in T)
    ring=sum(r.values()); e=[emb(a) for a in range(p)]; nz=[x for x in e if x!=Z]
    q=dict(total=all(div(x,y) in C for x,y in P),
      dinv=all(mul(div(x,y),y)==x for x,y in P), self=all(div(x,x)==O for x in C),
      invol=all(inv(inv(x))==x for x in C), mdc=all(div(mul(x,y),y)==x for x,y in P),
      cemb=all(mul(s,y)!=mul(s,z) or y==z for s in nz for y,z in P),
      carb=all(mul(s,y)!=mul(s,z) or y==z for s in C if s!=Z for y,z in P))
    img=[div(a,Z) for a in e]
    return dict(ring=ring,div=sum(q.values()),total=ring+sum(q.values()),distinct=len(set(img)),
      marker_declared=not set(img)&set(nz), marker_strict=not set(img)&set(e), zero_over_zero=img[0]==Z)
for p in (2,3,5,7):
    b,c=next((b,c) for b in range(p) for c in range(p) if all((x*x-b*x-c)%p for x in range(p)))
    C=list(product(range(p),range(p)))
    add=lambda x,y:((x[0]+y[0])%p,(x[1]+y[1])%p); neg=lambda x:(-x[0]%p,-x[1]%p)
    mul=lambda x,y:((x[0]*y[0]+c*x[1]*y[1])%p,(x[0]*y[1]+x[1]*y[0]+b*x[1]*y[1])%p)
    tab={x:next(y for y in C if mul(x,y)==(1,0)) for x in C if x!=(0,0)}; tab[(0,0)]=(0,1)
    print(p,'F_p^2',suite(C,add,mul,tab.get,(0,0),(1,0),neg,lambda a:(a,0)))
    m2=lambda x,y:(x[0]*y[0]%p,x[1]*y[1]%p)
    iv=lambda x:(pow(x[0],p-2,p) if x[0] else 0, pow(x[1],p-2,p) if x[1] else 1)
    print(p,'a-pair',suite(C,add,m2,iv,(0,0),(1,1),neg,lambda a:(a,a)))
