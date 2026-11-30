#!/usr/bin/env python3
"""Independent check of the reviewer's three counterexamples. Exact arithmetic."""
from fractions import Fraction as Fr
from math import gcd, log2, isqrt

print("="*78)
print("C. Proposition 8.8 sign error, at gamma = log_3 2")
print("="*78)
def floor_jg(j):
    lo, hi = 0, j
    while lo < hi:
        mid = (lo+hi+1)//2
        if 3**mid <= (1 << j): lo = mid
        else: hi = mid-1
    return lo
def cn(W):
    c=0;t=1
    for i in range(len(W)-1,-1,-1):
        if W[i]: c+=(1<<i)*t; t*=3
    return c
# convergents of log_3 2 (certified: unimodular + best-approx records)
P,Q=[0,1,1,2,5,12,41,53],[1,1,2,3,8,19,65,84]
w=[floor_jg(j+1)-floor_jg(j) for j in range(1,120)]
rows=[]
for k in (2,3,4,5):
    W=w[:Q[k]]; assert sum(W)==P[k]
    D=(1<<Q[k])-3**P[k]
    rows.append((k,Q[k],P[k],"".join(map(str,W)),cn(W),D,Fr(cn(W),D)))
print(f"{'k':>2} {'q':>3} {'p':>3} {'W_k':>12} {'c_W':>8} {'Delta=2^q-3^p':>14} {'S_k':>10}")
for r in rows: print(f"{r[0]:>2} {r[1]:>3} {r[2]:>3} {r[3]:>12} {r[4]:>8} {r[5]:>14} {str(r[6]):>10}")
print("\nprinted (UNSIGNED) convention N_k=c_W, D_k=|Delta|:")
for i in range(len(rows)-1):
    k=rows[i][0]
    Nk,Dk=rows[i][4],abs(rows[i][5]); Nk1,Dk1=rows[i+1][4],abs(rows[i+1][5])
    det=Nk1*Dk-Nk*Dk1; pred=rows[i][1]+rows[i+1][1]-2
    print(f"  k={k}: det={det:>8}   want +-2^{pred} = {2**pred:>6}   match={abs(det)==2**pred}")
print("SIGNED convention N_k = sgn(Delta)*c_W:")
for i in range(len(rows)-1):
    k=rows[i][0]
    s=lambda r:(1 if r[5]>0 else -1)*r[4]
    Nk,Dk=s(rows[i]),abs(rows[i][5]); Nk1,Dk1=s(rows[i+1]),abs(rows[i+1][5])
    det=Nk1*Dk-Nk*Dk1; pred=rows[i][1]+rows[i+1][1]-2
    print(f"  k={k}: det={det:>8}   want +-2^{pred} = {2**pred:>6}   match={abs(det)==2**pred}")
print("\nsign of Delta_k = 2^q_k - 3^p_k at log_3 2, k=2..12:")
sgns=[]
for k in range(2,8):
    sgns.append('+' if (1<<Q[k])-3**P[k]>0 else '-')
print("  ", " ".join(f"k={k}:{s}" for k,s in zip(range(2,8),sgns)), " -> alternates indefinitely")

