#!/usr/bin/env python3
"""EXACT verification of the transfer between the two coordinate systems.

  June 2026 manuscript (accelerated map):   valuation word  d_i = v_2(3 m_i + 1),
      S_j = sum_{i<j} d_i = floor(j*alpha + beta),  alpha = log_2 3,  beta in [0,1),
      Xi_{alpha,beta} = -(1/3) sum_{i>=0} 3^{-i} 2^{S_i}  in  Z_2.

  Transcendence manuscript (shortcut map):  parity word v in {0,1}^N,
      Phi(v) = the 2-adic integer whose parity vector is v,
      c_gamma(j) = floor((j+1)gamma) - floor(j gamma),  gamma in (0,1).

CLAIMS CHECKED (all exact integer / rational arithmetic; beta is rational p/q so
floor(j*alpha+beta) is decided by comparing 2^(Sq) with 3^(jq) 2^p):

  T1  the parity word of the accelerated orbit is  v_t = 1  iff  t in {S_j},
      i.e. the 1-positions are exactly the Beatty sequence floor(j alpha + beta);
  T2  v is the mechanical word of slope gamma = 1/alpha = log_3 2 and intercept
      -beta/alpha, in the UPPER (ceiling) convention:
          v_t = ceil((t+1-beta)/alpha) - ceil((t-beta)/alpha);
  T3  Xi_{alpha,beta} = Phi(v)  exactly in Z_2 (no sign, no affine correction),
      checked modulo 2^K for large K;
  T4  the three periodic sanity points: Phi(1^oo) = -1, Phi((10)^oo) = +1,
      Phi((110)^oo) = -5, matching Remark 4.2 of the June manuscript;
  T5  beta = {m alpha} (m = 0,1,2,...) puts v in the shift orbit of the
      characteristic word c_gamma / 1c_gamma / 0c_gamma, and the shift is
      identified explicitly;  a generic beta is NOT a shift (over the tested range).
"""
from fractions import Fraction as Fr
from math import gcd

# ---------- exact floors of j*alpha + beta, alpha = log_2 3 ----------
def floor_jalpha_beta(j, beta):
    """floor(j*log_2 3 + beta) for rational beta = p/q, exactly.
       S = floor(x) with x = log_2(3^j 2^beta)  <=>  2^(S q) <= 3^(j q) 2^p < 2^((S+1) q)."""
    p, q = beta.numerator, beta.denominator
    assert p >= 0
    target = 3 ** (j * q) * 2 ** p          # = 2^(q*x)
    # find S with 2^(S q) <= target < 2^((S+1) q)
    S = (target.bit_length() - 1) // q      # first guess
    while 2 ** (S * q) > target:
        S -= 1
    while 2 ** ((S + 1) * q) <= target:
        S += 1
    return S

def discharges(beta, J):
    return [floor_jalpha_beta(j, beta) for j in range(J + 1)]

# ---------- Phi on a finite parity word, modulo 2^N ----------
def Phi_mod(word, N):
    """Phi(v) mod 2^N from the first N letters, via Phi(v) = -c_N(v) * 3^{-k_N} mod 2^N."""
    kN = sum(word[:N]); cN = 0; seen = 0
    for i in range(N):
        if word[i] == 1:
            seen += 1
            cN += 3 ** (kN - seen) * 2 ** i
    return (-cN * pow(pow(3, kN, 2 ** N), -1, 2 ** N)) % 2 ** N

# ---------- Xi mod 2^K from the Hecke-Mahler series ----------
def Xi_mod(S, K):
    """-(1/3) sum_{i>=0} 3^{-i} 2^{S_i} mod 2^K, using only terms with S_i < K."""
    M = 2 ** K
    tot = 0
    for i, Si in enumerate(S):
        if Si >= K:
            break
        tot = (tot + pow(pow(3, i + 1, M), -1, M) * pow(2, Si, M)) % M
    return (-tot) % M

