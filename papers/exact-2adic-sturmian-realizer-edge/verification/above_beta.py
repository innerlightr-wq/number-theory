#!/usr/bin/env python3
"""Objective 3: the exact rational 2-adic exponent for bounded-type slopes ABOVE log_3 2.

Conjecture (U):   mu_2(Phi(c_gamma)) = ice(c_gamma)/A(gamma) = (1 + Lambda)/A(gamma)
                  for every bounded-type irrational gamma in (0,1),  A = max(1, gamma log_2 3).

On (0, log_3 2] this is the proved Theorem A (A = 1).  Above log_3 2 it needs TWO inputs:

  (H)  the shadow-height law   h_k = log_2 H(R_k) = A q_k + O(log q_k)
       -- the upper bound is eq. (10) of the transcendence manuscript; the LOWER bound is
       missing, and is equivalent to gcd(c_{W_k}, 2^{q_k} - 3^{kappa_k}) = 2^{O(log q_k)};

  (J)  the measure lemma in its JOINT-limsup form (Bugeaud-Pejkovic Lemma 2), whose
       threshold is  max(Theta, 1 + limsup_k h_{k+1}/(L_k - h_k)),  smaller than the
       threshold of Lemma 7.2 of the manuscript.

PART 1 measures (H) at seven slopes, exactly.
PART 2 computes, under (H), which (lambda, Lambda, A) collapse to Theta under (J) and
       under the manuscript's own Lemma 7.2.
"""
from fractions import Fraction as Fr
from decimal import Decimal, getcontext
from math import gcd, log2
getcontext().prec = 60

LOG2_3 = Decimal(3).ln() / Decimal(2).ln()
BETA = 1 / LOG2_3

def cf_value(pre, per, depth=400):
    a = list(pre) + (list(per) * (depth // max(1, len(per)) + 1))
    a = a[:depth]
    x = Fr(0)
    for ai in reversed(a):
        x = Fr(1, ai + x)
    return x, a

def convergents(a):
    q = [1, a[0]]
    for i in range(1, len(a)):
        q.append(a[i] * q[-1] + q[-2])
    return q

def char_word(gam, L):
    """c_gamma(j) = floor((j+1)gamma) - floor(j gamma), gamma an exact Fraction."""
    return [int((j + 1) * gam) - int(j * gam) for j in range(L)]

def shadow(W):
    """Phi(W^oo) = c_W / (2^l - 3^k) ; return (num, den, gcd)."""
    l = len(W); k = sum(W)
    c = 0; seen = 0
    for i in range(l):
        if W[i] == 1:
            seen += 1
            c += 3 ** (k - seen) * 2 ** i
    den = 2 ** l - 3 ** k
    g = gcd(c, den) if den else 0
    return -c // g, den // g, g      # Phi = -c/(2^l-3^k) with the paper's sign

SLOPES = [
    ("[0;(1)]      golden",      [], [1]),
    ("[0;(1,1,2)]",              [], [1, 1, 2]),
    ("[0;1,(2)]   sqrt2-1 shift",[1], [2]),
    ("[0;(1,2)]   sqrt3-1",      [], [1, 2]),
    ("[0;(1,3)]",                [], [1, 3]),
    ("[0;1,3,(1)] golden tail",  [1, 3], [1]),
    ("[0;(1,5)]",                [], [1, 5]),
]
print(__doc__)
print(f"  beta = log_3 2 = {BETA:.10f}\n")
print("PART 1  the shadow-height law h_k = A q_k + O(log q_k)\n")
print(f"  {'slope':<26} {'gamma':>10} {'A':>8} {'k':>3} {'q_k':>7} {'h_k':>12}"
      f" {'h_k - A q_k':>12} {'/log2 q_k':>10} {'log2 gcd':>9}")
rows = {}
for name, pre, per in SLOPES:
    gam, a = cf_value(pre, per)
    A = max(Decimal(1), Decimal(gam.numerator) / Decimal(gam.denominator) * LOG2_3)
    q = convergents(a)
    L = 420
    c = char_word(gam, L)
    out = []
    for k in range(3, 12):
        if q[k] > L: break
        W = c[:q[k]]
        num, den, g = shadow(W)
        H = max(abs(num), den)
        h = Decimal(H.bit_length() - 54) + Decimal(H >> max(0, H.bit_length() - 54)).ln() / Decimal(2).ln() if H.bit_length() > 54 else Decimal(H).ln() / Decimal(2).ln()
        dev = h - A * q[k]
        out.append((k, q[k], float(h), float(dev), float(dev / Decimal(q[k]).ln() * Decimal(2).ln()), g.bit_length() - 1))
    rows[name] = (gam, A, out)
    for (k, qk, h, dev, ratio, lg) in out[-3:]:
        print(f"  {name:<26} {float(gam):>10.7f} {float(A):>8.5f} {k:>3} {qk:>7} {h:>12.3f}"
              f" {dev:>12.3f} {ratio:>10.3f} {lg:>9}")

print("""
  The column 'log2 gcd' is floor(log_2 gcd(c_W, 2^l - 3^kappa)): 0 means the shadow
  fraction is already in lowest terms.  At the levels shown it is 0 except for
  [0;(1,5)] at k = 7, where the gcd is 7 and h_k dips 3.18 below A q_k.  See
  scripts/gcd_scan.py for the wider scan, which finds a gcd of 10177 and deviations
  up to 2.18 log_2 q_k.  The data is consistent with (H) and does not prove it.
""")

print("PART 2  under (H), which slopes have a threshold that collapses to Theta\n")
print(f"  {'slope':<26} {'A':>8} {'lambda':>8} {'Lambda':>8} {'Theta':>8}"
      f" {'1+F(lam) (J)':>13} {'Lem 7.2':>9}  verdict")
for name, pre, per in SLOPES:
    gam, a = cf_value(pre, per)
    A = float(max(Decimal(1), Decimal(gam.numerator) / Decimal(gam.denominator) * LOG2_3))
    q = convergents(a)
    ratios = [q[k + 1] / q[k] for k in range(20, 60)]
    lam, Lam = min(ratios), max(ratios)
    Theta = (1 + Lam) / A
    J = 1 + A * lam / (lam - A + 1)
    L72 = 1 + Lam * A / (1 + lam - A)
    v = "Theta (exact value follows from (H)+(J))" if J <= Theta + 1e-12 else "NOT determined"
    print(f"  {name:<26} {A:>8.5f} {lam:>8.5f} {Lam:>8.5f} {Theta:>8.5f}"
          f" {J:>13.5f} {L72:>9.5f}  {v}")
print("""
  F(t) = A t/(t - A + 1);  it is DECREASING in t for A > 1 and CONSTANT = 1 at A = 1,
  so limsup_k h_{k+1}/(L_k - h_k) = F(lambda) under (H).

  Two readings:
  * At A = 1 the joint form gives threshold max(1+Lambda, 2) = 1+Lambda for free,
    since Lambda >= phi > 1.  The lambda > 1 step is needed only if one uses the
    manuscript's own (weaker) Lemma 7.2 -- it is NOT needed with Bugeaud-Pejkovic.
  * Above log_3 2 the collapse is a genuine condition on (lambda, Lambda, A) and
    fails for golden-tail slopes, where Lambda = lambda = phi is too small to beat
    the growth term.  So (H) alone does NOT settle objective 3 for all bounded-type
    slopes above log_3 2; it settles it exactly on the region 1 + F(lambda) <= Theta.
""")
