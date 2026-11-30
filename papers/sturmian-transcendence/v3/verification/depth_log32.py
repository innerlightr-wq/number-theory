#!/usr/bin/env python3
"""The depth law at gamma = log_3 2, in EXACT arithmetic.

Every comparison with gamma reduces to a comparison of exact rationals:
    U*gamma < V   <=>   U log 2 < V log 3   <=>   2^U < 3^V      (U,V any integers)
    floor(j*gamma) = max{ m >= 0 : 3^m <= 2^j }
No floating point, no transcendence estimate, no continued-fraction truncation.
"""
from fractions import Fraction as Fr

TWO, THREE = Fr(2), Fr(3)
def lt_g(U, V):                      # U*gamma < V ?
    return TWO**U < THREE**V

def floor_jg(j):                     # floor(j*log_3 2)
    lo, hi = 0, j
    while lo < hi:
        mid = (lo+hi+1)//2
        if 3**mid <= (1 << j): lo = mid
        else: hi = mid-1
    return lo

def nearest(q):
    """(p, s) with p the nearest integer to q*gamma and s = sign(q*gamma - p)."""
    f = floor_jg(q)
    # is q*gamma - f  <  (f+1) - q*gamma  ?  <=> 2q*gamma < 2f+1
    return (f, +1) if lt_g(2*q, 2*f+1) else (f+1, -1)

def closer(q1, p1, s1, q2, p2, s2):
    """|q1 g - p1| < |q2 g - p2| ?   s_i (q_i g - p_i) > 0."""
    U = s1*q1 - s2*q2; V = s1*p1 - s2*p2
    return lt_g(U, V)                # U g < V

# --- convergents as best-approximation records (certified) ---
QMAX = 1200
P, Q = [0], [1]                       # k=0 : 0/1,  |0*g-0| = 0 is not a record seed
best = None
for q in range(1, QMAX+1):
    p, s = nearest(q)
    if best is None or closer(q, p, s, *best):
        best = (q, p, s); P.append(p); Q.append(q)
print("certified best approximations p_k/q_k to log_3 2:")
print("   " + ", ".join(f"{P[k]}/{Q[k]}" for k in range(len(P))))
for k in range(1, len(P)-1):
    assert abs(P[k+1]*Q[k] - P[k]*Q[k+1]) == 1, (k, P[k],Q[k],P[k+1],Q[k+1])
print("   unimodular at every adjacent pair -> these are the convergents\n")

def phi_w(w):
    c = 0; t = 1
    for i in range(len(w)-1, -1, -1):
        if w[i]: c += (1 << i)*t; t *= 3
    return c
def v2n(n): return (abs(n) & -abs(n)).bit_length()-1

KMAX = len(Q)-2
NEED = Q[KMAX+1]+2
w_true = [floor_jg(j+1)-floor_jg(j) for j in range(1, NEED+1)]    # c_gamma  (j>=1)
w_bug  = [floor_jg(j+1)-floor_jg(j) for j in range(0, NEED)]      # 0 c_gamma (j>=0)
assert w_bug[0] == 0 and w_bug[1:] == w_true[:-1]

def S(idx, w):
    W = w[:Q[idx]]
    return Fr(phi_w(W), (1 << Q[idx]) - 3**sum(W)), sum(W)

print(f"{'k':>3} {'q_k':>6} {'p_k':>6} {'kappa(W_k)':>10} {'predicted':>10}"
      f" {'CORRECT j>=1':>13} {'BUGGY j>=0':>11}")
rows = []
for k in range(2, KMAX):
    St, kt = S(k, w_true); St1, _ = S(k+1, w_true)
    Sb, kb = S(k, w_bug);  Sb1, _ = S(k+1, w_bug)
    dt, db = v2n((St1-St).numerator), v2n((Sb1-Sb).numerator)
    pred = Q[k]+Q[k+1]-2
    rows.append((k, Q[k], P[k], kt, pred, dt, db))
    print(f"{k:>3} {Q[k]:>6} {P[k]:>6} {kt:>10} {pred:>10} {dt:>13} {db:>11}")

print(f"\nkappa(W_k) == p_k at every level (correct indexing): "
      f"{all(r[3]==r[2] for r in rows)}")
print(f"CORRECT indexing: L_k = q_k + q_(k+1) - 2 holds at EVERY level: "
      f"{all(r[4]==r[5] for r in rows)}")
print(f"BUGGY indexing  : holds at {sum(1 for r in rows if r[4]==r[6])}/{len(rows)} levels")
print(f"\npredicted              = {[r[4] for r in rows]}")
print(f"buggy-word depths      = {[r[6] for r in rows]}")
print(f"ERRATA 'measured'      = [4, 3, 26, 19, 148, 84]")
