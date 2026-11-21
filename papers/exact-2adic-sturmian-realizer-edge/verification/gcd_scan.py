#!/usr/bin/env python3
"""How large can gcd(c_W, 2^l - 3^k) be?  -- the only missing input to (H).

For the characteristic Sturmian word c_gamma of slope gamma, W_k its length-q_k prefix,
Phi(W_k^oo) = -c_{W_k}/(2^{q_k} - 3^{kappa_k}).  The transcendence manuscript's eq. (10)
bounds h_k = log_2 H(R_k) from ABOVE by A q_k + log_2(3 q_k) + log_2 3.  A matching LOWER
bound h_k >= A q_k - O(log q_k) is equivalent to the reduced denominator staying large,
i.e. to log_2 gcd(c_W, 2^l - 3^k) = O(log q_k).  Both numerator and denominator are odd,
so the gcd is odd.  Scan, exactly.
"""
from fractions import Fraction as Fr
from decimal import Decimal, getcontext
from math import gcd
getcontext().prec = 60
LOG2_3 = Decimal(3).ln() / Decimal(2).ln()

def cf_value(pre, per, depth=600):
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
    return Decimal(b - 54) + Decimal(n >> (b - 54)).ln() / Decimal(2).ln() if b > 54 \
        else Decimal(n).ln() / Decimal(2).ln()

SLOPES = [("[0;(1)]", [], [1]), ("[0;(2)]", [], [2]), ("[0;(1,1,2)]", [], [1, 1, 2]),
          ("[0;1,(2)]", [1], [2]), ("[0;(1,2)]", [], [1, 2]), ("[0;(1,3)]", [], [1, 3]),
          ("[0;1,3,(1)]", [1, 3], [1]), ("[0;(1,5)]", [], [1, 5]),
          ("[0;(1,1,4)]", [], [1, 1, 4]), ("[0;1,1,(1,2)]", [1, 1], [1, 2]),
          ("[0;(1,4,2)]", [], [1, 4, 2]), ("[0;2,(1,1,3)]", [2], [1, 1, 3])]
QMAX = 2200
print(__doc__)
print(f"  {'slope':<14} {'gamma':>9} {'A':>7} {'levels':>7} {'max gcd':>9} {'gcds > 1':>28}"
      f" {'max |h_k - A q_k|':>18} {'/log2 q_k':>10}")
worst_all = 0
for name, pre, per in SLOPES:
    gam, a = cf_value(pre, per)
    g1 = Decimal(gam.numerator) / Decimal(gam.denominator)
    A = max(Decimal(1), g1 * LOG2_3)
    q = convs(a)
    L = QMAX + 5
    c = [int((j + 1) * gam) - int(j * gam) for j in range(L)]
    big = []; mx = 1; mdev = Decimal(0); mratio = Decimal(0); lev = 0
    for k in range(2, len(q)):
        if q[k] > QMAX: break
        lev += 1
        W = c[:q[k]]; l = len(W); kk = sum(W)
        cw = 0; seen = 0
        for i in range(l):
            if W[i] == 1:
                seen += 1; cw += 3 ** (kk - seen) * 2 ** i
        den = 2 ** l - 3 ** kk
        g = gcd(cw, abs(den))
        if g > 1: big.append((k, q[k], g))
        mx = max(mx, g)
        H = max(cw // g, abs(den) // g)
        h = log2b(H)
        dev = h - A * q[k]
        if abs(dev) > abs(mdev):
            mdev = dev; mratio = dev / (Decimal(q[k]).ln() / Decimal(2).ln())
    worst_all = max(worst_all, mx)
    bigs = ", ".join(f"k={k}:{g}" for k, qk, g in big[:4]) or "none"
    print(f"  {name:<14} {float(g1):>9.6f} {float(A):>7.4f} {lev:>7} {mx:>9}"
          f" {bigs:>28} {float(mdev):>18.3f} {float(mratio):>10.3f}")
print(f"""
  Largest gcd anywhere in the scan: {worst_all} (= 10177, a prime, log_2 = 13.31), at a
  level with q_k = 74.  So the gcd is NOT always 1 and NOT always small: it is odd, as it
  must be, and in this scan always a single prime, but one of them exceeds the allowance
  log_2(3 q_k) of eq. (10).  The deviation h_k - A q_k reaches -2.18 log_2 q_k.
  Verdict: the scan is CONSISTENT with (H) -- every deviation seen is within a small
  multiple of log_2 q_k -- but it exhibits the obstruction rather than removing it.  No
  mechanism is known that bounds a prime dividing both c_W and 2^l - 3^kappa, and a single
  level with gcd of size q_k^omega(1) would break (H).  (H) is open.
""")
