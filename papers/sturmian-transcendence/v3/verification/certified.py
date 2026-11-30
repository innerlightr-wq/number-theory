"""Certified continued-fraction machinery for Sturmian slopes.

certified_floor(j, a) returns floor(j*gamma) with a PROOF-GRADE bracket:
gamma lies strictly between consecutive convergents p_n/q_n, p_{n+1}/q_{n+1};
we deepen n until floor(j*lo) == floor(j*hi), which forces j*gamma in [m, m+1).
No floating point, no fixed-depth truncation.
"""
from fractions import Fraction as Fr
from math import gcd

def cf_digits(pre, per, n):
    """The first n partial quotients a_1..a_n of [0; pre, (per)]."""
    a = list(pre)
    while len(a) < n:
        a.extend(per)
    return a[:n]

def convergents(a):
    """p_k/q_k for gamma = [0; a_1, a_2, ...]; returns parallel lists from k=0 (=0/1)."""
    p, q = [0, 1], [1, 0]          # p_{-1}=0,q_{-1}=1 ; p_0=1? -- use the 0/1,1/0 seed
    P, Q = [0], [1]                # k=0 : 0/1
    pm1, qm1, p0, q0 = 1, 0, 0, 1  # [0;] = 0/1 with predecessor 1/0
    for ai in a:
        pn = ai*p0 + pm1
        qn = ai*q0 + qm1
        pm1, qm1, p0, q0 = p0, q0, pn, qn
        P.append(p0); Q.append(q0)
    return P, Q

def _brackets(a):
    P, Q = convergents(a)
    return P, Q

def certified_floor_factory(pre, per, maxdepth=4000):
    """Return (floor_fn, P, Q) where floor_fn(j) is a certified floor(j*gamma)."""
    state = {"n": 40}
    def ensure(n):
        if n > state["n"]:
            state["n"] = n
        a = cf_digits(pre, per, state["n"])
        P, Q = convergents(a)
        return P, Q
    P, Q = ensure(40)
    cache = {"P": P, "Q": Q}
    def fl(j):
        if j == 0: return 0
        while True:
            P, Q = cache["P"], cache["Q"]
            n = len(P) - 1
            # gamma strictly between P[n-1]/Q[n-1] and P[n]/Q[n]
            x1 = Fr(P[n-1], Q[n-1]); x2 = Fr(P[n], Q[n])
            lo, hi = (x1, x2) if x1 < x2 else (x2, x1)
            m_lo = (j*lo.numerator)//lo.denominator
            m_hi = (j*hi.numerator)//hi.denominator
            if m_lo == m_hi:
                return m_lo
            if state["n"] >= maxdepth:
                raise RuntimeError(f"bracket did not certify floor({j}*gamma) by depth {maxdepth}")
            newn = min(maxdepth, state["n"]*2)
            state["n"] = newn
            a = cf_digits(pre, per, newn)
            cache["P"], cache["Q"] = convergents(a)
    return fl, cache

def char_word(pre, per, L, start=1):
    """The characteristic word c_gamma(j) = floor((j+1)g)-floor(jg) for j = start..start+L-1.
    start=1 is the standard convention; start=0 is the defective one (prepends a 0)."""
    fl, cache = certified_floor_factory(pre, per)
    w = [fl(j+1) - fl(j) for j in range(start, start+L)]
    return w, cache

def shadow_numerator(W):
    k = sum(W); c = 0; seen = 0
    for i, b in enumerate(W):
        if b:
            seen += 1
            c += 3**(k-seen) * 2**i
    return c, k

def shadow_gcd(W):
    c, k = shadow_numerator(W)
    den = 2**len(W) - 3**k
    return gcd(c, abs(den)), c, den, k
