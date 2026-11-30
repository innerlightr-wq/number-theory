# Hexagon V3 verification suite

Exact arithmetic throughout. **No floating-point number decides any inequality**, and no
uncertified continued-fraction truncation is used anywhere.

## How floors are certified

Three independent mechanisms, by slope type:

1. **Quadratic irrationals** — exact integer arithmetic. For `γ = [0;(1,4,2)]`, which is the
   root of `5x² + 7x − 9` in `(0,1)`, i.e. `γ = (√229 − 7)/10`:

       ⌊jγ⌋ = (isqrt(229·j²) − 7·j) // 10

   valid because `⌊(M+f)/10⌋ = M//10` for integer `M` and `0 < f < 1`. See `repro_indexing.py`,
   which also recomputes the continued fraction *from these floors* and checks it against
   `[0,1,4,2,1,4,2,…]`.

2. **Any slope given by its continued fraction** — certified convergent brackets
   (`certified.py`). `γ` lies strictly between consecutive convergents `p_n/q_n`, `p_{n+1}/q_{n+1}`;
   the depth is doubled until `⌊j·lo⌋ = ⌊j·hi⌋`, which **forces** `jγ ∈ [m, m+1)` and hence the
   floor. This terminates because `γ` is irrational, so `jγ` is never an integer. This replaces
   the published scripts' `int()` applied to a fixed-depth `Fraction` truncation.

3. **γ = log₃2** — exact power comparisons. Every comparison reduces to an exact rational
   comparison, `U·γ < V ⟺ 2^U < 3^V`, and `⌊j log₃2⌋ = max{m ≥ 0 : 3^m ≤ 2^j}`. No
   transcendence estimate and no high-precision arithmetic is needed. The convergents are
   obtained as best-approximation records and then **certified** by checking unimodularity of
   every adjacent pair. See `depth_log32.py`, `hensel.py`.

## Running

    PY=python3 ./run_all.sh

Python 3.11+, standard library only (`fractions`, `math`, `decimal`). No third-party packages.
Logs land in `../logs/`. `falsify_gcd.py` is the slowest (a few minutes); the rest are seconds.

## What each script establishes