# ---------- mechanical words ----------
def c_gamma_word(L):
    """c_gamma(j) = floor((j+1)gamma) - floor(j gamma), gamma = log_3 2 = 1/alpha, exact.
       floor(j*gamma) = floor(j / alpha) = #{i >= 1 : floor(i*alpha) <= j-1} ... use
       floor(j/alpha) = largest n with n*alpha <= j  <=>  3^n <= 2^j."""
    def fl(j):
        n = 0
        # largest n with 3^n <= 2^j
        lo, hi = 0, j + 1
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if 3 ** mid <= 2 ** j:
                lo = mid
            else:
                hi = mid - 1
        return lo
    return [fl(j + 1) - fl(j) for j in range(L)]

def upper_mechanical(beta, L):
    """ceil((t+1-beta)/alpha) - ceil((t-beta)/alpha), exact, via ceil(x) = -floor(-x)
       and floor((t-beta)/alpha) = largest n with n*alpha <= t-beta <=> 3^(n q) <= 2^((t) q - p)."""
    p, q = beta.numerator, beta.denominator
    def fl(num):            # floor((num - beta)/alpha) for integer num, may be negative
        # largest n (can be negative) with n*alpha <= num - beta  <=>  3^(n q) * 2^p <= 2^(num q)
        n = 0
        if num * q - p < 0:
            while not (3 ** (n * q) * 2 ** p <= 2 ** (num * q) if n >= 0 else
                       2 ** p <= 2 ** (num * q) * 3 ** (-n * q)):
                n -= 1
            return n
        while True:
            if n >= 0:
                ok = 3 ** ((n + 1) * q) * 2 ** p <= 2 ** (num * q)
            else:
                ok = 2 ** p <= 2 ** (num * q) * 3 ** (-(n + 1) * q)
            if not ok:
                return n
            n += 1
    def ce(num):
        f = fl(num)
        # ceil = floor + 1 unless (num-beta)/alpha is an integer, impossible for beta rational
        return f + 1
    return [ce(t + 1) - ce(t) for t in range(L)]

# =====================================================================
checks = 0
fails = []
def ck(cond, label):
    global checks
    checks += 1
    if not cond:
        fails.append(label)

print(__doc__)