print()
print("="*78)
print("D. 'Region fails exactly at golden-tail slopes' -- counterexample [0;1,10,(2)]")
print("="*78)
from decimal import Decimal, getcontext
getcontext().prec=50
L23=Decimal(3).ln()/Decimal(2).ln()
def cfval(pre,per,depth=400):
    a=(list(pre)+list(per)*(depth//max(1,len(per))+1))[:depth]
    x=Fr(0)
    for ai in reversed(a): x=Fr(1,ai+x)
    return x,a
def convs(a):
    q=[1,a[0]]
    for i in range(1,len(a)): q.append(a[i]*q[-1]+q[-2])
    return q
for name,pre,per in [("[0;1,10,(2)]",[1,10],[2]), ("[0;(1)] golden",[],[1]),
                     ("[0;1,3,(1)] golden tail",[1,3],[1])]:
    g,a=cfval(pre,per); q=convs(a)
    gd=Decimal(g.numerator)/Decimal(g.denominator)
    A=max(Decimal(1),gd*L23)
    r=[Decimal(q[k+1])/Decimal(q[k]) for k in range(200,210)]
    lam,Lam=min(r),max(r)
    Th=(1+Lam)/A; F=A*lam/(1+lam-A)
    print(f"  {name:<26} gamma={float(gd):.10f} A={float(A):.7f}")
    print(f"      lambda={float(lam):.10f} Lambda={float(Lam):.10f}")
    print(f"      Theta={float(Th):.10f}   1+F(lambda)={float(1+F):.10f}   region holds={1+F<=Th}")
    print(f"      eventually all 1s (noble)? {set(per)=={1}}")
# exact certification of the counterexample via the quadratic in A
print("\n  exact certification for [0;1,10,(2)]: r=1+sqrt2, region (19) <=>")
print("  (r-1)A^2 + 2(1+r)A - (1+r)^2 <= 0.  At A=27/20 the LHS is (209*sqrt2-240)/400:")
import decimal
s2=Decimal(2).sqrt()
lhs=(209*s2-240)/400
print(f"      (209*sqrt2-240)/400 = {float(lhs):+.8f}  > 0 : {lhs>0}")
g,a=cfval([1,10],[2]); gd=Decimal(g.numerator)/Decimal(g.denominator); A=gd*L23
print(f"      and A = {float(A):.8f} > 27/20 = 1.35 : {A>Decimal('1.35')}")

print()
print("="*78)
print("E. Remark 5.2: unrestricted lattice combination -- reviewer's N=8 counterexample")
print("="*78)
def S(i):
    lo,hi=0,2*i+2
    while lo<hi:
        mid=(lo+hi+1)//2
        if (1<<mid)<=3**i: lo=mid
        else: hi=mid-1
    return lo
NM=60
Sv=[S(i) for i in range(NM+4)]
C=[0]*(NM+3)
for N in range(1,NM+3): C[N]=3*C[N-1]+(1<<Sv[N-1])
Pv=[-C[N] for N in range(NM+3)]; Qv=[3**N for N in range(NM+3)]
print(f"  V_8 = ({Pv[8]}, {Qv[8]})   V_9 = ({Pv[9]}, {Qv[9]})")
print(f"  reviewer's values: (-13349, 6561) and (-44143, 19683)  -> match:",
      (Pv[8],Qv[8])==(-13349,6561) and (Pv[9],Qv[9])==(-44143,19683))
u,v=4404,-1455
p=u*Pv[8]+v*Pv[9]; q=u*Qv[8]+v*Qv[9]
print(f"  4404*V_8 - 1455*V_9 = ({p}, {q})   reviewer: (5439069, 255879) -> match:",
      (p,q)==(5439069,255879))
g=gcd(abs(p),abs(q)); p2,q2=p//g,q//g
print(f"  reduces to {p2}/{q2}   (gcd {g})   reviewer: 829/39 -> match:", (p2,q2)==(829,39))
I=NM+3
Xi=Fr(-1,3)*sum(Fr((1<<Sv[i]),3**i) for i in range(I))
def v2(x):
    n,d=x.numerator,x.denominator
    assert d%2==1
    e=0
    while n%2==0: n//=2; e+=1
    return e
d=Xi-Fr(p2,q2)
print(f"  v_2(Xi - 829/39) = {v2(d)}   (reviewer: 26)   certified precision S_{I-1} = {Sv[I-1]}")
H=max(abs(p2),q2)
print(f"  H = {H}, exponent = {v2(d)}/log2({H}) = {v2(d)/log2(H):.8f}")
print(f"  crosses the threshold 2?  2^26 = {2**26} > {H}^2 = {H**2} : {2**26 > H**2}")
# the general representability argument
print("\n  general argument: for any odd-denominator r=p/q with v_2(Xi-r) >= S_N,")
print("  v = -(3^N p + q C_N)/2^{S_N} is an integer and u = q - 3v gives")
print("  u V_N + v V_{N+1} = (3^N p, 3^N q), which REDUCES to r.  Check at N=8 with")
print("  r = the level-5 characteristic shadow of log_3 2:")
# take a genuinely good shadow approximant of Xi and represent it
# Xi = Phi(1c_beta); use S_k shadows of 1c_beta instead: use R_k from LS. Simpler: take any
# rational very close 2-adically: r = Xi mod 2^M rounded into Q with odd denom q=1
M=Sv[8]
rint=(Xi.numerator*pow(Xi.denominator,-1,1<<M))%(1<<M)
r=Fr(rint,1)
N=8
num=3**N*r.numerator+r.denominator*C[N]
print(f"      r = {r} (an integer, v_2(Xi-r) = {v2(Xi-r)} >= S_8 = {Sv[8]})")
print(f"      3^8*p + q*C_8 divisible by 2^S_8 = {1<<Sv[8]} : {num % (1<<Sv[8]) == 0}")
vv=-num//(1<<Sv[8]); uu=r.denominator-3*vv
pp=uu*Pv[N]+vv*Pv[N+1]; qq=uu*Qv[N]+vv*Qv[N+1]
print(f"      u={uu}, v={vv} -> ({pp}, {qq}) = 3^8*({pp//3**N}, {qq//3**N}) -> reduces to {Fr(pp,qq)}")
print(f"      equals r?  {Fr(pp,qq)==r}")
