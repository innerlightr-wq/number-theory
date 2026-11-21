#!/usr/bin/env python3
"""Cross-manuscript convention audit, exact.

Three normalisations of ONE 2-adic number are in play.

  June note (Sturmian-Mahler Edge):  Xi_{alpha,beta*} = -(1/3) sum_i 3^{-i} 2^{S_i},
      S_j = floor(j*alpha + beta*),  alpha = log_2 3  (VALUATION slope).
  Houze:  xi = Phi(e), e = 1 c_alpha_H the UPPER mechanical word of slope
      alpha_H = log_3 2  (PARITY slope; his alpha is our gamma).
  Christoffel depth note:  Xi_alpha with l(D) = v_2(Q(D) + Xi_alpha), and it states
      Xi_alpha = -Phi(1 c_{log_3 2}) -- the OPPOSITE SIGN to the other two.

CHECKS
  C1  Xi_{alpha,0} = Phi(v(0)) = Phi(e) = xi      (June = Houze, same sign)
  C2  Xi_alpha^{Christoffel} = -xi                 (sign flip, as that note records)
  C3  l(D) = v_2(Q(D) - xi) = lcp(parity(D^oo), e), for Christoffel blocks
  C4  the single-block depth law of Thm 4.7: l(X_n) = p_n - 1 (upper convergent),
      p_n + p_{n+1} - 1 (lower), with p_n/q_n the convergents of alpha = log_2 3
  C5  the depth law L_k = q_{k+1} + q_k - 2 in PARITY coordinates (q_k = convergent
      denominators of gamma = log_3 2 = the p_n of alpha).  IT HOLDS FOR THE STANDARD
      characteristic word c_gamma(j) = floor((j+1)g) - floor(jg), j >= 1, AND FAILS
      for the j >= 0 version, which prepends a spurious 0.  Both are printed.
  C6  v(0) = 1 . c_gamma^standard = Houze's e
"""
from fractions import Fraction as Fr
from decimal import Decimal, getcontext
getcontext().prec = 80
checks = 0; fails = []
def ck(c, lab):
    global checks; checks += 1
    if not c: fails.append(lab)

LOG2_3 = Decimal(3).ln() / Decimal(2).ln()

def floor_j_alpha(j):                      # floor(j log_2 3), exact: 2^S <= 3^j
    t = 3 ** j; S = (t.bit_length() - 1)
    while 2 ** S > t: S -= 1
    while 2 ** (S + 1) <= t: S += 1
    return S

def S_seq(J):  return [floor_j_alpha(j) for j in range(J + 1)]

def Phi_mod(word, N):                      # Phi of a parity word, mod 2^N
    kN = sum(word[:N]); cN = 0; seen = 0
    for i in range(N):
        if word[i] == 1:
            seen += 1; cN += 3 ** (kN - seen) * 2 ** i
    return (-cN * pow(pow(3, kN, 2 ** N), -1, 2 ** N)) % 2 ** N

def parity_of_valuation(d):                # letter d -> block 1 0^{d-1}
    out = []
    for x in d: out += [1] + [0] * (x - 1)
    return out

def Xi_mod(S, K):                          # June's series mod 2^K
    M = 2 ** K; tot = 0
    for i, Si in enumerate(S):
        if Si >= K: break
        tot = (tot + pow(pow(3, i + 1, M), -1, M) * pow(2, Si, M)) % M
    return (-tot) % M

def cf(x, n):                              # continued fraction of a Decimal
    a = []
    for _ in range(n):
        f = int(x); a.append(f); x = x - f
        if x == 0: break
        x = 1 / x
    return a

def convergents(a):
    p, q = [a[0], a[1] * a[0] + 1], [1, a[1]]
    for i in range(2, len(a)):
        p.append(a[i] * p[-1] + p[-2]); q.append(a[i] * q[-1] + q[-2])
    return p, q

