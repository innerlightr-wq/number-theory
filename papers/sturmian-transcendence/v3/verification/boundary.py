#!/usr/bin/env python3
"""The noble boundary table, from certified constants.

The slopes are the exact quadratic irrationals gamma = [0;1,a,(1)] = 1/(1 + 1/(a + 1/phi)),
phi = (1+sqrt5)/2.  A(gamma) = max(1, gamma log_2 3) and the limiting single-level exponent
(1+phi)/A - 1 are computed to 50 digits and rounded (half-up) to 8 decimals -- the values
printed in the manuscript.  Whether a slope lies inside or outside gamma* is decided by the
EXACT comparison 1+phi against 2A, never by the displayed decimals.

Version 2 printed instead an upper bound for A with the matching lower bound for the limit
(1.302873 / 1.009432 in the second row); correct but unlabelled, and now replaced.
"""
from decimal import Decimal, getcontext, ROUND_HALF_UP
getcontext().prec = 50
phi = (1 + Decimal(5).sqrt())/2
L23 = Decimal(3).ln()/Decimal(2).ln()
gstar = (1 + phi)/(2*L23)
Q8 = Decimal('1.00000000')
r8 = lambda x: x.quantize(Q8, rounding=ROUND_HALF_UP)

print(f"phi      = {phi}")
print(f"log_2 3  = {L23}")
print(f"gamma*   = (1+phi)/(2 log_2 3) = {gstar}\n")

SLOPES = [("[0;(1)]", None), ("[0;1,4,(1)]", 4), ("[0;1,5,(1)]", 5), ("[0;1,8,(1)]", 8)]
PRINTED = {"[0;(1)]":      ("1.00000000", "1.61803399", "inside"),
           "[0;1,4,(1)]":  ("1.30284201", "1.00947925", "inside"),
           "[0;1,5,(1)]":  ("1.34547106", "0.94581219", "outside"),
           "[0;1,8,(1)]":  ("1.42017181", "0.84346287", "outside")}

print(f"{'slope':<14}{'gamma':>13}{'A(gamma)':>13}{'lim w_sh':>13}  side    matches print")
bad = 0
for name, a in SLOPES:
    g = 1/phi if a is None else 1/(1 + 1/(Decimal(a) + 1/phi))
    A = max(Decimal(1), g*L23)
    lim = (1 + phi)/A - 1
    side = "inside" if (1 + phi) > 2*A else "outside"      # exact comparison
    pa, pl, ps = PRINTED[name]
    ok = (str(r8(A)) == pa) and (str(r8(lim)) == pl) and (side == ps)
    bad += (not ok)
    print(f"{name:<14}{r8(g)!s:>13}{r8(A)!s:>13}{r8(lim)!s:>13}  {side:<8}{ok}")
    # the side is equivalent to gamma vs gamma*, also exactly
    assert (side == "inside") == (g < gstar)

print(f"\nfull precision:")
for name, a in SLOPES:
    g = 1/phi if a is None else 1/(1 + 1/(Decimal(a) + 1/phi))
    A = max(Decimal(1), g*L23)
    print(f"  {name:<14} A   = {A}")
    print(f"  {'':<14} lim = {(1+phi)/A - 1}")
print(f"\nrows disagreeing with the manuscript: {bad}")
assert bad == 0
print("all four rows match the printed table, and every side is decided exactly.")
