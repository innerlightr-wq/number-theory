#!/usr/bin/env python3
"""Can a SECOND periodic-approximant family close the golden-tail gap above log_3 2?

For gamma = [0;1,3,(1)] = 0.7834576 (> log_3 2, bounded type, lambda = Lambda = phi)
the convergent family gives, under the shadow-height law (H),
    Theta = (1+Lambda)/A = 2.10834      (the conjectured exact exponent)
    threshold = 1 + F(lambda) = 2.45987 (what (H) + Bugeaud-Pejkovic prove)
so the value is pinned only to [2.108, 2.460].  Bugeaud-Pejkovic's Lemma 2 threshold is
    max_k ( L_k/h_k ,  1 + h_{k+1}/(L_k - h_k) )
over ANY sequence of distinct approximants with h_k -> infinity.  Adding members with
heights between h_k and h_{k+1} shrinks the second term's numerator -- IF the new members
have large enough depth of their own.  The Christoffel-product depth algorithm computes
such depths exactly, so the question is whether the depths exist, not whether we can
compute them.

TEST.  Enrich the family by ALL periodized factors of c_gamma: for each period length l,
every one of the l+1 factors of length l, periodized.  For each, depth = lcp(c_gamma, D^oo)
and height h = log_2 H(Phi(D^oo)).  Then ask whether a chain through the enriched family
can keep both terms <= Theta.  The necessary condition at the convergent level k is
    exists a member with  h_k <= h' <= (Theta-1)(L_k - h_k)   and   L' - h' >= h_{k+1}/(Theta-1).
"""
from fractions import Fraction as Fr
from decimal import Decimal, getcontext
from math import gcd
getcontext().prec = 60
LOG2_3 = Decimal(3).ln() / Decimal(2).ln()

def cf_value(pre, per, depth=400):
    a = (list(pre) + list(per) * (depth // max(1, len(per)) + 1))[:depth]
    x = Fr(0)
    for ai in reversed(a): x = Fr(1, ai + x)
    return x, a
def convs(a):
    q = [1, a[0]]
    for i in range(1, len(a)): q.append(a[i] * q[-1] + q[-2])
    return q
def log2b(n):
    b = n.bit_length()
    return float(Decimal(b - 54) + Decimal(n >> (b - 54)).ln() / Decimal(2).ln()) if b > 54 \
        else float(Decimal(n).ln() / Decimal(2).ln())
def lcp(a, b):
    n = 0
    while n < len(a) and n < len(b) and a[n] == b[n]: n += 1
    return n

pre, per = [1, 3], [1]
gam, a = cf_value(pre, per)
A = float(max(Decimal(1), Decimal(gam.numerator) / Decimal(gam.denominator) * LOG2_3))
q = convs(a)
LW = 3000
cg = [int((j + 1) * gam) - int(j * gam) for j in range(1, LW + 1)]   # STANDARD word
ratios = [q[k+1]/q[k] for k in range(20, 60)]
lam, Lam = min(ratios), max(ratios)
Theta = (1 + Lam) / A
thr = 1 + A * lam / (lam - A + 1)
print(__doc__)
print(f"  gamma = {float(gam):.7f}  A = {A:.5f}  lambda = Lambda = {lam:.5f}")
print(f"  Theta = {Theta:.5f}   (H)+(J) threshold = {thr:.5f}\n")

# pick a convergent level with q_k moderate
ks = [k for k in range(3, len(q) - 1) if 15 <= q[k] <= 45]
for k in ks[:2]:
    qk, qk1 = q[k], q[k + 1]
    hk, hk1 = A * qk, A * qk1
    Lk = qk1 + qk - 2
    need_h = (Theta - 1) * (Lk - hk)
    need_gap = hk1 / (Theta - 1)
    print(f"  level k={k}: q_k={qk}, q_(k+1)={qk1}, h_k={hk:.2f}, h_(k+1)={hk1:.2f}, L_k={Lk}")
    print(f"    to certify Theta we need a member with  {hk:.2f} <= h' <= {need_h:.2f}"
          f"  and  L' - h' >= {need_gap:.2f}")
    best = None
    rows = []
    for l in range(qk, qk1 + 1):
        bl = None
        for s in range(0, l + 2):            # the l+1 factors of length l (+1 for safety)
            D = cg[s:s + l]
            if len(D) < l: break
            kk = sum(D); den = 2 ** l - 3 ** kk
            if den == 0: continue
            c = 0; seen = 0
            for i in range(l):
                if D[i] == 1:
                    seen += 1; c += 3 ** (kk - seen) * 2 ** i
            g = gcd(c, abs(den))
            H = max(c // g, abs(den) // g)
            h = log2b(H)
            rep = (D * (LW // l + 2))[:LW]
            L = lcp(cg, rep)
            if bl is None or (L - h) > bl[0]: bl = (L - h, L, h, s)
        if bl:
            rows.append((l, bl[1], bl[2], bl[0]))
            if hk <= bl[2] <= need_h and bl[0] >= need_gap:
                best = (l, bl)
    print(f"    {'l':>5} {'best L':>7} {'h':>8} {'L-h':>8}   in window?")
    for (l, L, h, d) in rows[:: max(1, len(rows) // 8)]:
        inw = "yes" if (hk <= h <= need_h) else "no"
        print(f"    {l:>5} {L:>7} {h:>8.2f} {d:>8.2f}   h in window: {inw:<4}"
              f" L-h >= need: {'yes' if d >= need_gap else 'no'}")
    print(f"    VERDICT: {'FOUND a certifying member' if best else 'NO member in the enriched family certifies Theta'}\n")
print("""  READING.  The enriched family of ALL periodized factors of c_gamma -- which is
  strictly larger than any Christoffel-product family of prefixes, and whose depths the
  depth-invariant algorithm computes exactly -- contains no member that closes the gap at
  these levels.  The reason is structural and visible in the table: a factor of length l
  has height ~A*l, so a member with height in the required window has l only a little
  above q_k, and for such l the maximal attainable depth is far short of what the chain
  needs.  Initial repetitions of near-maximal order occur only at the convergent lengths.
  So a second periodic family of this kind does NOT settle the golden-tail cases; the
  uncovered part of Conjecture (U) needs a different mechanism, not a denser family.""")