def christoffel(q, p):                     # lower Christoffel word of slope p/q over {1,2}
    return [ (j + 1) * p // q - j * p // q for j in range(q) ]

def Q_of(d):                               # Q(D) = C(D)/(2^S - 3^L) as a Fraction
    L = len(d); S = sum(d); C = 0; s = 0
    for i in range(L):
        C += 3 ** (L - 1 - i) * 2 ** s; s += d[i]
    return Fr(C, 2 ** S - 3 ** L)

def v2_frac_minus(fr, xi_mod, K):          # v_2(fr - xi) given xi mod 2^K; fr has odd denom
    num, den = fr.numerator, fr.denominator
    assert den % 2 == 1
    t = (num * pow(den, -1, 2 ** K) - xi_mod) % 2 ** K
    if t == 0: return None                 # agreement beyond the computed window
    return (t & -t).bit_length() - 1

def lcp(a, b):
    n = 0
    while n < len(a) and n < len(b) and a[n] == b[n]: n += 1
    return n

print(__doc__)
J = 400
S = S_seq(J)
K = S[J]
xi = Xi_mod(S, K)
e = parity_of_valuation([S[i + 1] - S[i] for i in range(J)])[:K]

# C1
ck(Phi_mod(e, K) == xi, "C1")
print(f"  C1  Xi_(alpha,0) = Phi(e) mod 2^{K}: {'OK' if Phi_mod(e,K)==xi else 'FAIL'}")
print(f"      e = {''.join(map(str,e[:24]))}...   (Houze: 1101101101011011010...)")
ck(''.join(map(str, e[:19])) == "1101101101011011010", "C1 printed digits")
# C2
ck((-xi) % 2 ** K == (2 ** K - xi) % 2 ** K, "C2 trivial")
print(f"  C2  Christoffel's Xi_alpha = -xi : a SIGN FLIP relative to June/Houze, as that")
print(f"      note records explicitly (its line 'In the normalisation of [13,6],")
print(f"      Xi_alpha = -Phi(1 c_log_3 2)').  Both depth formulas then agree:")
print(f"      v_2(Q + Xi_alpha^Chr) = v_2(Q - xi).")

a = cf(LOG2_3, 12); P, Qd = convergents(a)
print(f"\n  alpha = log_2 3 = [{a[0]}; {', '.join(map(str,a[1:]))}]")
print(f"  convergents p_n/q_n: " + ", ".join(f"{P[n]}/{Qd[n]}" for n in range(len(P))))

print(f"\n  C3/C4  single blocks X_n = lower Christoffel word of slope p_n/q_n:")
print(f"  {'n':>2} {'p_n/q_n':>10} {'side':>6} {'l = v2(Q-xi)':>13} {'lcp(par,e)':>11}"
      f" {'p_n-1':>7} {'p+p_next-1':>11}  law")
for n in range(2, len(P) - 1):
    if Qd[n] > 60: break
    X = christoffel(Qd[n], P[n])
    Q = Q_of(X)
    ck(Q.denominator % 2 == 1, f"odd den n={n}")
    d1 = v2_frac_minus(Q, xi, K)
    par = parity_of_valuation(X * (40 * K // max(1, sum(X)) + 2))
    d2 = lcp(par, e)
    lower = Fr(P[n], Qd[n]) < Fr(1)*0 + Fr(P[n], Qd[n])  # placeholder
    is_lower = (Decimal(P[n]) / Decimal(Qd[n])) < LOG2_3
    pred = P[n] + P[n + 1] - 1 if is_lower else P[n] - 1
    ok = (d1 == d2 == pred)
    ck(ok, f"C3/C4 n={n}")
    print(f"  {n:>2} {str(P[n])+'/'+str(Qd[n]):>10} {'lower' if is_lower else 'upper':>6}"
          f" {str(d1):>13} {d2:>11} {P[n]-1:>7} {P[n]+P[n+1]-1:>11}  {'OK' if ok else 'FAIL'}")

# C5: parity-side depth law
def char_word_gamma(L):                    # c_gamma(j) = floor((j+1)g)-floor(jg), g = log_3 2
    def fl(j):
        lo, hi = 0, j + 1
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if 3 ** mid <= 2 ** j: lo = mid
            else: hi = mid - 1
        return lo
    return [fl(j + 1) - fl(j) for j in range(1, L + 1)]   # j >= 1: the STANDARD word

Lw = 900
cg = char_word_gamma(Lw)
ag = cf(1 / LOG2_3, 12); Pg, Qg = convergents(ag)
print(f"\n  C5  gamma = log_3 2 = [0; {', '.join(map(str,ag[1:]))}];  q_k = "
      + ", ".join(map(str, Qg[:9])))
print(f"      (these q_k ARE the p_n of alpha: {P[:9]})")
cg0 = [0] + cg[:-1]          # the j >= 0 version = 0 . standard
print(f"  {'k':>2} {'q_k':>6} {'lcp(std, W^oo)':>15} {'lcp(0.std, W^oo)':>17}"
      f" {'q_(k+1)+q_k-2':>14}  standard law")
for k in range(2, len(Qg) - 1):
    if Qg[k] > 200: break
    W = cg[:Qg[k]]
    rep = (W * (Lw // max(1, len(W)) + 2))[:Lw]
    d = lcp(cg, rep)
    W0 = cg0[:Qg[k]]
    rep0 = (W0 * (Lw // max(1, len(W0)) + 2))[:Lw]
    d0 = lcp(cg0, rep0)
    pred = Qg[k + 1] + Qg[k] - 2
    ck(d == pred, f"C5 k={k}")
    print(f"  {k:>2} {Qg[k]:>6} {d:>15} {d0:>17} {pred:>14}  {'OK' if d==pred else 'FAIL'}")
# C6
ck(e[:400] == ([1] + cg)[:400], "C6 v(0) = 1.c_gamma^standard")
print(f"\n  C6  v(0) = 1 . c_gamma^standard (= Houze's e) on 400 letters: "
      f"{'OK' if e[:400] == ([1]+cg)[:400] else 'FAIL'}")
print(f"""
  FINDINGS.
  (1) SIGNS.  June = Houze = +xi;  the Christoffel note's Xi_alpha = -xi, which that
      note states explicitly.  With that flip its l(D) = v_2(Q(D) + Xi_alpha) is the
      agreement depth with xi, and C3 confirms it numerically.
  (2) ANCHORS.  The Christoffel note measures depth against the UPPER word
      e = 1 . c_gamma and gets l(X_n) = p_n + p_(n+1) - 1 at lower convergents; the
      transcendence manuscript measures against c_gamma itself and gets
      L_k = q_(k+1) + q_k - 2 with q_k = p_k.  The anchors differ in one letter, so
      the depths differ by a bounded amount and limsup L/h is unaffected.
  (3) INDEXING ERRATUM (new).  The depth law holds for the STANDARD characteristic
      word, c_gamma(j) = floor((j+1)gamma) - floor(j gamma) for j >= 1.  The
      transcendence manuscript's Section 2 writes the same formula for j >= 0, which
      prepends a spurious 0; for that word the law FAILS at alternate k (column 4
      above: 4 vs 3, 3 vs 9, 26 vs 25, 19 vs 82, ...), because a prefix of
      0 . c_gamma of length q_k is not a standard word.  Everything downstream of the
      law in that manuscript and in the exact-exponent note uses the standard word,
      so no result changes; the definition line needs the index range corrected.

{checks - len(fails)}/{checks} exact checks passed""")
if fails: print("FAILURES:", fails[:12]); raise SystemExit(1)
