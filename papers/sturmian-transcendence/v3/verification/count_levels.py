from certified import certified_floor_factory, convergents, cf_digits
from math import gcd
SLOPES = [("[0;(1)]", [], [1]), ("[0;(2)]", [], [2]), ("[0;(1,1,2)]", [], [1,1,2]),
          ("[0;1,(2)]", [1], [2]), ("[0;(1,2)]", [], [1,2]), ("[0;(1,3)]", [], [1,3]),
          ("[0;1,3,(1)]", [1,3], [1]), ("[0;(1,5)]", [], [1,5]),
          ("[0;(1,1,4)]", [], [1,1,4]), ("[0;1,1,(1,2)]", [1,1], [1,2]),
          ("[0;(1,4,2)]", [], [1,4,2]), ("[0;2,(1,1,3)]", [2], [1,1,3])]
QMAX=2200
def cn(W):
    c=0;t=1
    for i in range(len(W)-1,-1,-1):
        if W[i]: c+=(1<<i)*t; t*=3
    return c
for kstart in (0,1,2):
    lev=0; big=[]
    for name,pre,per in SLOPES:
        a=cf_digits(pre,per,200); P,Q=convergents(a)
        fl,_=certified_floor_factory(pre,per)
        w=[fl(j+1)-fl(j) for j in range(0,QMAX+6)]   # j>=0, the buggy word
        for k in range(kstart,len(Q)):
            if Q[k]>QMAX: break
            if Q[k]<1: continue
            lev+=1
            W=w[:Q[k]]; kk=sum(W)
            g=gcd(cn(W),abs((1<<len(W))-3**kk))
            if g>1: big.append((name,k,Q[k],g))
    print(f"kstart={kstart}: {lev} levels, {len(big)} nonunit gcds, largest={max([b[3] for b in big],default=1)}")
    if kstart==1:
        for b in big: print("     ",b)
