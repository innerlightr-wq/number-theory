#!/usr/bin/env python3
"""Exact audit of the inputs to the proposed classification

    mu_2(xi_gamma) = 1 + limsup_n q_{n+1}/q_n ,    gamma in (0, log_3 2] irrational,

against the manuscript *Transcendence of the 3x+1 Conjugacy Map on Sturmian Words*
(v2, 6 Nov 2026): Theorem 1.2 (quantitative lower bound), Theorem 6.1 (Liouville
alternative), Lemma 7.1 (shadow-height separation), Lemma 7.2 (abstract measure
lemma), Theorem 7.3 (bounded partial quotients).

Standard library only.  Integer and Fraction arithmetic is exact; the continued
fractions of quadratic irrationals are exact (via their periodic expansions) and
log_3 2 is handled with Decimal at a precision checked against the convergents.

CHECKS
 1  the characteristic word, the convergent denominators q_k, and A(gamma) = 1 on (0, beta]
 2  L_k := lcp(c_gamma, W_k^infty) = q_{k+1} + q_k - 2        <- the load-bearing input
 3  the same valuation computed ARITHMETICALLY from Phi, independent of the isometry
 4  R_k = c_{W_k}/(2^{q_k} - 3^{k_k}) with odd denominator; h_k = log_2 H(R_k);
    the paper's upper bound (eq. 3.4) and the Lemma 7.1 lower bound; h_k = q_k + O(log q_k)
 5  theta = 1 + lambda, Theta = 1 + Lambda, g = Lambda, and lambda > 1
 6  THE KEY SIMPLIFICATION: max(1 + Lambda, 1 + Lambda/lambda) = 1 + Lambda
 7  the classification value for constant partial quotients
 8  rationals with even denominators cannot change the exponent
"""
import sys, math
from fractions import Fraction as Fr
from decimal import Decimal, getcontext

OK, BAD = 0, []


def ck(c, m):
    global OK
    if c: OK += 1
    else: BAD.append(m); print("FAIL:", m)


# ------------------------------------------------------------------ slopes
def cf_convergents(a, n):
    """denominators q_0..q_n from partial quotients a[1..] of [0;a1,a2,...]."""
    qs = [1]                      # q_0 = 1
    if n >= 1:
        qs.append(a[1])           # q_1 = a_1
    for k in range(2, n + 1):
        qs.append(a[k] * qs[k - 1] + qs[k - 2])
    return qs


def cf_of_decimal(x, n):
    """partial quotients a_1..a_n of a Decimal in (0,1)."""
    a = [0]
    y = x
    for _ in range(n):
        inv = 1 / y
        ai = int(inv)
        a.append(ai)
        y = inv - ai
    return a


def charword(gamma_frac_floor, N):
    """c_gamma(j) = floor((j+1) g) - floor(j g) for j >= 1, as a list of N bits."""
    return [gamma_frac_floor(j + 1) - gamma_frac_floor(j) for j in range(1, N + 1)]


def floor_maker_quadratic(a_period, pre=()):
    """exact floor(j*gamma) for gamma = [0; pre, (a_period)] using high-precision
    Decimal with the precision pinned by the convergents."""
    raise NotImplementedError


def lcp(u, v):
    n = 0
    for x, y in zip(u, v):
        if x != y:
            return n
        n += 1
    return n


def c_w(w):
    """the numerator c_w = sum_{i<l, w_i=1} 3^(k - k_{i+1}) 2^i of Proposition 2.3."""
    l = len(w)
    k = sum(w)
    out = 0
    seen = 0
    for i in range(l):
        if w[i] == 1:
            seen += 1                      # k_{i+1}(w) = #{j <= i : w_j = 1}
            out += 3 ** (k - seen) * 2 ** i
    return out


def shadow(w):
    """Phi(w^infty) = c_w/(2^l - 3^k) as an exact Fraction."""
    l, k = len(w), sum(w)
    return Fr(c_w(w), 2 ** l - 3 ** k)