| script | brief § | establishes |
|---|---|---|
| `certified.py` | 4, 12 | the certified-bracket floor machinery; imported by others |
| `repro_indexing.py` | 4 | independent reproduction of the discrepancy: convergent `61/75`, 60 ones / gcd **10177** under `j ≥ 0`, 61 ones / gcd **1** under `j ≥ 1` |
| `audit_scan.py` | 4, 12 | the published 12-slope scan (`QMAX = 2200`) re-run in **both** indexings: 12 nonunit gcds vs **0**. Prints all twelve negative controls |
| `count_levels.py` | 4 | resolves V4 §7.5's "14": `k≥0` → 146 levels/14, `k≥1` → 134/14, `k≥2` (the published range) → **122/12**; the two extras are the `κ = 0` all-zeros levels |
| `verify_sec7.py` | 5, 12 | Lemmas 7.3–7.5 and Theorem 7.6 in **both** alphabets, all coprime `0<p<q<160`: **2 494 305** exact checks, including eq. (21) at every factorisation and the valuation-alphabet commutator `−2^{S(V)−1}3^{L(U)−1}` |
| `verify_ls.py` | 2, 3, 12 | López–Stoll (10), Lemma 14, Def. 16, **Lemma 19**, `gcd(P_k,Q_k)=1`, `v₂(R_{k+1}−R_k)=q_k+q_{k+1}−1`, `m_{p/q}=1z0` with `z` palindromic, `W_k` a rotation of it, `S_k = (3R_k+1)/2`, reduced denominator `|2^{q_k}−3^{p_k}|`, and the adjacent determinant **exactly** `2^{q_k+q_{k+1}−2}` — 9 slopes, `q_k ≤ 1500`, largest level `q_k = 1186` |
| `depth_log32.py` | 4, 12 | the depth law at `γ = log₃2`, exactly: correct indexing 6/6, buggy 1/6; prints both sequences |
| `dichotomy.py` | 6, 7, 12 | `λ, Λ, A, Θ, 1+F(λ)`, region (20) membership for 14 slopes; `2 − log₂3 = 0.415037… > 0`; and the corrected-scan deviation `−2.010 log₂ q_k` |
| `hensel.py` | 9 (issue 6) | Hensel-digit factor complexity of `Φ(c_{log₃2})` from 25 779 certified digits, with the coupon-collector comparison |
| `lincomb.py` | 9 (issue 5) | Prop. 5.1 exactly for `N = 1..47`; `v₂(Ξ−Ξ_N) = S_N` for `N = 1..45`; best lattice-combination exponent **1.684597** vs **0.950642** and a threshold of 2 |
| `verify_v3rev.py` | revision | the material added or changed in the corrective revision: the three carry identities `c_{1M0}`, `c_{M01}`, `c_{M10}`; `S_k=(3R_k+1)/2` in **both** cases separately, with the count of levels at which `v_k` is / is not the `1c_γ` prefix (36 / 40); the **SIGNED** adjacent determinant and the failure of the unsigned form; `gcd(c_{W_k},Δ_k)=1` from the determinant alone; `Λ ≥ 1+√2` and `ice > 2A` at 8 non-noble slopes; `Λ ≥ 7 ⟹` region, with `sup 2A/(2−A)−1 = 6.6376833586 < 7` |
| `review_check.py` | revision | the three reviewer counterexamples, reproduced independently: the sign error at `log₃2` (unsigned determinants 6, 330, 27531606 vs signed −8, 512, −33554432, with `sgn Δ_k` alternating); `[0;1,10,(2)]` failing the region though non-noble, with the exact certification; and the `N=8` truncation-combination crossing `829/39`, exponent 2.68173159, `2²⁶ > 829²` |
| `falsify_gcd.py` | 5 | falsification sweep against `gcd = 1`: 210 convergent levels over 19 slopes to `q_k ≤ 20000`; **every** rotation of **every** Christoffel word with `q ≤ 64` (54 066); 4 229 rotations at the 25 smallest walls. **58 505 tests, 0 counterexamples** |

## Evidence status

- **Proved** (independent of these scripts): the López–Stoll determinant and its telescoping
  induction; `gcd(P_k,Q_k)=1`; `S_k = (3R_k+1)/2`; `W_k` a Christoffel rotation; Theorem 7.6 and
  the lemmas behind it; the shadow-height law; the depth law and the exact adjacent determinant;
  the bounded-type dichotomy; the exactness on region (20). The scripts **confirm** these.
- **Numerical evidence only** (not proof): `falsify_gcd.py`'s sweep beyond the proved range;
  the Hensel-complexity census — which *proves* only that the digit word is not Sturmian and
  admits no bound `Cn` with `C < 186.2`, the coupon-collector comparison being heuristic since
  overlapping windows are not independent trials; the lattice-combination ceiling of
  `lincomb.py`, which is a bounded search and **not** an impossibility result (see its
  regression fixture, which exhibits a crossing outside the box); and the region table's
  `λ, Λ`, exact for the eventually periodic slopes listed but read off a late period of the
  limit cycle rather than symbolically.

> **A caution this suite earned the hard way.** A sign error in the printed adjacent-determinant
> proposition survived 2.49 million exact checks, because `verify_ls.py` builds the shadow as
> `Fraction(phi(W), 2**q - 3**p)` and `Fraction` normalises the sign **into the numerator**: the
> script was computing the signed object while the manuscript described the unsigned one. When a
> script and a statement are not demonstrably the same object, the checks prove nothing about the
> statement. `verify_v3rev.py` now tests the signed and unsigned forms **separately**, so the
> discrepancy would be caught.
