#!/usr/bin/env python3
"""Exact finite check of the spectral gap

    Lambda := limsup_k q_{k+1}/q_k  in  {phi} u [7/3, infinity]

for the convergent denominators of an irrational gamma = [0;a_1,a_2,...].

Proof being checked: q_{k+1}/q_k = a_{k+1} + q_{k-1}/q_k.
  * if a_{k+1} >= 2 for infinitely many k, then along those k the ratio is
    > 2 strictly (q_{k-1}/q_k > 0), so Lambda > 2;
  * otherwise a_k = 1 for all large k and q_{k+1}/q_k -> phi, so Lambda = phi.
Strengthened: with the digits bounded by M, q_{k-1}/q_k >= 1/(a_k+1), so a tail
digit 2 forces a ratio >= 2 + 1/3 when the tail digits are at most 2, while a tail
digit >= 3 forces a ratio >= 3.  Hence no value of Lambda lies in (phi, 7/3), and
mu_2 = 1 + Lambda omits the interval (phi^2, 10/3).

The finite check below enumerates every digit word in {1,2,3}^L and verifies,
with exact Fraction arithmetic, that
  (a) the identity q_{k+1}/q_k = a_{k+1} + q_{k-1}/q_k holds at every index;
  (b) if some TAIL digit a_j >= 2 (j >= 3) then some ratio is >= 7/3, which is
      the strengthened gap: q_{k-1}/q_k >= 1/(a_k + 1), so a 2 in the tail gives
      a ratio >= 2 + 1/3 when the tail digits are <= 2, and a digit >= 3 gives a
      ratio >= 3 outright;
  (c) if every tail digit is 1 then every tail ratio is < 2 and the last one is
      within 1e-2 of phi -- whatever the head digits are.
"""
from fractions import Fraction as Fr
from itertools import product
from decimal import Decimal, getcontext
getcontext().prec = 40

L = 10
phi2 = (1 + Decimal(5).sqrt()) / 2
checks = 0
fails = []

def denoms(a):
    q = [1, a[0]]
    for i in range(1, len(a)):
        q.append(a[i] * q[-1] + q[-2])
    return q            # q[0]=q_0=1, q[1]=q_1=a_1, ...

for word in product([1, 2, 3], repeat=L):
    q = denoms(word)
    ratios = [Fr(q[k + 1], q[k]) for k in range(len(q) - 1)]
    # (a) the three-term identity
    for k in range(1, len(q) - 1):
        lhs = Fr(q[k + 1], q[k])
        rhs = word[k] + Fr(q[k - 1], q[k])
        checks += 1
        if lhs != rhs:
            fails.append(("identity", word, k))
    # (b)/(c) the gap
    big = [j for j in range(2, L) if word[j] >= 2]
    tail = [Fr(q[k + 1], q[k]) for k in range(4, len(q) - 1)]
    checks += 1
    if big:
        if not max(ratios) > 2:
            fails.append(("gap", word, float(max(ratios))))
        checks += 1
        if not max(ratios) >= Fr(7, 3):
            fails.append(("gap73", word, float(max(ratios))))
        checks += 1
        if any(word[j] >= 3 for j in range(2, L)) and not max(ratios) >= 3:
            fails.append(("gap3", word, float(max(ratios))))
    else:
        last = Decimal(tail[-1].numerator) / Decimal(tail[-1].denominator)
        if not (all(r < 2 for r in tail) and abs(last - phi2) < Decimal("1e-2")):
            fails.append(("onetail", word, float(tail[-1])))

# (c) sharpened: the all-ones word, ratios increase strictly to phi from below/above
ones = tuple([1] * 24)
q = denoms(ones)
rs = [Fr(q[k + 1], q[k]) for k in range(len(q) - 1)]
for k in range(2, len(rs)):
    checks += 1
    if not abs(Decimal(rs[k].numerator) / Decimal(rs[k].denominator) - phi2) \
           < abs(Decimal(rs[k - 2].numerator) / Decimal(rs[k - 2].denominator) - phi2):
        fails.append(("phi-conv", k))
checks += 1
last = Decimal(rs[-1].numerator) / Decimal(rs[-1].denominator)
if not abs(last - phi2) < Decimal("1e-9"):
    fails.append(("phi-limit", float(last)))

print(__doc__)
print(f"enumerated {3**L} digit words of length {L} in {{1,2,3}}")
print(f"phi = {phi2}")
print(f"all-ones ratio at k=23: {last}")
if fails:
    print(f"FAILURES: {fails[:10]}")
    raise SystemExit(1)
print(f"{checks}/{checks} exact checks passed")
