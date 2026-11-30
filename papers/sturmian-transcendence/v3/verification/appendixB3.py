#!/usr/bin/env python3
"""Targeted fixture for the three numeric reports in Appendix B.3."""
from decimal import Decimal, getcontext
from certified import certified_floor_factory, convergents, cf_digits
getcontext().prec=40

SL=[("golden [0;(1)]",[],[1],19),("sqrt2-1 [0;(2)]",[],[2],11),
    ("[0;(5,1)]",[],[5,1],9),("log_3 2",None,None,7)]
def floor_jg(j):
    lo,hi=0,j
    while lo<hi:
        mid=(lo+hi+1)//2
        if 3**mid<=(1<<j): lo=mid
        else: hi=mid-1
    return lo

print("(a) depth identity lcp(c_gamma, W^oo) = q_{k+1}+q_k-2 vs the -1 variant")
tot=m2=m1=0
for name,pre,per,nlev in SL:
    if pre is None:
        P,Q=[0,1,1,2,5,12,41,53],[1,1,2,3,8,19,65,84]
        fl=floor_jg
    else:
        a=cf_digits(pre,per,80); P,Q=convergents(a)
        fl,_=certified_floor_factory(pre,per)
    w=[fl(j+1)-fl(j) for j in range(1,Q[min(nlev+1,len(Q)-1)]+3)]
    n=0
    for k in range(2,len(Q)-1):
        if n>=nlev or Q[k+1]+3>len(w): break
        W=w[:Q[k]]
        # lcp of c_gamma with W^oo
        L=0
        while L<len(w) and w[L]==W[L%len(W)]: L+=1
        tot+=1; n+=1
        if L==Q[k+1]+Q[k]-2: m2+=1
        if L==Q[k+1]+Q[k]-1: m1+=1
    print(f"    {name:<18} {n} levels")
print(f"    total levels = {tot};  -2 formula holds at {m2}/{tot};  -1 variant holds at {m1}/{tot}")
print(f"    => the -1 variant FAILS at {tot-m1}/{tot}.  The manuscript says 'failing at 0 of 46'.")

print("\n(b) the silver limit")
s2=Decimal(2).sqrt()
print(f"    1+sqrt2       = {1+s2}  -> 2.414214 to 6 dp : {str(1+s2)[:8]=='2.414213' or round(float(1+s2),6)==2.414214}")
print(f"    1+sqrt2+1     = {2+s2}  (what the manuscript prints as equal to 2.414214)")
print(f"    the limit of w_sh at gamma = sqrt2-1 is Lambda = 1+sqrt2 = {round(float(1+s2),6)}")

print("\n(c) [0;(5,1)] : the ratio q_{k+1}/q_k has TWO subsequential limits")
a=cf_digits([],[5,1],200); P,Q=convergents(a)
r=[Decimal(Q[k+1])/Decimal(Q[k]) for k in range(150,160)]
print(f"    late ratios: {[round(float(x),5) for x in r[:6]]}")
print(f"    liminf = {round(float(min(r)),5)}   limsup = {round(float(max(r)),5)}")
t=(Decimal(5)+Decimal(45).sqrt())/2
print(f"    exact: roots of t^2-5t-5=0 give {round(float(t),5)} and 1+1/t = {round(float(1+1/t),5)}")
print(f"    so 5.85410 is the LIMSUP, not a limit; the other subsequence tends to 1.17082.")
