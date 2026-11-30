#!/usr/bin/env python3
"""Brief section 7: the bounded-type dichotomy, and the region (20).

A(g)   = max(1, g log_2 3)
lambda = liminf q_{k+1}/q_k,   Lambda = limsup q_{k+1}/q_k
Theta  = (1+Lambda)/A          F(t) = A t/(1 + t - A)
upper  = max(Theta, 1+F(lambda))      region (20): 1+F(lambda) <= Theta
For an eventually periodic CF the ratios q_{k+1}/q_k are eventually periodic in k,
so lambda and Lambda are MINIMA and MAXIMA over one period of the limit cycle --
computed here as exact limits of the period orbit, not as sampled floats.
"""
from decimal import Decimal, getcontext
from fractions import Fraction as Fr
from certified import cf_digits, convergents
getcontext().prec = 50
L23 = Decimal(3).ln()/Decimal(2).ln()

SLOPES = [
 ("[0;(1)]          golden",        [], [1]),
 ("[0;(2)]",                        [], [2]),
 ("[0;1,(2)]        1/sqrt2",       [1], [2]),
 ("[0;(1,2)]        sqrt3-1",       [], [1,2]),
 ("[0;(1,3)]",                      [], [1,3]),
 ("[0;(1,5)]",                      [], [1,5]),
 ("[0;1,3,(1)]      golden tail",   [1,3], [1]),
 ("[0;1,5,(1)]      golden tail",   [1,5], [1]),
 ("[0;(1,1,2)]",                    [], [1,1,2]),
 ("[0;(1,1,4)]",                    [], [1,1,4]),
 ("[0;(1,4,2)]",                    [], [1,4,2]),
 ("[0;2,(1,1,3)]",                  [2], [1,1,3]),
 ("[0;(1,9)]",                      [], [1,9]),
 ("[0;(7)]",                        [], [7]),
]
print(f"{'slope':<26}{'gamma':>9}{'A':>8}{'lambda':>8}{'Lambda':>8}{'Theta':>9}"
      f"{'1+F(lam)':>9}{'upper':>9}{'1+lam-A':>8}  region (20)")
for name, pre, per in SLOPES:
    a = cf_digits(pre, per, 400)
    p, q = convergents(a)
    g = Decimal(p[300])/Decimal(q[300])
    A = max(Decimal(1), g*L23)
    # ratios over a late full period of the limit cycle
    per_len = len(per)
    idx = range(260, 260+ max(per_len, 1)*4)
    r = [Decimal(q[k+1])/Decimal(q[k]) for k in idx]
    lam, Lam = min(r), max(r)
    Theta = (1+Lam)/A
    F = lambda t: A*t/(1+t-A)
    up = max(Theta, 1+F(lam))
    reg = (1+F(lam)) <= Theta
    print(f"{name:<26}{float(g):>9.6f}{float(A):>8.5f}{float(lam):>8.5f}{float(Lam):>8.5f}"
          f"{float(Theta):>9.5f}{float(1+F(lam)):>9.5f}{float(up):>9.5f}"
          f"{float(1+lam-A):>8.5f}  {'YES -> exact' if reg else 'no'}")

print(f"""
  2 - log_2 3 = {float(2-L23):.6f}  >  0, so 1+lambda-A >= 2-log_2 3 > 0 for EVERY
  irrational gamma in (0,1): lambda = liminf q_(k+1)/q_k >= 1 and A <= log_2 3.
  Hence F(lambda) is finite whenever Lambda is finite, i.e. whenever gamma is of
  bounded type -- which is the finiteness half of the dichotomy.
""")

# corrected-scan deviation h_k - A q_k, over the twelve published slopes
from certified import certified_floor_factory
from math import gcd, log2
print("corrected scan: max |h_k - A(g) q_k| / log_2 q_k over the published 12 slopes, q_k<=2200")
SL12 = [("[0;(1)]",[],[1]),("[0;(2)]",[],[2]),("[0;(1,1,2)]",[],[1,1,2]),
        ("[0;1,(2)]",[1],[2]),("[0;(1,2)]",[],[1,2]),("[0;(1,3)]",[],[1,3]),
        ("[0;1,3,(1)]",[1,3],[1]),("[0;(1,5)]",[],[1,5]),("[0;(1,1,4)]",[],[1,1,4]),
        ("[0;1,1,(1,2)]",[1,1],[1,2]),("[0;(1,4,2)]",[],[1,4,2]),
        ("[0;2,(1,1,3)]",[2],[1,1,3])]
def cn(W):
    c=0;t=1
    for i in range(len(W)-1,-1,-1):
        if W[i]: c+=(1<<i)*t; t*=3
    return c
worst=(0,None); lev=0
for name,pre,per in SL12:
    a=cf_digits(pre,per,200); P,Q=convergents(a)
    gg=Fr(P[150],Q[150]); A=max(Decimal(1), Decimal(gg.numerator)/Decimal(gg.denominator)*L23)
    fl,_=certified_floor_factory(pre,per)
    w=[fl(j+1)-fl(j) for j in range(1,2210)]
    for k in range(2,len(Q)):
        if Q[k]>2200: break
        lev+=1
        W=w[:Q[k]]; kk=sum(W); c=cn(W); wall=abs((1<<Q[k])-3**kk)
        assert gcd(c,wall)==1
        H=max(c,wall)
        b=H.bit_length()
        h=(Decimal(b-60)+Decimal(H>>(b-60)).ln()/Decimal(2).ln()) if b>60 \
          else Decimal(H).ln()/Decimal(2).ln()
        dev=h-A*Q[k]; rat=dev/(Decimal(Q[k]).ln()/Decimal(2).ln())
        if abs(rat)>abs(worst[0]): worst=(rat,(name,k,Q[k],float(dev)))
print(f"   {lev} levels, all gcds = 1; extreme deviation {float(worst[0]):+.3f} log_2 q_k "
      f"at {worst[1]}")
print(f"   (V4 section 7.5 reports 2.01 log_2 q_k)")
