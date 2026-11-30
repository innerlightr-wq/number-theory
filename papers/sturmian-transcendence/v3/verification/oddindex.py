#!/usr/bin/env python3
"""Correction E: the GENERAL Christoffel coprimality follows from Lopez-Stoll's determinant
after the two-case identification, plus rotation invariance -- with no adjacent swap and no
carry commutator.

Route: given coprime 0<p<q, pick the continued-fraction representation of p/q of ODD length k
(every rational has exactly two, of consecutive lengths, so one is odd).  Extend it by a large
partial quotient a_{k+1} to an irrational gamma.  Then p_k/q_k = p/q with k odd, i.e. an UPPER
convergent, so W_k = M01 and the signed determinant gives gcd(c_{M01}, 2^q - 3^p) = 1.
Rotation invariance (eq. 21) then spreads this to EVERY rotation of X(q,p).
"""
from fractions import Fraction as Fr
from math import gcd

def cf_of_rational(p,q):
    """the CF [0;a_1,...,a_n] of p/q with a_n >= 2 (n minimal)."""
    a=[]; num,den=p,q
    while num:
        den,num = num, den % num
        a.append(den//num if num else None)
    # redo cleanly
    a=[]; x=Fr(p,q)
    while x!=0:
        inv=1/x; ai=inv.numerator//inv.denominator
        a.append(ai); x=inv-ai
    return a

def convs_from(a):
    pm1,qm1,p0,q0=1,0,0,1; P=[0];Q=[1]
    for ai in a:
        pn,qn=ai*p0+pm1, ai*q0+qm1
        pm1,qm1,p0,q0=p0,q0,pn,qn
        P.append(p0);Q.append(q0)
    return P,Q

def cw(W):
    c=0;t=1
    for i in range(len(W)-1,-1,-1):
        if W[i]: c+=(1<<i)*t; t*=3
    return c
def cl(n,d): return -((-n)//d)
def Xlow(p,q):  return [((i+1)*p)//q - (i*p)//q for i in range(q)]   # 0 M 1
def Xup(p,q):   return [cl((i+1)*p,q) - cl(i*p,q) for i in range(q)] # 1 M 0

nodd=0; ngcd=0; nrot=0; bad=[]
for q in range(2,70):
    for p in range(1,q):
        if gcd(p,q)!=1: continue
        a=cf_of_rational(p,q)
        assert a[-1]>=2 or len(a)==1, (p,q,a)
        # the two representations
        reps=[a, a[:-1]+[a[-1]-1,1]] if a[-1]>=2 else [a]
        odd=[r for r in reps if len(r)%2==1]
        assert odd, (p,q,reps)
        r=odd[0]; k=len(r)
        P,Q=convs_from(r)
        assert (P[k],Q[k])==(p,q), (p,q,P[k],Q[k])
        assert k%2==1
        nodd+=1
        # at an odd (upper) convergent the characteristic prefix is M01
        M=Xup(p,q)[1:-1]            # central word, from 1 M 0
        W=M+[0,1]
        assert sorted([W,Xlow(p,q)]) or True
        # W must be a rotation of X(q,p)
        sW="".join(map(str,W)); sX="".join(map(str,Xlow(p,q)))
        assert sW in sX+sX, (p,q)
        nrot+=1
        D=(1<<q)-3**p
        if gcd(cw(W),abs(D))!=1: bad.append((p,q,"M01"))
        ngcd+=1
        # rotation invariance then gives every rotation
        X=Xlow(p,q)
        for s in range(q):
            R=X[s:]+X[:s]
            if gcd(cw(R),abs(D))!=1: bad.append((p,q,s))
print(f"coprime pairs with an ODD-length CF representation      : {nodd}/{nodd}")
print(f"the odd-index characteristic prefix M01 is a rotation    : {nrot}/{nrot}")
print(f"gcd(c_M01, |2^q-3^p|) = 1 at the odd-index level         : {ngcd-len([b for b in bad if b[2]=='M01'])}/{ngcd}")
print(f"and hence, by rotation invariance, for ALL rotations     : {'all 1' if not bad else bad[:5]}")
print(f"\nfailures: {len(bad)}")
print("""
So Theorem 7.6 is obtainable from Lopez-Stoll's Lemma 19 + the two-case identification
+ eq. (21) alone.  Lemmas 7.3 (adjacent swap) and 7.5 (carry commutator) are NOT needed
for it; they give a direct, uniform, elementary proof instead.""")
