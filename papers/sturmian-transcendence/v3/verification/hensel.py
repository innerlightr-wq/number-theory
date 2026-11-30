#!/usr/bin/env python3
"""Issue 6: factor complexity of the 2-adic Hensel digits of Phi(c_beta), beta = log_3 2.

Phi(c_beta) agrees 2-adically with S_k = Phi(W_k^oo) = c_{W_k}/(2^{q_k}-3^{p_k}) to
valuation L_k = q_k + q_{k+1} - 2 (proved in section 3(iv)), so the first L_k Hensel
digits of Phi(c_beta) are exactly those of S_k.  All arithmetic exact.
"""
from math import gcd

def floor_jg(j):
    lo, hi = 0, j
    while lo < hi:
        mid = (lo+hi+1)//2
        if 3**mid <= (1 << j): lo = mid
        else: hi = mid-1
    return lo

# certified convergents of log_3 2 by best-approximation records
def lt_g(U, V):
    from fractions import Fraction as Fr
    return Fr(2)**U < Fr(3)**V
def nearest(q):
    f = floor_jg(q)
    return (f, +1) if lt_g(2*q, 2*f+1) else (f+1, -1)
def closer(q1,p1,s1,q2,p2,s2):
    return lt_g(s1*q1-s2*q2, s1*p1-s2*p2)
P, Q = [0], [1]; best=None
for q in range(1, 40000):
    p,s = nearest(q)
    if best is None or closer(q,p,s,*best):
        best=(q,p,s); P.append(p); Q.append(q)
print("convergents q_k:", Q)
for k in range(1,len(P)-1): assert abs(P[k+1]*Q[k]-P[k]*Q[k+1])==1, k
K = len(Q)-2
qk, pk = Q[K], P[K]
L = qk + Q[K+1] - 2
print(f"using level k={K}: q_k={qk}, p_k={pk}, certified digit depth L_k = {L}\n")

w = [floor_jg(j+1)-floor_jg(j) for j in range(1, qk+1)]
assert sum(w) == pk
c = 0; t = 1
for i in range(len(w)-1,-1,-1):
    if w[i]: c += (1 << i)*t; t *= 3
wall = (1 << qk) - 3**pk
assert gcd(c, abs(wall)) == 1                    # Theorem 7.6
M = L                                            # certified digits
x = (c * pow(wall % (1 << M), -1, 1 << M)) % (1 << M)
bits = [(x >> i) & 1 for i in range(M)]
print(f"first 40 Hensel digits of Phi(c_beta): {''.join(map(str,bits[:40]))}")

from math import exp
print(f"{'n':>3} {'distinct':>9} {'2^n':>7} {'missing':>8} {'expected missing':>17}"
      f" {'full?':>6} {'c_beta':>7}")
s = "".join(map(str, bits))
for n in range(1, 19):
    if n + 2**n > M - 2: break
    W = len(s)-n+1
    fac = len({s[i:i+n] for i in range(W)})
    exp_missing = 2**n * exp(-W/2**n)
    print(f"{n:>3} {fac:>9} {2**n:>7} {2**n-fac:>8} {exp_missing:>17.1f}"
          f" {str(fac==2**n):>6} {n+1:>7}")
print(f"\n(digits available: {M}; a length-n census needs about n + 2^n digits to be"
      f" able to see all 2^n factors)")
