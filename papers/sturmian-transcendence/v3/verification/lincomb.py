#!/usr/bin/env python3
"""Issue 5 of the Hexagon v2 audit (Remark 5.2): can a linear combination of two
consecutive Hensel truncations cross the Ridout threshold?

Xi = Phi(1c_beta) = -(1/3) sum_{i>=0} 3^{-i} 2^{S_i},  S_i = floor(i log_2 3).
Truncation Xi_N = P_N/Q_N with P_N = -C_N, Q_N = 3^N, C_N = sum_{i<N} 3^{N-1-i} 2^{S_i}.
Lattice vectors (p,q) = u(P_N,Q_N) + v(P_{N+1},Q_{N+1}); exponent = v2(q Xi - p)/log2 H(p/q).
Crossing the threshold means exponent > 2.
All arithmetic exact: S_i via 3^i vs 2^j comparison, 2-adic valuations on exact Fractions.
"""
from fractions import Fraction as Fr
from math import gcd, log2

def S(i):                      # floor(i*log_2 3) = max{ j : 2^j <= 3^i }
    lo, hi = 0, 2*i+2
    while lo < hi:
        mid = (lo+hi+1)//2
        if (1 << mid) <= 3**i: lo = mid
        else: hi = mid-1
    return lo

NMAX = 46
Sv = [S(i) for i in range(NMAX+4)]
C = [0]*(NMAX+3)
for N in range(1, NMAX+3):
    C[N] = 3*C[N-1] + (1 << Sv[N-1])      # C_{N+1} = 3C_N + 2^{S_N}
P = [-C[N] for N in range(NMAX+3)]
Q = [3**N for N in range(NMAX+3)]
assert all(C[N] % 3 != 0 for N in range(1, NMAX+3))        # already reduced
for N in range(1, NMAX+2):                                  # Proposition 5.1
    assert P[N]*Q[N+1] - P[N+1]*Q[N] == 3**N * (1 << Sv[N]), N
print(f"Proposition 5.1 verified exactly for N = 1..{NMAX+1}")

# Xi to high 2-adic precision: Xi = -(1/3) sum_{i<I} 3^{-i} 2^{S_i} + (tail, v2 >= S_I)
I = NMAX+3
Xi = Fr(-1,3) * sum(Fr((1 << Sv[i]), 3**i) for i in range(I))
PREC = Sv[I-1]                       # Xi is correct 2-adically to this valuation
def v2(x):
    if x == 0: return 10**9
    n, d = x.numerator, x.denominator
    assert d % 3 == 0 or d % 2 == 1
    assert d % 2 == 1
    e = 0
    while n % 2 == 0: n //= 2; e += 1
    return e
for N in range(1, NMAX):
    assert v2(Xi - Fr(P[N], Q[N])) == Sv[N], (N, v2(Xi-Fr(P[N],Q[N])), Sv[N])
print(f"depth of the N-th truncation = S_N exactly, N = 1..{NMAX-1}\n")

B = 24
best = (0, None); best_tr = (0, None)
for N in range(8, NMAX-1):
    EN  = Q[N]*Xi   - P[N]
    EN1 = Q[N+1]*Xi - P[N+1]
    # the truncation itself
    h = log2(max(abs(P[N]), Q[N])); th = Sv[N]/h
    if th > best_tr[0]: best_tr = (th, N)
    for u in range(-B, B+1):
        for v in range(-B, B+1):
            if u == 0 and v == 0: continue
            q = u*Q[N] + v*Q[N+1]
            if q == 0: continue
            p = u*P[N] + v*P[N+1]
            g = gcd(abs(p), abs(q)) or 1
            p, q = p//g, q//g
            if q % 2 == 0: continue            # need odd denominator
            if q < 0: p, q = -p, -q
            d = u*EN + v*EN1
            if d == 0: continue                # p/q = Xi exactly: impossible, Xi irrational
            val = v2(d) - v2(Fr(q))            # v2(q Xi - p) ; q odd so = v2(d/g) ... recompute
            dd = Fr(q)*Xi - p
            if dd == 0: continue
            vv = v2(dd)
            if vv >= PREC - 4: continue        # beyond certified precision
            Hh = max(abs(p), q)
            if Hh < 4: continue
            th = vv/log2(Hh)
            if th > best[0]: best = (th, (N, u, v, vv, Hh))
print(f"best exponent from a single truncation      : {best_tr[0]:.6f}  (N={best_tr[1]})")
print(f"best exponent over |u|,|v| <= {B} lattice combos: {best[0]:.6f}  at {best[1]}")
print(f"\nRidout threshold to cross: exponent > 2.")
print(f"Crossed: {best[0] > 2}")