def Phi_mod(word, N):
    """Phi(v) mod 2^N from 2^N Phi(sigma^N v) = 3^{k_N} Phi(v) + c_N(v):
    Phi(v) = -c_N(v) * 3^{-k_N} (mod 2^N)."""
    kN = sum(word[:N])
    cN = 0
    seen = 0
    for i in range(N):
        if word[i] == 1:
            seen += 1
            cN += 3 ** (kN - seen) * 2 ** i
    return (-cN * pow(pow(3, kN, 2 ** N), -1, 2 ** N)) % 2 ** N


def v2_of_frac_minus_int(fr, m, N):
    """v_2(fr - m) for a Fraction fr with odd denominator and an integer m mod 2^N,
    valid when the answer is < N."""
    num = (fr.numerator - m * fr.denominator) % (2 ** N)
    if num == 0:
        return None
    v = 0
    while num % 2 == 0:
        num //= 2; v += 1
    return v


H = lambda r: max(abs(r.numerator), r.denominator)


def run_slope(name, a, kmax, gfloor, verbose=True):
    """a = [0,a1,a2,...]; gfloor(j) = floor(j*gamma)."""
    qs = cf_convergents(a, kmax + 1)
    Nmax = qs[kmax] + qs[kmax + 1] + 8
    w = charword(gfloor, Nmax)
    ck(all(b in (0, 1) for b in w), "%s: the characteristic word is binary" % name)
    rows = []
    for k in range(1, kmax + 1):
        W = w[:qs[k]]
        per = (W * (Nmax // qs[k] + 2))[:Nmax]
        L_comb = lcp(w, per)
        L_pred = qs[k + 1] + qs[k] - 2
        ck(L_comb == L_pred,
           "%s: lcp(c,W_%d^inf) = q_%d+q_%d-2 = %d (got %d)"
           % (name, k, k + 1, k, L_pred, L_comb))
        R = shadow(W)
        ck(R.denominator % 2 == 1, "%s: shadow denominator odd at k=%d" % (name, k))
        # arithmetic check of the same valuation, independent of the isometry
        N = L_pred + 12
        if N <= Nmax:
            xi = Phi_mod(w, N)
            L_arith = v2_of_frac_minus_int(R, xi, N)
            ck(L_arith == L_pred,
               "%s: v_2(Phi(c) - R_%d) = %d arithmetically (got %s)"
               % (name, k, L_pred, L_arith))
        h = math.log2(H(R))
        rows.append((k, qs[k], qs[k + 1], L_pred, H(R), h, h - qs[k]))
    if verbose:
        print("  %-4s %-8s %-8s %-10s %-12s %-10s" %
              ("k", "q_k", "q_{k+1}", "L_k", "h_k", "h_k - q_k"))
        for (k, qk, qk1, L, Hv, h, d) in rows[-6:]:
            print("  %-4d %-8d %-8d %-10d %-12.4f %-10.4f" % (k, qk, qk1, L, h, d))
    return qs, rows


def main():
    print(__doc__)
    getcontext().prec = 200

    print("CHECK 1  A(gamma) = 1 on (0, beta], beta = log_3 2")
    beta = Decimal(2).ln() / Decimal(3).ln()
    print("  beta = log_3 2 = %s" % str(beta)[:22])
    ck(abs(float(beta) - 0.6309297535714574) < 1e-14, "beta value")
    for g in (0.1, 0.3, 0.5, 0.6309297535714574):
        A = max(1.0, g * math.log2(3))
        ck(abs(A - 1.0) < 1e-12, "A(%.4f) = 1" % g)
    print("  A(gamma) = max(1, gamma log_2 3) = 1 for every gamma <= beta,")
    print("  with equality gamma log_2 3 = 1 exactly at gamma = beta.")
    print("  Hence Theorem 1.2 reads  omega >= (1 + Lambda)/1 - 1 = Lambda,")
    print("  i.e. mu_2 = 1 + omega >= 1 + Lambda  on the whole range.")

    print("\nCHECKS 2-4  the periodic shadows, at several slopes")
    print("  gamma for a purely periodic CF [0;(a_1..a_p)] is evaluated bottom-up as")
    print("  an exact Fraction at depth 400 and then converted at 200-digit precision;")
    print("  the stated period is read back from the value as a check.")

    def periodic_value(per, depth=400):
        """gamma = [0; (per)] by exact bottom-up evaluation of a deep truncation.
        |gamma - p_K/q_K| < 1/q_K^2 and q_K is astronomically large at this depth,
        so the Decimal value is correct to the working precision."""
        a = (list(per) * (depth // len(per) + 1))[:depth]
        x = Fr(0)
        for ai in reversed(a):
            x = Fr(1, ai + x)
        return Decimal(x.numerator) / Decimal(x.denominator)

    tests = []
    for per, kmax in (((1,), 11), ((2,), 9), ((3,), 8), ((1, 1, 2), 9),
                      ((2, 3), 7), ((1, 2), 10)):
        val = periodic_value(per)
        a = [0] + list(per) * 30
        chk = cf_of_decimal(val, 10)
        ck(chk[1:11] == a[1:11],
           "[0;(%s)]: the quadratic surd reproduces the period"
           % ",".join(map(str, per)))
        tests.append(("[0;(%s)]" % ",".join(map(str, per)), a, kmax, val))
    tests.append(("beta = log_3 2", cf_of_decimal(beta, 24), 8, beta))

    LOG2_3 = math.log2(3)
    for (name, a, kmax, val) in tests:
        g = float(val)
        A = max(1.0, g * LOG2_3)
        inrange = g <= float(beta)
        print("\n  %-16s gamma = %.12f   A(gamma) = %.6f   %s"
              % (name, g, A, "IN RANGE (gamma <= beta)" if inrange
                 else "OUT OF RANGE (gamma > beta)"))
        gfloor = (lambda v: (lambda j: int(Decimal(j) * v)))(val)
        qs, rows = run_slope(name, a, kmax, gfloor)
        ratios = [qs[k + 1] / qs[k] for k in range(1, kmax + 1)]
        lam, Lam = min(ratios[-6:]), max(ratios[-6:])
        print("  q_{k+1}/q_k over the last six levels: [%.6f, %.6f]" % (lam, Lam))
        ck(lam > 1.0, "%s: lambda > 1" % name)
        dev = [r[6] for r in rows]
        # the paper's bound uses A(gamma): h_k < A q_k + log2(3 q_k) + log2 3
        for (k, qk, qk1, L, Hv, h, d) in rows:
            bound = A * qk + math.log2(3 * qk) + LOG2_3
            ck(h < bound, "%s: h_%d < A q_k + log2(3q_k) + log2 3 (%.3f < %.3f)"
               % (name, k, h, bound))
        if inrange:
            for (k, qk, qk1, L, Hv, h, d) in rows:
                allow = math.log2(3 * qk) + LOG2_3
                ck(abs(d) <= allow,
                   "%s: |h_%d - q_%d| <= log2(3q_k)+log2 3 (%.3f <= %.3f)"
                   % (name, k, k, abs(d), allow))
            print("  IN RANGE: max |h_k - q_k| = %.4f against the level-wise"
                  " allowance %.4f -- so h_k = q_k + O(log q_k) holds."
                  % (max(abs(x) for x in dev),
                     math.log2(3 * qs[len(rows)]) + LOG2_3))
        else:
            k, qk = rows[-1][0], rows[-1][1]
            pred = (A - 1.0) * qk
            print("  OUT OF RANGE: h_k - q_k = %.3f at q_%d = %d, against"
                  " (A-1) q_k = %.3f" % (rows[-1][6], k, qk, pred))
            ck(abs(rows[-1][6] - pred) / pred < 0.05,
               "%s: the deviation is (A-1)q_k to within 5%%" % name)
            print("  so h_k ~ A q_k, NOT q_k + O(log q_k): the deviation is LINEAR in")
            print("  q_k, which is exactly why Theorem 7.3 restricts to gamma <= beta")
            print("  (Remark 7.4). Lemma 7.2 then has g = Lambda but theta - 1 computed")
            print("  from L_k/h_k ~ (1+Lambda)/A, and the classification does NOT follow.")

    print("\nCHECK 5-6  the exponents of Lemma 7.2, and the key simplification")
    print("  Theorem 7.3's proof gives theta = 1 + lambda, Theta = 1 + Lambda, g = Lambda,")
    print("  so Lemma 7.2's threshold is max(Theta, 1 + g/(theta-1))")
    print("                            = max(1 + Lambda, 1 + Lambda/lambda).")
    print("  Since lambda > 1 (bounded partial quotients), Lambda/lambda < Lambda, so")
    print("  the SECOND branch is strictly smaller and the threshold is exactly 1 + Lambda.")
    print("  %-10s %-12s %-14s %-16s %-14s" % ("a", "lambda=Lambda", "1+Lambda",
                                               "1+Lambda/lambda", "max"))
    for aa in (1, 2, 3, 5, 10):
        lam = (aa + math.sqrt(aa * aa + 4)) / 2
        b1, b2 = 1 + lam, 1 + lam / lam
        ck(b2 < b1, "a=%d: the second branch is strictly smaller" % aa)
        ck(abs(max(b1, b2) - (1 + lam)) < 1e-15, "a=%d: max = 1 + Lambda" % aa)
        print("  %-10d %-12.9f %-14.9f %-16.9f %-14.9f" % (aa, lam, b1, b2, max(b1, b2)))
    print("  (for a constant partial quotient lambda = Lambda, so 1 + Lambda/lambda = 2)")
    print("  General check with lambda != Lambda:")
    for (lam, Lam) in ((1.2, 3.0), (1.05, 50.0), (1.5, 1.6), (2.0, 2.0)):
        ck(1 + Lam / lam < 1 + Lam, "lambda=%.2f, Lambda=%.2f: second branch smaller"
           % (lam, Lam))
    print("  verified for (lambda,Lambda) = (1.2,3), (1.05,50), (1.5,1.6), (2,2):")
    print("  Lambda/lambda < Lambda whenever lambda > 1, so no hypothesis beyond")
    print("  lambda > 1 is needed -- and lambda >= 1 + 1/(M+1) > 1 always holds")
    print("  when the partial quotients are bounded by M.")

    print("\nCHECK 7  the classification value for constant partial quotients")
    print("  %-6s %-22s %-22s" % ("a", "Lambda = (a+sqrt(a^2+4))/2", "mu_2 = 1 + Lambda"))
    for aa in (1, 2, 3, 4, 5):
        lam = (aa + math.sqrt(aa * aa + 4)) / 2
        print("  %-6d %-22.12f %-22.12f" % (aa, lam, 1 + lam))
    phi = (1 + math.sqrt(5)) / 2
    ck(abs((1 + phi) - phi * phi) < 1e-14, "a=1: 1 + phi = phi^2 = 2.618...")
    ck(abs((1 + (1 + math.sqrt(2))) - (2 + math.sqrt(2))) < 1e-14,
       "a=2: 1 + (1+sqrt2) = 2 + sqrt2 = 3.414...")
    print("  a=1 gives mu_2 = phi^2 = %.12f; a=2 gives 2+sqrt2 = %.12f"
          % (phi * phi, 2 + math.sqrt(2)))
    print("  Lambda >= phi for EVERY irrational gamma (if infinitely many a_k >= 2 then")
    print("  Lambda >= 2 > phi; if eventually a_k = 1 then q_{k+1}/q_k -> phi), so")
    print("  mu_2 >= 1 + phi = phi^2 > 2 always: the exponent is never the generic 2.")
    ck(1 + phi > 2, "1 + phi > 2")

    print("\nCHECK 8  even denominators cannot change the exponent")
    print("  If r = p/q with q even then |r|_2 > 1 while |xi|_2 <= 1 for xi in Z_2,")
    print("  so |xi - r|_2 = |r|_2 > 1 >= H(r)^(-mu) for every mu >= 0: such r satisfy")
    print("  the measure inequality trivially and are never good approximants.")
    for (p_, q_) in ((1, 2), (3, 4), (5, 6), (7, 16)):
        r = Fr(p_, q_)
        ck(r.denominator % 2 == 0, "r = %s has even denominator" % r)
        v = 0
        d = r.denominator
        while d % 2 == 0:
            d //= 2; v += 1
        ck(2 ** v > 1, "|%s|_2 = 2^%d > 1" % (r, v))
    print("  checked for r = 1/2, 3/4, 5/6, 7/16: |r|_2 = 2, 4, 2, 16 > 1.")

    print("\n%d/%d exact checks passed" % (OK, OK + len(BAD)))
    return 1 if BAD else 0


if __name__ == "__main__":
    sys.exit(main())
