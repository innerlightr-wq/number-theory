#!/usr/bin/env python3
"""Independent reproduction of the indexing discrepancy (brief section 4).

gamma = [0; (1,4,2)] is the root in (0,1) of 5x^2 + 7x - 9 = 0, i.e. gamma = (sqrt(229)-7)/10.
Floors are computed in pure integer arithmetic:
    floor(j*gamma) = (isqrt(229*j*j) - 7*j) // 10
which is exact because floor((M+f)/10) = M//10 for integer M and 0 < f < 1.
No floating point and no rational surrogate anywhere.
"""
from math import gcd, isqrt

D, B, C = 229, 7, 10          # gamma = (sqrt(D) - B)/C

def fl(j):                     # exact floor(j*gamma)
    return (isqrt(D*j*j) - B*j)//C

# --- sanity: the continued fraction of gamma, from its own floors -----------------
def cf_of_quadratic(n_terms=12):
    # x_0 = gamma; a_i = floor(x_i); x_{i+1} = 1/(x_i - a_i), all in Z[sqrt(D)]/C form
    # represent x = (p*sqrt(D) + r)/s exactly
    p, r, s = 1, -B, C
    out = []
    for _ in range(n_terms):
        a = (p*isqrt(D) + r)//s if p > 0 else None
        # exact floor of (p sqrt D + r)/s with p,s>0
        a = (isqrt(D*p*p) + r)//s
        out.append(a)
        # x - a = (p sqrt D + r - a s)/s ; invert: s/(p sqrt D + (r - a s))
        r2 = r - a*s
        den = D*p*p - r2*r2            # rationalise
        p, r, s = s*p, -s*r2, den
        g = gcd(gcd(abs(p), abs(r)), abs(s))
        p, r, s = p//g, r//g, s//g
        if s < 0: p, r, s = -p, -r, -s
    return out

a = cf_of_quadratic(14)
print("continued fraction of gamma from exact floors:", a[:13], "   (expect [0,1,4,2,1,4,2,...])")
assert a[:7] == [0,1,4,2,1,4,2], a[:7]

# convergents
pnum, qden = [0,1], [1,0]
P, Q = [], []
for ai in a:
    pnum.append(ai*pnum[-1] + pnum[-2]); qden.append(ai*qden[-1] + qden[-2])
    P.append(pnum[-1]); Q.append(qden[-1])
print("convergents p_k/q_k:", [f"{p}/{q}" for p,q in zip(P,Q)][:9])
lev = [(p,q) for p,q in zip(P,Q) if q in (74,75)]
print("levels with q in {74,75}:", lev)

p_k, q_k = next((p,q) for p,q in zip(P,Q) if q == 75)
print(f"\nthe convergent at this level is {p_k}/{q_k}  (the brief says 61/75, not 74)")

# --- the two words ----------------------------------------------------------------
w_bug  = [fl(j+1) - fl(j) for j in range(0, q_k)]      # j starts at 0  -> this is 0 c_gamma
w_true = [fl(j+1) - fl(j) for j in range(1, q_k+1)]    # j starts at 1  -> c_gamma
print(f"\nj>=0 word: length {len(w_bug)},  ones = {sum(w_bug)},  first 12 = {w_bug[:12]}")
print(f"j>=1 word: length {len(w_true)}, ones = {sum(w_true)}, first 12 = {w_true[:12]}")
print("the j>=0 word is the j>=1 word with a 0 prepended:", w_bug[1:] == w_true[:-1])

def shadow_numerator(W):
    k = sum(W); c = 0; seen = 0
    for i, b in enumerate(W):
        if b: seen += 1; c += 3**(k-seen) * 2**i
    return c, k

for tag, W in (("j>=0 (published script)", w_bug), ("j>=1 (standard c_gamma)", w_true)):
    cw, kk = shadow_numerator(W)
    wall = 2**len(W) - 3**kk
    g = gcd(cw, abs(wall))
    print(f"\n{tag}:  ones kappa = {kk}")
    print(f"   c_W      = {cw}")
    print(f"   2^{len(W)} - 3^{kk} = {wall}")
    print(f"   gcd      = {g}")

cw_b,_ = shadow_numerator(w_bug); cw_t,kt = shadow_numerator(w_true)
g_b = gcd(cw_b, abs(2**q_k - 3**sum(w_bug))); g_t = gcd(cw_t, abs(2**q_k - 3**kt))
print(f"\nRESULT: wrong indexing gcd = {g_b}   correct indexing gcd = {g_t}")
print("brief's claim (60 ones / gcd 10177 vs 61 ones / gcd 1):",
      sum(w_bug)==60 and g_b==10177 and sum(w_true)==61 and g_t==1)
