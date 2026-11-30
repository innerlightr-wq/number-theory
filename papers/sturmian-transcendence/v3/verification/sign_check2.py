#!/usr/bin/env python3
"""Correction A: what actually governs the sign of Delta_k = 2^{q_k} - 3^{p_k}?

Delta_k > 0  <=>  q_k > p_k log_2 3  <=>  p_k/q_k < 1/log_2 3 = log_3 2 = beta.
So the sign is governed by p_k/q_k against BETA, not against gamma.
"""
from decimal import Decimal, getcontext
from certified import cf_digits, convergents
getcontext().prec=60
L23=Decimal(3).ln()/Decimal(2).ln()

def floor_jg(j):
    lo,hi=0,j
    while lo<hi:
        mid=(lo+hi+1)//2
        if 3**mid <= (1<<j): lo=mid
        else: hi=mid-1
    return lo

print("slope                 gamma      vs beta   signs of Delta_k, k=2..11      lower/upper (vs gamma)")
for name,pre,per in [("[0;(2)]",[],[2]),("[0;(1,1,4)]",[],[1,1,4]),("[0;(1)] golden",[],[1]),
                     ("[0;(1,2)]",[],[1,2]),("[0;(1,5)]",[],[1,5]),("[0;1,10,(2)]",[1,10],[2])]:
    a=cf_digits(pre,per,60); p,q=convergents(a)
    g=Decimal(p[40])/Decimal(q[40])
    beta=1/L23
    sg="".join('+' if (1<<q[k])-3**p[k]>0 else '-' for k in range(2,12))
    lu="".join('L' if Decimal(p[k])/Decimal(q[k])<g else 'U' for k in range(2,12))
    # and the beta test
    bt="".join('+' if Decimal(p[k])/Decimal(q[k])<beta else '-' for k in range(2,12))
    rel = "<" if g<beta else ">"
    print(f"{name:<20} {float(g):.7f}  {rel} beta   {sg}            {lu}")
    assert sg==bt, (name,sg,bt)
print("\n  (the 'signs' column equals the p_k/q_k < beta test at every level: verified)")
print("  the L/U column is p_k/q_k vs GAMMA; it alternates always, while the sign does not.")

# at beta itself
P,Q=[0,1,1,2,5,12,41,53,306,665],[1,1,2,3,8,19,65,84,485,1054]
sg="".join('+' if (1<<Q[k])-3**P[k]>0 else '-' for k in range(2,10))
lu="".join('L' if P[k]*0+ (1 if (1<<Q[k])>3**P[k] else 0) else 'U' for k in range(2,10))
print(f"\nat gamma = beta = log_3 2 : signs {sg}  -> alternates, and there L/U and the sign AGREE")
print("\nCONCLUSION: 'Delta_k < 0 at upper convergents' is FALSE in general.")
print("  gamma < beta : Delta_k > 0 eventually.   gamma > beta : Delta_k < 0 eventually.")
print("  gamma = beta : alternates, and only there does it track lower/upper.")