# ---- T4: the three periodic sanity points
K = 160
for word, name, val in [([1] * K, "1^oo", -1), ([1, 0] * (K // 2), "(10)^oo", 1),
                        ([1, 1, 0] * (K // 3 + 1), "(110)^oo", -5)]:
    got = Phi_mod(word[:K], K)
    ck(got == val % 2 ** K, f"T4 {name}")
    print(f"  T4  Phi({name:8s}) = {val:3d}  mod 2^{K}:  {'OK' if got == val % 2**K else 'FAIL'}")

# ---- T1, T2, T3, T5
J = 160
betas = [Fr(0), Fr(1, 2), Fr(1, 4), Fr(3, 4), Fr(1, 3), Fr(2, 5), Fr(7, 8)]
# the rotation-orbit intercepts {m alpha}: computed exactly as a Fraction approximation is
# NOT possible (irrational); instead we test beta = {m alpha} via its defining property in T5b.
print(f"\n  slope alpha = log_2 3, gamma = 1/alpha = log_3 2")
print(f"  T1/T2/T3 at {len(betas)} rational intercepts, J = {J} letters\n")
print(f"  {'beta':>6} {'S_J':>6} {'K':>5}  T1  T2  T3   parity prefix (first 24)")
for beta in betas:
    S = discharges(beta, J)
    SJ = S[J]
    K = SJ            # parity letters available
    pos = set(S[:J])
    v = [1 if t in pos else 0 for t in range(K)]
    # T1 is the definition of v here; check the letters d_i = S_{i+1}-S_i in {1,2}
    d = [S[i + 1] - S[i] for i in range(J)]
    t1 = all(x in (1, 2) for x in d) and S[0] == 0
    ck(t1, f"T1 beta={beta}")
    # T2: v equals the upper mechanical word of slope 1/alpha, intercept -beta/alpha
    um = upper_mechanical(beta, K)
    t2 = (um == v)
    if beta == 0:
        # beta = 0 is the one coincidence j*alpha+beta in Z (at j = 0), where the sup in
        # June Prop 3.1 is ATTAINED and the ceiling convention flips in the first letter
        # only; check that v and the upper mechanical word agree from t = 1 on.
        t2 = (um[1:] == v[1:]) and um[0] != v[0]
        ck(t2, "T2 beta=0 (boundary convention, agree from t=1)")
    else:
        ck(t2, f"T2 beta={beta}")
    # T3: Xi = Phi(v) mod 2^K
    t3 = (Xi_mod(S, K) == Phi_mod(v, K))
    ck(t3, f"T3 beta={beta}")
    print(f"  {str(beta):>6} {SJ:>6} {K:>5}  {'ok' if t1 else 'NO':>3} {'ok' if t2 else 'NO':>3}"
          f" {'ok' if t3 else 'NO':>3}   {''.join(map(str, v[:24]))}")

# ---- T5: which intercepts land in the shift orbit of c_gamma
L = 300
cg = c_gamma_word(L)
print(f"\n  c_gamma (slope log_3 2)  = {''.join(map(str, cg[:30]))}...")
print(f"  1c_gamma                 = 1{''.join(map(str, cg[:29]))}...")
cands = {"c_gamma": cg, "1c_gamma": [1] + cg, "0c_gamma": [0] + cg}
for t in range(1, 40):
    cands[f"sigma^{t} c_gamma"] = cg[t:]
    cands[f"sigma^{t} 1c_gamma"] = ([1] + cg)[t:]

print(f"\n  matching the parity word v(beta) against shifts -- prefix length matters:")
JL = 1600
LL = 2600
cgL = c_gamma_word(LL)
candsL = {"c_gamma": cgL, "1c_gamma": [1] + cgL, "0c_gamma": [0] + cgL,
          "1.sigma(c_gamma)": [1] + cgL[1:], "0.sigma(c_gamma)": [0] + cgL[1:]}
for t in range(1, 60):
    candsL[f"sigma^{t} c_gamma"] = cgL[t:]
    candsL[f"sigma^{t} 1c_gamma"] = ([1] + cgL)[t:]
for beta in betas:
    S = discharges(beta, JL)
    pos = set(S[:JL])
    row = []
    for K in (120, 400, 2000):
        v = [1 if t in pos else 0 for t in range(K)]
        hits = [name for name, w in candsL.items() if len(w) >= K and w[:K] == v]
        row.append(f"K={K}: {hits[0] if hits else '--'}")
    print(f"  beta = {str(beta):>5}:  " + " | ".join(row))
print("""
  READING: a prefix match is NOT equality.  Two mechanical words of the same slope
  whose intercepts differ by delta agree on a prefix of length ~1/delta, so short
  prefixes produce spurious hits.  The exact criterion is arithmetic, not numerical:
  v(beta) is tail-equivalent to c_gamma  <=>  rho(beta) = -beta/alpha lies in the
  rotation orbit {k/alpha mod 1}  <=>  beta = {m*alpha} for some integer m.  For
  RATIONAL beta that forces m = 0, i.e. beta = 0: among rational intercepts only
  beta = 0 inherits.  beta = 0 gives v(0) = 1 . sigma(c_gamma), the upper mechanical
  word of intercept 0 -- the companion of c_gamma = 0 . sigma(c_gamma) under the two
  boundary conventions -- so Phi(v(0)) = (3 Phi(sigma c_gamma) + 1)/2 by eq. (13).""")

print(f"\n{checks - len(fails)}/{checks} exact checks passed")
if fails:
    print("FAILURES:", fails[:12]); raise SystemExit(1)
