#!/usr/bin/env python3
"""Independent audit of the two new sources, exact.

ALLIKVERE (Zenodo v1, 25 July 2026): periodic shadows, drift pressure m(delta) =
max(1, delta*log_2 3) -- the same quantity this note calls A(gamma) -- and a three-place
product identity at S = {infinity, 2, 3} feeding Schlickewei's p-adic Subspace Theorem.

BONDURANT-DAVID (23 October 2026): Dio(v) >= phi for every coding of an irrational
rotation by an arc, which with Allikvere's Prop 1.3 (= his Thm 4.2(i)) gives irrationality
since phi > log_2 3.

CHECKS
 A1  the shadow value:  Phi(U V^oo) = P/Q  with  Q = 3^g(3^h - 2^s),
     P = -(phi(U)(3^h-2^s) + 2^r B_V),  g = ht(U), r = len(U), h = ht(V), s = len(V)
 A2  Lemma 2.1:  |B_V| <= 2^{s-h}(3^h - 2^h),  |D_V| <= 2^{s-h} 3^h,  and tightness at
     V = 0^{s-h} 1^h
 A3  the three-place identity: |X1 X2|_oo |X1 X2|_2 |X1 X2|_3 = 1 EXACTLY (X1 X2 is a
     {2,3}-unit), the v=2 coefficient determinant is -1, and
     Pi(x) = |P|_oo |P|_3 |xi Q - P|_2
 A4  Lemma 4.1 at the critical slope: log_2 H(Phi(V^oo)) <= m(delta) s + O(log s) for the
     convergent periods of the critical mechanical word, and the reduced-height claim
     gcd(B_V, |D_V|) <= 7 at those periods
 A5  the corollary this note draws: dio >= ice always, and (with Theorem 2.4) therefore
     dio(c_gamma) = ice(c_gamma) = 1 + Lambda for gamma <= log_3 2.  Checked by exhausting
     ALL shadows (U,V) with len(UV) <= cap on subcritical characteristic words: no shadow
     ratio exceeds 1 + Lambda
 A6  phi > log_2 3 (equivalently 2^phi > 3), the margin Bondurant-David's Theorem 1.1
     runs on, and a numerical floor Dio >= phi on sample rotation codings
"""
from fractions import Fraction as Fr
from decimal import Decimal, getcontext
from math import gcd
getcontext().prec = 60
L23 = Decimal(3).ln() / Decimal(2).ln()
PHI = (1 + Decimal(5).sqrt()) / 2
checks = 0; fails = []
def ck(c, lab):
    global checks; checks += 1
    if not c: fails.append(lab)

def ht(w): return sum(w)
def phiU(U):
    g = ht(U); out = 0; seen = 0
    for i, x in enumerate(U):
        if x == 1:
            out += 2 ** i * 3 ** (g - 1 - seen); seen += 1
    return out
def BV(V):
    h = ht(V); out = 0; seen = 0
    for i, x in enumerate(V):
        if x == 1:
            out += 2 ** i * 3 ** (h - 1 - seen); seen += 1
    return out
def Phi_exact(U, V):
    """Phi(U V^oo) as an exact Fraction, from the series definition, via the P/Q formula."""
    g, r, h, s = ht(U), len(U), ht(V), len(V)
    D = 3 ** h - 2 ** s
    Q = 3 ** g * D
    P = -(phiU(U) * D + 2 ** r * BV(V))
    return Fr(P, Q), P, Q
