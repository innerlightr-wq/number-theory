#!/usr/bin/env python3
"""Audit of the PUBLISHED gcd_scan.py / above_beta.py claims, with certified brackets.

Runs the identical scan in BOTH indexings:
   start=0 : the published (defective) word 0 c_gamma
   start=1 : the standard characteristic word c_gamma
"""
from certified import certified_floor_factory, convergents, cf_digits, shadow_gcd
from math import gcd, log2

SLOPES = [("[0;(1)]", [], [1]), ("[0;(2)]", [], [2]), ("[0;(1,1,2)]", [], [1, 1, 2]),
          ("[0;1,(2)]", [1], [2]), ("[0;(1,2)]", [], [1, 2]), ("[0;(1,3)]", [], [1, 3]),
          ("[0;1,3,(1)]", [1, 3], [1]), ("[0;(1,5)]", [], [1, 5]),
          ("[0;(1,1,4)]", [], [1, 1, 4]), ("[0;1,1,(1,2)]", [1, 1], [1, 2]),
          ("[0;(1,4,2)]", [], [1, 4, 2]), ("[0;2,(1,1,3)]", [2], [1, 1, 3])]
QMAX = 2200

def isprime(n):
    if n < 2: return False
    d = 2
    while d*d <= n:
        if n % d == 0: return False
        d += 1
    return True

print(f"{'slope':<14} {'start':>5} {'levels':>6} {'max gcd':>9}   nonunit gcds (k, q_k, gcd)")
summary = {}
for name, pre, per in SLOPES:
    a = cf_digits(pre, per, 200)
    P, Q = convergents(a)
    fl, _ = certified_floor_factory(pre, per)
    for start in (0, 1):
        w = [fl(j+1) - fl(j) for j in range(start, start + QMAX + 6)]
        big = []; mx = 1; lev = 0
        for k in range(2, len(Q)):
            if Q[k] > QMAX: break
            lev += 1
            W = w[:Q[k]]
            g, cw, den, kk = shadow_gcd(W)
            if g > 1:
                big.append((k, Q[k], g, kk))
            mx = max(mx, g)
        summary[(name, start)] = (lev, mx, big)
        bigs = ", ".join(f"k={k} q={q} gcd={g}" for k, q, g, kk in big[:5]) or "none"
        print(f"{name:<14} {start:>5} {lev:>6} {mx:>9}   {bigs}")

print("\n--- aggregate ---")
for start in (0, 1):
    allbig = [(n,)+t for (n,s), (lev, mx, big) in summary.items() if s == start for t in big]
    mx = max([t[3] for t in allbig], default=1)
    print(f"start={start}: {len(allbig)} nonunit gcds across the scan, largest = {mx}"
          + (f" (prime: {isprime(mx)}, log2 = {log2(mx):.2f})" if mx > 1 else ""))
    for t in allbig:
        print(f"     {t[0]:<14} k={t[1]:<3} q_k={t[2]:<5} gcd={t[3]:<8} kappa={t[4]}")
