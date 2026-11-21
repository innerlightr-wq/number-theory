#!/usr/bin/env python3
"""Independent reproduction of Section 10 of the June manuscript, and an exact
cross-check of Proposition 7.2 against Paper 84's Theorem 1.

  r(D_N) = the first S_N + 1 Hensel bits of Xi_{alpha,beta}   (June Prop 7.1)
  E_N    = S_N - log_2 r(D_N)                                  (the residual)

CHECKS
  R1  r(D_N) really is the least positive member of the Terras-Everett class:
      verified against the exact congruence 3^N m + C_N = 2^{S_N} (mod 2^{S_N+1})
      for N <= 60, and against raw accelerated-map iteration for N <= 30.
  R2  the residual table of June Section 10 (max E_N over N <= 2500).
  R3  Proposition 7.2 with the explicit constant of Paper 84, Theorem 1
      (|Phi(s) - y|_2 >= 2^{-14} y^{-2}, mu = 2, C = 2^{-14}):  every zero-run
      in the Hensel expansion of Xi ending just below depth k must satisfy
      ell <= (1 - 1/mu) k + (1/mu) log_2(1/C) = k/2 + 7.
      We measure the actual longest runs.
  R4  the floor r(D_N) >= (2C)^{1/mu} 2^{S_N/mu} = 2^{S_N/2 - 6.5} (June Thm 5.2
      fed with Paper 84 Thm 1) -- checked against the computed r(D_N).
"""
from fractions import Fraction as Fr
import math

def floor_jalpha_beta(j, beta):
    p, q = beta.numerator, beta.denominator
    target = 3 ** (j * q) * 2 ** p
    S = (target.bit_length() - 1) // q
    while 2 ** (S * q) > target: S -= 1
    while 2 ** ((S + 1) * q) <= target: S += 1
    return S

def log2_big(n):
    """log_2 of a positive int, to ~1e-12."""
    b = n.bit_length()
    if b <= 53: return math.log2(n)
    return (b - 53) + math.log2(n >> (b - 53))

checks = 0; fails = []
def ck(c, lab):
    global checks; checks += 1
    if not c: fails.append(lab)

print(__doc__)
NMAX = 2500
betas = [Fr(0), Fr(1, 4), Fr(1, 2), Fr(3, 4)]
rows = []
for beta in betas:
    S = [floor_jalpha_beta(j, beta) for j in range(NMAX + 2)]
    K = S[NMAX] + 2
    M = 2 ** K
    # Xi mod 2^K
    tot = 0
    for i, Si in enumerate(S):
        if Si >= K: break
        tot = (tot + pow(pow(3, i + 1, M), -1, M) * pow(2, Si, M)) % M
    Xi = (-tot) % M
    ck(Xi % 2 == 1, f"Xi odd, beta={beta}")
    # R1: Terras-Everett congruence and raw iteration
    for N in range(1, 61):
        r = Xi % 2 ** (S[N] + 1)
        C_N = 0
        for i in range(N):
            C_N += 3 ** (N - 1 - i) * 2 ** S[i]
        ck((3 ** N * r + C_N - 2 ** S[N]) % 2 ** (S[N] + 1) == 0, f"R1 cong beta={beta} N={N}")
        ck(0 < r < 2 ** (S[N] + 1), f"R1 range beta={beta} N={N}")
        if N <= 30:
            m = r; word = []
            for _ in range(N):
                t = 3 * m + 1
                d = (t & -t).bit_length() - 1
                word.append(d); m = t >> d
            ck(word == [S[i + 1] - S[i] for i in range(N)], f"R1 iter beta={beta} N={N}")
    # R2: residuals
    Es = []
    for N in range(1, NMAX + 1):
        r = Xi % 2 ** (S[N] + 1)
        Es.append((S[N] - log2_big(r), N))
    Emax, Nmax = max(Es)
    # R4: the floor
    worst = min(log2_big(Xi % 2 ** (S[N] + 1)) - (S[N] / 2 - 6.5) for N in range(1, NMAX + 1))
    ck(worst >= 0, f"R4 floor beta={beta}")
    # R3: zero-run lengths
    bits = [(Xi >> j) & 1 for j in range(K)]
    run = 0; worstrun = 0; worstk = 0; slack = 1e9
    for k in range(1, K):
        run = run + 1 if bits[k - 1] == 0 else 0
        if run > worstrun: worstrun, worstk = run, k
        slack = min(slack, (k / 2 + 7) - run)
    ck(slack >= 0, f"R3 zero-run law beta={beta}")
    rows.append((beta, Emax, Nmax, worstrun, worstk, slack, worst, S[NMAX]))

print(f"  N <= {NMAX};  alpha = log_2 3;  Hensel depth K = S_N + 2\n")
print(f"  {'beta':>5} {'S_Nmax':>7} {'max E_N':>9} {'at N':>6} {'longest 0-run':>14}"
      f" {'at depth':>9} {'7.2 slack':>10} {'5.2 slack':>10}")
for beta, Emax, Nmax, wr, wk, sl, worst, SN in rows:
    print(f"  {str(beta):>5} {SN:>7} {Emax:>9.3f} {Nmax:>6} {wr:>14} {wk:>9}"
          f" {sl:>10.2f} {worst:>10.2f}")
print(f"""
  READING
  * max E_N is the June Section 10 figure; reproduced independently here from the
    Hecke-Mahler series, with r(D_N) re-derived from the Terras-Everett congruence
    and from raw accelerated-map iteration (R1).
  * '7.2 slack' is the margin in Proposition 7.2 fed with Paper 84's constant:
    (k/2 + 7) - (longest run ending just below k), minimised over k.  Positive
    means the two papers are consistent; the margin is large because the true runs
    are ~log_2 K, far below the k/2 the exponent 2 permits.
  * '5.2 slack' is log_2 r(D_N) - (S_N/2 - 6.5), minimised over N: the margin in
    June Theorem 5.2 fed with Paper 84 Theorem 1.  The realised exponent is near 1,
    the proved one is 2, and the gap IS open problem 3 / objective 1.

{checks - len(fails)}/{checks} exact checks passed""")
if fails:
    print("FAILURES:", fails[:10]); raise SystemExit(1)
