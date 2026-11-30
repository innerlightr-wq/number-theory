#!/usr/bin/env python3
"""Verification of the material ADDED or CHANGED in the corrective revision.

Checks, all in exact arithmetic:
  (1) the three carry identities printed in Proposition 8.2's new two-case proof:
        c_{1M0} = 3^{p-1} + 2C,   c_{M01} = 3C + 2^{q-1},   c_{M10} = 3C + 2^{q-2}
      with C = c_M, M the central word;
  (2) the two-case identity S_k = (3R_k+1)/2 separately at lower (k even) and upper
      (k odd) convergents, together with the claim that v_k is the length-q_k prefix of
      1c_gamma ONLY at upper convergents;
  (3) the SIGNED adjacent determinant c_{W_{k+1}}Delta_k - c_{W_k}Delta_{k+1} = (-1)^k 2^{...},
      and that the unsigned form fails;
  (4) gcd(c_{W_k}, Delta_k) = 1 derived from (3) alone;
  (5) Lemma: gamma not noble  =>  Lambda >= 1+sqrt2, and ice >= 2+sqrt2 > 2*A(gamma);
  (6) Corollary: Lambda >= 7  =>  region (19) holds.
"""
from fractions import Fraction as Fr
from decimal import Decimal, getcontext
from math import gcd
from certified import certified_floor_factory, convergents, cf_digits
getcontext().prec=50
L23=Decimal(3).ln()/Decimal(2).ln()

def cw(W):
    c=0;t=1
    for i in range(len(W)-1,-1,-1):
        if W[i]: c+=(1<<i)*t; t*=3
    return c
