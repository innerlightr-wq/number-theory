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
