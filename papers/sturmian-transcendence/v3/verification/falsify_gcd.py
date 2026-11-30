#!/usr/bin/env python3
"""FALSIFICATION ATTEMPT against  gcd(c_w, |2^|w| - 3^{|w|_1}|) = 1.

Part A: characteristic-word prefixes at convergent lengths, certified brackets,
        far beyond the published QMAX=2200, including unbounded-type slopes.
Part B: EVERY rotation of EVERY Christoffel word of slope p/q, gcd(p,q)=1, q <= QB.
        (Theorem B's claimed scope.)
Part C: adversarial search -- words chosen to make 2^l - 3^k small (near-walls).
"""
from certified import certified_floor_factory, convergents, cf_digits
from math import gcd
import sys

def cnum(W):
    """c(w) = sum_{i: w_i=1} 2^i 3^{#ones strictly after i}, by descending Horner."""
    c = 0; t = 1
    for i in range(len(W)-1, -1, -1):
        if W[i]:
            c += (1 << i) * t
            t *= 3
    return c

def g_of(W):
    k = sum(W)
    return gcd(cnum(W), abs((1 << len(W)) - 3**k)), k

# ---------------- Part A ----------------
SLOPES = [
    ("[0;(1)]", [], [1]), ("[0;(2)]", [], [2]), ("[0;(1,1,2)]", [], [1,1,2]),
    ("[0;1,(2)]", [1], [2]), ("[0;(1,2)]", [], [1,2]), ("[0;(1,3)]", [], [1,3]),
    ("[0;1,3,(1)]", [1,3], [1]), ("[0;(1,5)]", [], [1,5]),
    ("[0;(1,1,4)]", [], [1,1,4]), ("[0;1,1,(1,2)]", [1,1], [1,2]),
    ("[0;(1,4,2)]", [], [1,4,2]), ("[0;2,(1,1,3)]", [2], [1,1,3]),
    # new: large partial quotients, unbounded type, log_3 2-ish slopes
    ("[0;(1,9)]", [], [1,9]), ("[0;(7)]", [], [7]), ("[0;(1,1,1,13)]", [], [1,1,1,13]),
    ("[0;(2,3,5,7)]", [], [2,3,5,7]), ("[0;1,2,3,4,5,6,7,8,9,10,(1)]",
                                        [1,2,3,4,5,6,7,8,9,10], [1]),
    ("[0;(1,1,1,1,20)]", [], [1,1,1,1,20]), ("[0;(11,2)]", [], [11,2]),
]
QMAX = 20000
print(f"PART A  characteristic prefixes at convergent lengths, q_k <= {QMAX}, start=1\n")
print(f"{'slope':<30} {'levels':>6} {'max q_k':>8} {'max gcd':>8}  nonunit")
totA = 0; badA = []
for name, pre, per in SLOPES:
    a = cf_digits(pre, per, 400)
    P, Q = convergents(a)
    fl, _ = certified_floor_factory(pre, per)
    need = min(QMAX, max(q for q in Q if q <= QMAX)) + 2
    w = [fl(j+1) - fl(j) for j in range(1, need + 2)]
    mx = 1; lev = 0; mq = 0; nb = []
    for k in range(2, len(Q)):
        if Q[k] > QMAX: break
        lev += 1; mq = Q[k]
        g, kk = g_of(w[:Q[k]])
        totA += 1
        if g > 1: nb.append((k, Q[k], g)); badA.append((name, k, Q[k], g))
        mx = max(mx, g)
    print(f"{name:<30} {lev:>6} {mq:>8} {mx:>8}  {nb if nb else 'none'}")
print(f"\nPart A: {totA} convergent levels tested, {len(badA)} nonunit gcds.\n")

# ---------------- Part B ----------------
def christoffel(p, q):
    """Lower Christoffel word of slope p/q (q zeros? -- use: length q, p ones),
    w_i = floor((i+1)p/q) - floor(i p/q) for i=1..q  (the standard mechanical word)."""
    return [ (((i+1)*p)//q) - ((i*p)//q) for i in range(1, q+1) ]

QB = 64
print(f"PART B  every rotation of every Christoffel word, length q <= {QB}\n")
totB = 0; badB = []
for q in range(1, QB+1):
    for p in range(0, q+1):
        if gcd(p, q) != 1: continue
        if p == 0 or p == q:
            continue   # 2^l - 3^k degenerate / all-same letters
        W = christoffel(p, q)
        assert len(W) == q and sum(W) == p, (p, q, sum(W))
        for r in range(q):
            R = W[r:] + W[:r]
            g, kk = g_of(R)
            totB += 1
            if g > 1: badB.append((p, q, r, g))
print(f"Part B: {totB} rotations tested, {len(badB)} nonunit gcds. "
      + (f"FALSIFIED: {badB[:10]}" if badB else "ALL gcds = 1."))

# ---------------- Part C ----------------
print(f"\nPART C  adversarial: words whose wall |2^l - 3^k| is unusually small\n")
import itertools
best = []
for q in range(2, 400):
    for p in range(1, q):
        if gcd(p,q) != 1: continue
        wall = abs((1<<q) - 3**p)
        best.append((wall.bit_length() - q, p, q, wall))
best.sort()
totC = 0; badC = []
print(f"{'p/q':>10} {'log2 wall - q':>14} {'max gcd over rotations':>24}")
for (d, p, q, wall) in best[:25]:
    W = christoffel(p, q)
    mx = 1
    for r in range(q):
        R = W[r:] + W[:r]
        g, kk = g_of(R); totC += 1
        if g > 1: badC.append((p,q,r,g))
        mx = max(mx, g)
    print(f"{p}/{q:>8} {d:>14} {mx:>24}")
print(f"\nPart C: {totC} rotations at near-wall exponent pairs, {len(badC)} nonunit gcds.")
print(f"\nTOTAL nonunit gcds in the whole falsification sweep: {len(badA)+len(badB)+len(badC)}")