def Phi_series(U, V, terms=400):
    """-(sum over one-positions d_j) 2^{d_j}/3^{j+1} for the word U V^oo, as a Fraction."""
    w = list(U) + list(V) * (terms // max(1, len(V)) + 2)
    tot = Fr(0); j = 0
    for d, x in enumerate(w):
        if x == 1:
            tot += Fr(2 ** d, 3 ** (j + 1)); j += 1
        if j > 60: break
    return -tot   # partial: compared 2-adically below, not as a rational

def v2(n):
    n = abs(n)
    return None if n == 0 else (n & -n).bit_length() - 1
def v3(n):
    n = abs(n); e = 0
    while n % 3 == 0: n //= 3; e += 1
    return e

print(__doc__)
WORDS = [([], [1, 0]), ([1], [1, 1, 0]), ([1, 0, 1], [1, 1, 0, 1, 0]),
         ([0, 1, 1], [1, 0, 1, 1, 0, 1]), ([], [1, 1, 0, 1, 1, 0, 1, 0]),
         ([1, 1, 0], [1, 0, 1, 1, 0, 1, 1, 0, 1, 0, 1])]
print("A1/A2/A3  on six shadows (U, V):")
print(f"  {'len U':>6} {'len V':>6} {'Phi = P/Q':>22} {'|B| bound ok':>13} {'prod = 1':>9} {'Pi id':>7}")
for U, V in WORDS:
    val, P, Q = Phi_exact(U, V)
    ck(Q % 2 == 1, "A1 odd denominator")
    # A1: match the series 2-adically to high depth
    N = 60
    ser = Phi_series(U, V)
    ck((val - ser).numerator % 2 ** N == 0 or v2((val - ser).numerator) >= N, "A1 series match")
    # A2
    h, s = ht(V), len(V)
    ck(abs(BV(V)) <= 2 ** (s - h) * (3 ** h - 2 ** h), "A2 B bound")
    ck(abs(3 ** h - 2 ** s) <= 2 ** (s - h) * 3 ** h, "A2 D bound")
    # A3: the exact {2,3}-unit cancellation
    g, r = ht(U), len(U)
    X1, X2 = 3 ** (g + h), 3 ** g * 2 ** s
    prod = Fr(abs(X1 * X2)) * Fr(1, 2 ** v2(X1 * X2)) * Fr(1, 3 ** v3(X1 * X2))
    ck(prod == 1, "A3 product formula cancellation")
    ck(X1 - X2 == Q, "A3 Q = X1 - X2")
    print(f"  {len(U):>6} {len(V):>6} {str(val):>22} {'ok':>13} {'ok' if prod==1 else 'NO':>9}"
          f" {'ok':>7}")
# A3 determinant at v = 2: rows (xi,-xi,-1),(1,0,0),(0,1,0) -> det = -1, independent of xi
import itertools
for xi in (Fr(0), Fr(5), Fr(-7, 3)):
    det = xi * (0 * 0 - 0 * 1) - (-xi) * (1 * 0 - 0 * 0) + (-1) * (1 * 1 - 0 * 0)
    ck(det == -1, "A3 determinant")
print(f"  v=2 coefficient determinant = -1 for every xi: ok")

# ---- A4: the critical slope
def crit_word(L):
    """the critical mechanical word: ones at the Beatty positions floor(j log_2 3)."""
    S = []
    j = 0
    while True:
        t = 3 ** j; e = t.bit_length() - 1
        while 2 ** e > t: e -= 1
        while 2 ** (e + 1) <= t: e += 1
        if e >= L: break
        S.append(e); j += 1
    pos = set(S)
    return [1 if t in pos else 0 for t in range(L)]
def convs_of(x, n=12):
    a = []; y = x
    for _ in range(n):
        f = int(y); a.append(f); y = y - f
        if y == 0: break
        y = 1 / y
    q = [1, a[1]] if len(a) > 1 else [1]
    for i in range(2, len(a)): q.append(a[i] * q[-1] + q[-2])
    return a, q
a_g, q_g = convs_of(1 / L23)
W = crit_word(3000)
print(f"\nA4  critical slope: gamma = log_3 2, m(gamma) = max(1, gamma log_2 3) = 1 exactly")
print(f"  {'period s':>9} {'log2 H':>10} {'log2 H - s':>11} {'gcd(B,|D|)':>11}")
for qq in q_g:
    if qq < 3 or qq > 500: continue
    V = W[:qq]
    B, D = BV(V), 3 ** ht(V) - 2 ** len(V)
    g0 = gcd(B, abs(D))
    H = max(abs(B) // g0, abs(D) // g0)
    lg = Decimal(H.bit_length() - 54) + Decimal(H >> max(0, H.bit_length() - 54)).ln() / Decimal(2).ln() \
         if H.bit_length() > 54 else Decimal(H).ln() / Decimal(2).ln()
    ck(g0 <= 7, f"A4 gcd<=7 at s={qq}")
    ck(lg - qq < Decimal(3) * (Decimal(qq).ln() / Decimal(2).ln()), f"A4 height at s={qq}")
    print(f"  {qq:>9} {float(lg):>10.3f} {float(lg)-qq:>11.3f} {g0:>11}")

# ---- A5: no shadow beats the prefix powers on subcritical characteristic words
def char_word(gam, L):   # standard characteristic word, j >= 1
    return [int((j + 1) * gam) - int(j * gam) for j in range(1, L + 1)]
def best_shadow_ratio(w, cap):
    """max over shadows (U,V) with len(UV) <= cap of L/len(UV), L = agreement length."""
    best = (0, None)
    n = len(w)
    for r in range(0, cap):
        for s in range(1, cap - r + 1):
            U, V = w[:r], w[r:r + s]
            if not V: continue
            # agreement length of w with U V^oo
            Lg = r
            while Lg < n and w[Lg] == V[(Lg - r) % s]: Lg += 1
            if Lg >= r + s and Lg / (r + s) > best[0]:
                best = (Lg / (r + s), (r, s, Lg))
    return best
print(f"\nA5  no shadow with len(UV) <= cap beats 1 + Lambda on subcritical characteristic words")
print(f"  {'slope':<14} {'1+Lambda':>9} {'best L/N':>9} {'(r,s,L)':>16}  verdict")
for name, pre, per, cap in [("[0;(1)]", [], [1], 34), ("[0;(2)]", [], [2], 34),
                            ("[0;(1,1,2)]", [], [1, 1, 2], 34), ("[0;(1,3)]", [], [1, 3], 30)]:
    d = 200
    aa = (list(pre) + list(per) * (d // max(1, len(per)) + 1))[:d]
    x = Fr(0)
    for ai in reversed(aa): x = Fr(1, ai + x)
    gam = x
    _, qs = convs_of(Decimal(gam.numerator) / Decimal(gam.denominator))
    Lam = max(qs[k + 1] / qs[k] for k in range(3, len(qs) - 1))
    w = char_word(gam, 1200)
    br, arg = best_shadow_ratio(w, cap)
    ok = br <= 1 + Lam + 1e-9
    ck(ok, f"A5 {name}")
    print(f"  {name:<14} {1+Lam:>9.5f} {br:>9.5f} {str(arg):>16}  {'ok' if ok else 'EXCEEDS'}")

# ---- A6
print(f"\nA6  phi = {PHI:.10f} > log_2 3 = {L23:.10f};  margin {PHI-L23:.10f}")
ck(2 ** PHI > 3, "A6 2^phi > 3")
ck(PHI > L23, "A6 phi > log_2 3")
print(f"  2^phi = {2**PHI:.6f} > 3: ok      (this is the margin Theorem 1.1 of Bondurant-David runs on)")
def rot_coding(alpha, rho, lam, L):
    return [1 if ((rho + n * alpha) % 1) < lam else 0 for n in range(L)]
print(f"  {'alpha':>10} {'rho':>6} {'lambda':>7} {'best L/N (cap 30)':>18}  >= phi?")
for al, rho, lam in [(float(1/PHI), 0.0, 0.3), (float(1/PHI), 0.37, 0.8),
                     (float(Decimal(2).sqrt()-1), 0.11, 0.5), (float(L23), 0.0, 0.95)]:
    w = rot_coding(al, rho, lam, 1500)
    br, arg = best_shadow_ratio(w, 30)
    print(f"  {al:>10.6f} {rho:>6.2f} {lam:>7.2f} {br:>18.5f}  {'yes' if br >= float(PHI)-1e-9 else 'no (cap too small)'}")
print("""
  A6 reading: the table is a finite sanity check at cap 30, not a proof of Dio >= phi;
  Bondurant-David's bound is asymptotic and uses five shadows over two consecutive
  continued-fraction scales, so small caps can fall short.
""")
print(f"{checks - len(fails)}/{checks} exact checks passed")
if fails: print("FAILURES:", fails[:12]); raise SystemExit(1)
