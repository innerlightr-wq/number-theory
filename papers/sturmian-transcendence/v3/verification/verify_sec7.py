#!/usr/bin/env python3
"""Independent verification of Lemmas 7.3, 7.4, 7.5 and Theorem 7.6 (both alphabets)."""
from math import gcd

def X(q, p):
    """Lower Christoffel word, paper's convention: w_i = floor((i+1)p/q)-floor(ip/q), i=0..q-1."""
    return [((i+1)*p)//q - (i*p)//q for i in range(q)]

def farey(q, p):
    """(q-,p-),(q+,p+) with p q- - q p- = 1, p+ q - p q+ = 1, q-+q+=q, p-+p+=p."""
    # q- = p^{-1} mod q  (in 1..q-1 for q>1)
    if q == 1: return (0,0),(1,1)
    qm = pow(p, -1, q)
    pm = (p*qm - 1)//q
    return (qm, pm), (q-qm, p-pm)

def cw(W):
    c = 0; t = 1
    for i in range(len(W)-1, -1, -1):
        if W[i]:
            c += (1 << i)*t; t *= 3
    return c

def CD(D):
    """C(D) = sum_i 3^{L-i} 2^{d_1+..+d_{i-1}}, 1-indexed."""
    L = len(D); s = 0; C = 0
    for i, d in enumerate(D, start=1):
        C += 3**(L-i) * (1 << s)
        s += d
    return C

bad = []
nL3 = nL5 = nT6 = nT6v = nL4 = 0
for q in range(2, 160):
    for p in range(1, q):
        if gcd(p, q) != 1: continue
        W = X(q, p); kap = sum(W)
        assert kap == p
        (qm, pm), (qp, pp) = farey(q, p)
        assert p*qm - q*pm == 1 and pp*q - p*qp == 1 and qm+qp == q and pm+pp == p

        # --- Lemma 7.3 ---
        VU = W[qm:] + W[:qm]
        U, V = W[:qm], W[qm:]
        assert VU == V + U
        # S_j(VU) = floor((jp+1)/q) for 0<=j<=q
        Sv = 0
        for j in range(q+1):
            assert Sv == (j*p+1)//q, (q,p,j,Sv)
            if j < q: Sv += VU[j]
        # differ in exactly two adjacent letters at qp-1, qp ; X reads 01, VU reads 10
        diff = [i for i in range(q) if W[i] != VU[i]]
        assert diff == sorted({qp-1, qp}) or (qp-1 < 0), (q,p,diff,qp)
        assert W[qp-1] == 0 and W[qp] == 1 and VU[qp-1] == 1 and VU[qp] == 0, (q,p)
        assert (qp-1)*p//q == pp-1, (q,p)
        assert sum(W[qp+1:]) == pm, (q,p,sum(W[qp+1:]),pm)
        nL3 += 1

        # --- Lemma 7.5 ---
        assert cw(U+V) - cw(V+U) == (1 << (qp-1)) * 3**pm, (q,p)
        nL5 += 1

        # --- Lemma 7.4 (21), every factorisation ---
        for a in range(q+1):
            A, B = W[:a], W[a:]
            lhs = (1 << len(A))*cw(B+A) - 3**sum(A)*cw(A+B)
            assert lhs == ((1 << q) - 3**kap)*cw(A), (q,p,a)
            nL4 += 1

        # --- Theorem 7.6, parity, all rotations ---
        wall = (1 << q) - 3**p
        for r in range(q):
            R = W[r:] + W[:r]
            assert gcd(cw(R), abs(wall)) == 1, (q,p,r)
            nT6 += 1

        # --- Theorem 7.6, valuation alphabet: D = W with 0->1,1->2, L=q, S=q+p ---
        D = [x+1 for x in W]
        L, S = q, q+p
        assert q < S < 2*q
        wv = (1 << S) - 3**L
        Dv = D[qm:] + D[:qm]
        Uv, Vv = D[:qm], D[qm:]
        # dictionary: q- = L(U) = qm ; p+ = S(V)
        SV = sum(Vv); LU = len(Uv)
        assert CD(Uv+Vv) - CD(Vv+Uv) == -(1 << (SV-1))*3**(LU-1), (q,p,
                 CD(Uv+Vv)-CD(Vv+Uv), -(1 << (SV-1))*3**(LU-1))
        for r in range(L):
            Rv = D[r:] + D[:r]
            assert gcd(CD(Rv), abs(wv)) == 1, (q,p,r)
            nT6v += 1

print(f"Lemma 7.3 (adjacent swap)        : {nL3:>8} (q,p) pairs, all identities hold")
print(f"Lemma 7.4 eq.(21), all splits    : {nL4:>8} checks, all exact")
print(f"Lemma 7.5 (carry commutator)     : {nL5:>8} pairs, exact")
print(f"Theorem 7.6 parity, rotations    : {nT6:>8} rotations, gcd = 1 throughout")
print(f"Theorem 7.6 valuation, rotations : {nT6v:>8} rotations, gcd = 1 throughout")
print(f"valuation commutator -2^(S(V)-1) 3^(L(U)-1) : exact on all {nL5} pairs")
print(f"\nTOTAL checks: {nL3+nL4+nL5+nT6+nT6v}")