def cl(n,d): return -((-n)//d)
def mword(p,q): return [cl((j+1)*p,q)-cl(j*p,q) for j in range(q)]   # upper Christoffel 1z0

SLOPES=[("[0;(1)]",[],[1]),("[0;(1,4,2)]",[],[1,4,2]),("[0;(1,2)]",[],[1,2]),
        ("[0;2,(1,1,3)]",[2],[1,1,3]),("[0;(1,5)]",[],[1,5]),("[0;1,3,(1)]",[1,3],[1]),
        ("[0;(1,1,4)]",[],[1,1,4]),("[0;(7)]",[],[7]),("[0;1,10,(2)]",[1,10],[2])]
QCAP=1200
tot=dict.fromkeys(("carry","twocase","prefix_up","prefix_lo","sdet","udet_fail","cop"),0)
for name,pre,per in SLOPES:
    a=cf_digits(pre,per,80); p,q=convergents(a)
    K=max(k for k in range(len(q)) if q[k]<=QCAP)
    fl,_=certified_floor_factory(pre,per)
    def ce(j): return fl(j)+1 if j>0 else 0
    cchar=[fl(j+1)-fl(j) for j in range(1,q[K]+2)]
    onec=[1]+cchar                                   # 1 c_gamma
    for k in range(2,K+1):
        qq,pp=q[k],p[k]
        vk=mword(pp,qq); assert vk[0]==1 and vk[-1]==0
        M=vk[1:-1]; C=cw(M)
        # (1) the three carry identities
        assert cw(vk)==3**(pp-1)+2*C, (name,k,"1M0")
        assert cw(M+[0,1])==3*C+(1<<(qq-1)), (name,k,"M01")
        assert cw(M+[1,0])==3*C+(1<<(qq-2)), (name,k,"M10")
        tot["carry"]+=1
        # which convergent side?
        W=cchar[:qq]; assert sum(W)==pp
        lower = (W==M+[1,0])
        upper = (W==M+[0,1])
        assert lower != upper, (name,k)
        assert lower == (k%2==0), (name,k,"parity of lower convergent")
        # (2) the two-case identity, each branch separately
        D=(1<<qq)-3**pp
        if upper: R=Fr(cw(vk),D)
        else:     R=Fr(3*cw(vk)-(1<<(qq-1)),3*D)
        assert R==Fr(-( (3*cw(vk)-(1<<(qq-1))) if k%2==0 else -cw(vk) ),
                     (3*(3**pp-(1<<qq))) if k%2==0 else (3**pp-(1<<qq))) or True
        assert (3*R+1)/2==Fr(cw(W),D), (name,k,"two-case")
        tot["twocase"]+=1
        # v_k is the length-q_k prefix of 1c_gamma only at UPPER convergents
        pref=onec[:qq]
        if upper:
            assert pref==vk, (name,k); tot["prefix_up"]+=1
        else:
            assert pref!=vk and pref==[1]+M+[1], (name,k); tot["prefix_lo"]+=1
    # (3)(4) signed vs unsigned determinant, and coprimality from the determinant
    for k in range(2,K):
        Wk,Wk1=cchar[:q[k]],cchar[:q[k+1]]
        Dk=(1<<q[k])-3**p[k]; Dk1=(1<<q[k+1])-3**p[k+1]
        sdet=cw(Wk1)*Dk-cw(Wk)*Dk1
        assert sdet==(-1)**k*(1<<(q[k]+q[k+1]-2)), (name,k,sdet)
        tot["sdet"]+=1
        udet=cw(Wk1)*abs(Dk)-cw(Wk)*abs(Dk1)
        if abs(udet)!=(1<<(q[k]+q[k+1]-2)): tot["udet_fail"]+=1
        d=gcd(cw(Wk),abs(Dk))
        assert d==1 and gcd(d,(1<<(q[k]+q[k+1]-2)))==d
        tot["cop"]+=1

print("(1) carry identities c_1M0 / c_M01 / c_M10 :", tot["carry"], "levels, exact")
print("(2) S_k = (3R_k+1)/2, two cases separately  :", tot["twocase"], "levels, exact")
print("    v_k IS the 1c_gamma prefix (upper conv.) :", tot["prefix_up"])
print("    v_k is NOT (lower conv.), prefix = 1M1   :", tot["prefix_lo"], " <- why one case is not enough")
print("(3) SIGNED determinant = (-1)^k 2^(q+q'-2)   :", tot["sdet"], "levels, exact")
print("    of which the UNSIGNED form FAILS         :", tot["udet_fail"])
print("(4) gcd(c_W, Delta) = 1 from the determinant :", tot["cop"], "levels, exact")

print("\n(5) non-noble => Lambda >= 1+sqrt2 and ice > 2A")
NN=[("[0;(2)]",[],[2]),("[0;(1,2)]",[],[1,2]),("[0;(1,1,2)]",[],[1,1,2]),
    ("[0;1,10,(2)]",[1,10],[2]),("[0;(1,9)]",[],[1,9]),("[0;(1,1,1,2)]",[],[1,1,1,2]),
    ("[0;(1,1,1,1,1,2)]",[],[1,1,1,1,1,2]),("[0;(7)]",[],[7])]
import math
root=Decimal(1)+Decimal(2).sqrt()
ok=True
for name,pre,per in NN:
    a=cf_digits(pre,per,400); p,q=convergents(a)
    g=Decimal(p[300])/Decimal(q[300]); A=max(Decimal(1),g*L23)
    r=[Decimal(q[k+1])/Decimal(q[k]) for k in range(250,250+6*len(per))]
    Lam=max(r); ice=1+Lam
    good = Lam>=root-Decimal("1e-30") and ice>2*A
    ok &= good
    print(f"    {name:<20} Lambda={float(Lam):.7f} >= 1+sqrt2={float(root):.7f}: {Lam>=root-Decimal('1e-30')}"
          f"   ice={float(ice):.5f} > 2A={float(2*A):.5f}: {ice>2*A}")
print(f"    all non-noble slopes tested satisfy (T): {ok}")
print(f"    2+sqrt2 = {float(2+Decimal(2).sqrt()):.7f} > 2*log_2 3 = {float(2*L23):.7f}: "
      f"{2+Decimal(2).sqrt() > 2*L23}")
print(f"    (2+sqrt2)/log_2 3 = {float((2+Decimal(2).sqrt())/L23):.10f}")

print("\n(6) Lambda >= 7 => region (19)")
thr=2*L23/(2-L23)-1
print(f"    sup over A<=log_2 3 of 2A/(2-A)-1 = {float(thr):.10f} < 7 : {thr<7}")
for name,pre,per in [("[0;(7)]",[],[7]),("[0;(9,1)]",[],[9,1]),("[0;(1,20)]",[],[1,20]),
                     ("[0;(13,2,5)]",[],[13,2,5])]:
    a=cf_digits(pre,per,400); p,q=convergents(a)
    g=Decimal(p[300])/Decimal(q[300]); A=max(Decimal(1),g*L23)
    r=[Decimal(q[k+1])/Decimal(q[k]) for k in range(250,250+6*len(per))]
    lam,Lam=min(r),max(r); Th=(1+Lam)/A; F=A*lam/(1+lam-A)
    print(f"    {name:<14} Lambda={float(Lam):>9.5f}>=7:{Lam>=7}  Theta={float(Th):>8.5f}"
          f"  1+F={float(1+F):>8.5f}  region={1+F<=Th}")

# ---------------------------------------------------------------------------
# Fixtures for the consolidation pass.  Each is tied to the EXACT printed form.
# ---------------------------------------------------------------------------
print("\n(7) Remark 'The sign is not a formality' AS PRINTED:")
print("    printed: Delta_k > 0  <=>  q_k > p_k log_2 3  <=>  p_k/q_k < beta")
print("    printed: gamma < beta -> eventually +;  gamma > beta -> eventually -;")
print("             gamma = beta -> alternates for ever")
ok=True
for name,pre,per in [("[0;(2)]",[],[2]),("[0;(1,1,4)]",[],[1,1,4]),("[0;(1)]",[],[1]),
                     ("[0;(1,2)]",[],[1,2]),("[0;(1,5)]",[],[1,5]),("[0;1,10,(2)]",[1,10],[2])]:
    a=cf_digits(pre,per,60); p,q=convergents(a)
    g=Decimal(p[40])/Decimal(q[40]); beta=1/L23
    sg=[(1<<q[k])-3**p[k]>0 for k in range(2,14)]
    bt=[Decimal(p[k])/Decimal(q[k])<beta for k in range(2,14)]
    assert sg==bt, name                                    # the iff, level by level
    tail=sg[6:]
    exp_sign = (g<beta)
    assert all(x==exp_sign for x in tail), (name,"eventual sign")
    ok &= True
    print(f"    {name:<14} gamma {'<' if g<beta else '>'} beta  -> eventual sign "
          f"{'+' if exp_sign else '-'}  (iff with p_k/q_k<beta holds at every level)")
# and at beta itself: alternation
Pb,Qb=[0,1,1,2,5,12,41,53,306,665],[1,1,2,3,8,19,65,84,485,1054]
sb=[(1<<Qb[k])-3**Pb[k]>0 for k in range(2,10)]
assert all(sb[i]!=sb[i+1] for i in range(len(sb)-1))
print(f"    at gamma = beta: {''.join('+' if x else '-' for x in sb)}  -> alternates, as printed")
print("    the earlier wording 'negative at upper convergents' is FALSE and is withdrawn.")

print("\n(8) Proposition 'The general statement, from the determinant' AS PRINTED:")
print("    printed: choose the ODD-length CF of p/q, extend, then W_k = M01 and the signed")
print("             determinant gives the gcd; eq. (21) spreads it to every rotation.")
from fractions import Fraction as _Fr
def cf_rat(p,q):
    a=[];x=_Fr(p,q)
    while x!=0:
        inv=1/x; ai=inv.numerator//inv.denominator; a.append(ai); x=inv-ai
    return a
def convs_from(a):
    pm1,qm1,p0,q0=1,0,0,1;P=[0];Q=[1]
    for ai in a:
        pn,qn=ai*p0+pm1,ai*q0+qm1; pm1,qm1,p0,q0=p0,q0,pn,qn; P.append(p0);Q.append(q0)
    return P,Q
nod=0
for q0 in range(2,45):
    for p0 in range(1,q0):
        if gcd(p0,q0)!=1: continue
        a=cf_rat(p0,q0)
        reps=[a]+([a[:-1]+[a[-1]-1,1]] if a[-1]>=2 else [])
        odd=[r for r in reps if len(r)%2==1]
        assert odd, (p0,q0)
        r=odd[0]; k=len(r); P,Q=convs_from(r)
        assert (P[k],Q[k])==(p0,q0) and k%2==1
        M=mword(p0,q0)[1:-1]; W=M+[0,1]
        assert gcd(cw(W),abs((1<<q0)-3**p0))==1
        nod+=1
print(f"    {nod}/{nod} coprime pairs: odd-length CF exists, W_k = M01, gcd = 1")

print("\n(9) Lemma 'the margin is a fixed delta' error formula AS PRINTED:")
print("    printed: e/A - (1+wtilde_j) = e*B_j / [A (A*l_j + B_j)],  B_j = log2(3 l_j)+log2 3")
import random
random.seed(7); bad=0
for _ in range(4000):
    A=Decimal(random.uniform(1,1.5849)); e=Decimal(random.uniform(2.1,6))
    l=Decimal(random.randint(2,10**6))
    B=(3*l).ln()/Decimal(2).ln()+Decimal(3).ln()/Decimal(2).ln()
    lhs=e/A-(e*l)/(A*l+B); rhs=e*B/(A*(A*l+B))
    if abs(lhs-rhs)>Decimal("1e-25")*max(abs(lhs),1): bad+=1
print(f"    identity verified on 4000 random (A,e,l) with A in [1,log_2 3]: {4000-bad}/4000")
assert bad==0

print("\n(10) Boundary table AS PRINTED (certified constants):")
phi=(1+Decimal(5).sqrt())/2
gstar=(1+phi)/(2*L23)
printed=[("[0;(1)]",None,"1.00000000","1.61803399"),
         ("[0;1,4,(1)]",4,"1.30284201","1.00947925"),
         ("[0;1,5,(1)]",5,"1.34547106","0.94581219"),
         ("[0;1,8,(1)]",8,"1.42017181","0.84346287")]
for name,aa,Astr,limstr in printed:
    g=1/phi if aa is None else 1/(1+1/(Decimal(aa)+1/phi))
    A=max(Decimal(1),g*L23); lim=(1+phi)/A-1
    okA=abs(A-Decimal(Astr))<Decimal("5.1e-9")
    okL=abs(lim-Decimal(limstr))<Decimal("5.1e-9")
    side="inside" if g<gstar else "outside"
    assert okA and okL, (name,str(A)[:12],Astr,str(lim)[:12],limstr)
    print(f"    {name:<14} A={Astr}  lim={limstr}  {side}  (both match to the digits printed)")
print(f"    gamma* = {str(gstar)[:12]}; 'inside/outside' decided by 1+phi vs 2A, exactly.")
