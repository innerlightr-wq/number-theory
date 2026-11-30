#!/usr/bin/env python3
"""Brief sections 2-3: Lopez-Stoll (2009) INTEGERS 9 #A13 verified from the primary source,
plus the corrected characteristic-word approximants.

Conventions, all from the source (pp. 143-155):
  c_alpha(j)  = floor((j+1)a)-floor(j a),  j >= 1        characteristic word  ("here j != 0")
  0c_alpha    = floors,   j >= 0                          lower mechanical, intercept 0
  1c_alpha    = CEILINGS, j >= 0  = m_alpha               upper mechanical, intercept 0
  m_{p/q}     = upper Christoffel word 1 z 0, length q, height p, z palindromic   [Def 10]
  phi(w)      = sum_i 3^{h-1-i} 2^{d_i}                   [Def 13, Halbeisen-Hungerbuhler]
  phi(uv)     = 3^{h(v)} phi(u) + 2^{l(u)} phi(v)         [(8)]
  Phi(m_{p/q})= phi(m_{p/q})/(2^q - 3^p)                  [Lemma 14]
  g(p/q)      = (1/3) 2^{q-1}/(3^p - 2^q)                 [Def 16]
  (10) even k : P_k = 3 phi(v_k) - 2^{q_k-1},  Q_k = 3(3^{p_k}-2^{q_k})
       odd  k : P_k =   phi(v_k),              Q_k =   3^{p_k}-2^{q_k}
  R_k := -P_k/Q_k  -> Phi(m_alpha) = Phi(1c_alpha)        [Lemma 17]
"""
from fractions import Fraction as Fr
from math import gcd
from certified import certified_floor_factory, convergents, cf_digits

def phi(w):
    c = 0; t = 1
    for i in range(len(w)-1, -1, -1):
        if w[i]: c += (1 << i)*t; t *= 3
    return c

def v2int(n):
    return (abs(n) & -abs(n)).bit_length() - 1

def cl(n, d): return -((-n)//d)                      # ceil(n/d)
def mword(p, q): return [cl((j+1)*p, q) - cl(j*p, q) for j in range(q)]

SLOPES = [("[0;(1)]", [], [1]), ("[0;(1,4,2)]", [], [1,4,2]), ("[0;(1,2)]", [], [1,2]),
          ("[0;2,(1,1,3)]", [2], [1,1,3]), ("[0;(1,5)]", [], [1,5]),
          ("[0;1,3,(1)]", [1,3], [1]), ("[0;(2,3,5,7)]", [], [2,3,5,7]),
          ("[0;(1,1,4)]", [], [1,1,4]), ("[0;(7)]", [], [7])]
QCAP = 1500
tot = dict.fromkeys(("L10","L19","cop","L21","mono","rot","S","wall","det","detexact"), 0)

for name, pre, per in SLOPES:
    a = cf_digits(pre, per, 80)
    p, q = convergents(a)
    K = max(k for k in range(len(q)) if q[k] <= QCAP)
    fl, _ = certified_floor_factory(pre, per)
    cchar = [fl(j+1) - fl(j) for j in range(1, q[K] + 2)]

    V, Pk, Qk = [], [], []
    for k in range(K+1):
        v = [0] if k == 0 else ([1] + [0]*(a[0]-1) if k == 1 else mword(p[k], q[k]))
        assert len(v) == q[k] and sum(v) == p[k], (name, k)
        if k >= 2:
            assert v[0] == 1 and v[-1] == 0 and v[1:-1] == v[1:-1][::-1], (name,k)  # 1 z 0
        V.append(v); f = phi(v)
        if k % 2 == 0: Pk.append(3*f - (1 << (q[k]-1))); Qk.append(3*(3**p[k] - (1 << q[k])))
        else:          Pk.append(f);                     Qk.append(3**p[k] - (1 << q[k]))

    # (10) + Lemma 14 + Def 16 :  R_k = Phi(v_k) + [g(p_k/q_k) if k even]
    for k in range(1, K+1):
        rhs = Fr(phi(V[k]), (1 << q[k]) - 3**p[k])
        if k % 2 == 0: rhs += Fr(1,3) * Fr(1 << (q[k]-1), 3**p[k] - (1 << q[k]))
        assert Fr(-Pk[k], Qk[k]) == rhs, (name, k); tot["L10"] += 1

    for k in range(K):
        D = Pk[k+1]*Qk[k] - Pk[k]*Qk[k+1]
        assert D == (-1)**(k+1) * (1 << (q[k+1]+q[k]-1)), (name,k);  tot["L19"] += 1   # Lemma 19
        assert Qk[k] % 2 == 1 and gcd(Pk[k], Qk[k]) == 1, (name,k);  tot["cop"] += 1   # coprime
        # Lemma 21 as a corollary: v2(R_{k+1}-R_k) = q_k+q_{k+1}-1
        assert v2int((Fr(-Pk[k+1],Qk[k+1]) - Fr(-Pk[k],Qk[k])).numerator) == q[k]+q[k+1]-1
        tot["L21"] += 1
        if k: assert q[k]+q[k+1] > q[k-1]+q[k], (name,k);            tot["mono"] += 1

    for k in range(2, K+1):
        W = cchar[:q[k]]
        assert sum(W) == p[k], (name,k)
        sW = "".join(map(str,W)); sv = "".join(map(str,V[k]))
        assert sW in sv+sv, (name,k);                                tot["rot"] += 1
        S = Fr(phi(W), (1 << q[k]) - 3**p[k])
        assert S.denominator == abs((1 << q[k]) - 3**p[k]), (name,k); tot["wall"] += 1
        assert S == (3*Fr(-Pk[k], Qk[k]) + 1)/2, (name,k,S);          tot["S"] += 1

    print(f"\n{name}:  levels k=2..{K}, q_K={q[K]}", flush=True)
    for k in range(2, K):
        Sk  = Fr(phi(cchar[:q[k]]),   (1 << q[k])   - 3**p[k])
        Sk1 = Fr(phi(cchar[:q[k+1]]), (1 << q[k+1]) - 3**p[k+1])
        Dn  = Sk1.numerator*Sk.denominator - Sk.numerator*Sk1.denominator
        e, pred = v2int(Dn), q[k]+q[k+1]-2
        exact = abs(Dn) == (1 << pred)
        assert e == pred, (name,k,e,pred);  tot["det"] += 1
        tot["detexact"] += exact
        if k <= 5 or k == K-1:
            print(f"   k={k:>2} q_k={q[k]:>5} q_k+1={q[k+1]:>5}  v2(det)={e:>5}"
                  f"  q_k+q_k+1-2={pred:>5}  |det|=2^e exactly: {exact}", flush=True)

print(f"""
=== totals (certified integer / exact-rational arithmetic throughout) ===
(10)+Lemma 14+Def 16 consistency of P_k,Q_k : {tot['L10']:>5}  exact
Lemma 19  P_k+1 Q_k - P_k Q_k+1 = (-1)^k+1 2^(q_k+q_k+1-1) : {tot['L19']:>5}  exact
Q_k odd and gcd(P_k,Q_k)=1 (NOT stated in LS)              : {tot['cop']:>5}  exact
Lemma 21  v2(R_k+1 - R_k) = q_k+q_k+1-1                    : {tot['L21']:>5}  exact
q_k+q_k+1 strictly increasing (gives Lemma 21 from Lemma 20): {tot['mono']:>5}  exact
W_k (j>=1 prefix, length q_k) is a rotation of m_(p_k/q_k)  : {tot['rot']:>5}  exact
S_k = Phi(W_k^oo) has reduced denominator |2^q_k - 3^p_k|   : {tot['wall']:>5}  exact
S_k = (3 R_k + 1)/2                                        : {tot['S']:>5}  exact
v2(adjacent determinant of S_k) = q_k+q_k+1-2              : {tot['det']:>5}  exact
   of which |det| = 2^(q_k+q_k+1-2) EXACTLY                : {tot['detexact']:>5}
""")
