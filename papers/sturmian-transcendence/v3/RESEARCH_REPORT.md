# Hexagon V3 — Research Report (in progress)

Elias De Jesús · investigation opened 2026-11-30
Branch `research/hexagon-v3` in `~/scratch/hexagon-v3-2026-11-30/repo` (clone of
`innerlightr-wq/number-theory`, HEAD `b67d8f2`). `main` untouched.

## Source identification (brief §1)

| file | actual title / identity | pages |
|---|---|---|
| `~/Downloads/2611.00108v2.pdf` | Hexagon paper **v2**, arXiv `2611.00108v2`; critical slope γ\* = (3+√5)/(4log₂3) = 0.8258977… | 21 |
| `~/Downloads/j13 (2).pdf` | **López & Stoll**, *The 3x+1 conjugacy map*, INTEGERS **9** (2009) 141–162, #A13 | 22 |
| `~/Downloads/DeJesus_Exact_2Adic_…_v4 (4).pdf` | **Exact 2-adic Exponents and the Critical Realizer Edge, Version 4**; sha256 `9a81468c…` matches the locally built V4 | 34 |

V4 is local-only and **not deposited** (concept DOI 10.5281/zenodo.24426773; V3 is
doi:10.5281/zenodo.24451103).

---

## §4 The computational error — INDEPENDENTLY REPRODUCED

**Root cause.** Two of the nine published verification scripts build the characteristic
word from `j = 0`:

- `verification/gcd_scan.py:49` — `c = [int((j+1)*gam) - int(j*gam) for j in range(L)]`
- `verification/above_beta.py:45` — same expression inside `char_word`

Since `⌊γ⌋ = 0`, the `j = 0` term contributes a spurious leading letter `0`, so these
scripts work with `0·c_γ`, not `c_γ`. The remaining scripts are correct:
`enriched.py:51`, `shadows.py:151`, `audit.py:64` all index from `j = 1`.

**Reproduction with certified arithmetic.** γ = [0;(1,4,2)] is the root in (0,1) of
5x²+7x−9, i.e. γ = (√229 − 7)/10, so floors are exact integers:

    ⌊jγ⌋ = (isqrt(229 j²) − 7j) // 10

(valid because ⌊(M+f)/10⌋ = M//10 for integer M and 0 < f < 1). No floating point and
no fixed-depth rational surrogate. Recomputing the continued fraction *from these floors*
returns [0,1,4,2,1,4,2,…], and the convergents are

    0/1, 1/1, 4/5, 9/11, 13/16, **61/75**, 135/166, 196/241, …

| indexing | length | ones κ | wall | gcd |
|---|---|---|---|---|
| `j ≥ 0` (published) | 75 | **60** | 2⁷⁵ − 3⁶⁰ | **10177** |
| `j ≥ 1` (standard `c_γ`) | 75 | **61** | 2⁷⁵ − 3⁶¹ | **1** |

This confirms the brief's figures exactly. 10177 is prime.

**Three further defects in the published narrative, beyond the indexing.**

1. `gcd_scan.py`'s closing text places the 10177 gcd "at a level with q_k = 74". The
   script's own convergent array for this slope is `[1,1,5,11,16,75,166,…]`; the word
   hashed has length **75**. The "74" is the length-74 prefix of `c_γ` that the spurious
   leading `0` displaces — the convergent denominator 74 does not exist for this slope.
2. The same text asserts the gcds are "in this scan always a single prime". False even
   in its own indexing: `781 = 11·71` and `451 = 11·41` both occur (slope `[0;(1,1,4)]`,
   k = 5 and k = 11).
3. `above_beta.py`'s PART 1 remark — "0 except for `[0;(1,5)]` at k = 7, where the gcd is
   7 and h_k dips 3.18 below A·q_k" — is in the contaminated path and is likewise an
   artefact. PART 2 of that script uses only convergents and is **unaffected**.

**Full re-run of the published scan in both indexings** (certified brackets:
γ bracketed between consecutive convergents, depth doubled until `⌊j·lo⌋ = ⌊j·hi⌋`,
which forces the floor; see `certified.py`). Published `SLOPES`, `QMAX = 2200`:

| | nonunit gcds | largest |
|---|---|---|
| `j ≥ 0` (published) | **12** | 10177 |
| `j ≥ 1` (correct) | **0** | 1 |

The twelve artefacts are retained as **negative controls** in
`audit_scan.py` (slope, k, q_k, gcd, κ): `[0;(1)]` k=5 q=8 g=7 · k=9 q=55 g=23 ·
k=15 q=987 g=5; `[0;(1,1,2)]` k=5 q=12 g=37 · k=11 q=456 g=13; `[0;1,3,(1)]` k=15
q=1741 g=5; `[0;(1,5)]` k=7 q=329 g=7; `[0;(1,1,4)]` k=5 q=20 g=781 · k=7 q=111 g=7 ·
k=11 q=2040 g=451; `[0;1,1,(1,2)]` k=9 q=153 g=7; `[0;(1,4,2)]` k=5 q=75 g=10177.

**Consequence.** The "obstruction to (H)" reported in V3 — a prime 10177 dividing both
`c_W` and the wall, exceeding the `log₂(3q_k)` allowance of eq. (10) — does not exist.
It was an artefact of hashing a non-characteristic word against the wall of a
non-convergent exponent pair.

### Falsification attempt against gcd ≡ 1 (numerical, not proof)

| part | scope | tests | nonunit gcds |
|---|---|---|---|
| A | characteristic prefixes at convergent lengths, 19 slopes incl. large partial quotients and unbounded type, q_k ≤ 20000 | 210 levels | 0 |
| B | **every** rotation of **every** Christoffel word, q ≤ 64 | 54066 | 0 |
| C | rotations at the 25 exponent pairs with smallest `|2^q − 3^p|` relative to 2^q (down to `log₂|wall| − q = −8`, at 53/84) | 4229 | 0 |

Total 58505 tests, zero counterexamples. Numerical evidence only.

---

## §5 The shadow-height law — PROOF AUDITED, HOLDS

V4 §7.3 already proves what V3 left open. I audited the chain symbolically and
re-verified it numerically; it is correct.

**Concatenation identity** `c_uv = 3^{κ(v)} c_u + 2^{|u|} c_v`. Immediate from
`c_w = Σ_{i: w_i=1} 2^i 3^{#{i'>i : w_{i'}=1}}`: a one inside `u` keeps its position and
gains exactly `κ(v)` to its suffix count; a one inside `v` keeps its suffix count and
shifts position by `|u|`. (Classical; inherited, per V4, from [19] and in the valuation
picture from [13].)

**Lemma 7.4 (rotation invariance), eq. (21)**
`2^{|A|} c_BA − 3^{κ(A)} c_AB = (2^q − 3^κ) c_A`.
Expanding both concatenations, the two `c_B` terms cancel identically and the `c_A`
terms leave `2^{|A|+|B|} − 3^{κ(A)+κ(B)}`. For `κ ≥ 1` the wall is odd (3^κ is odd) and
`≢ 0 (mod 3)` (it is `≡ 2^q`), so `2^{|A|}` and `3^{κ(A)}` are units modulo every divisor
of it; hence `d | c_AB ⟺ d | c_BA`. Every rotation is `BA` for some split `w = AB`, so
one application suffices — the "transitivity along the orbit" clause is not needed.
The `κ = 0` caveat is correctly isolated and correctly disposed of.

**Lemma 7.3 (adjacent swap).** With Farey data `p q_− − q p_− = 1`, `p_+ q − p q_+ = 1`,
`q_−+q_+ = q`, `p_−+p_+ = p`: `S_{q_−}(X) = p_−`, hence
`S_j(VU) = ⌊(j+q_−)p/q⌋ − p_− = ⌊(jp+1)/q⌋`. This differs from `S_j(X) = ⌊jp/q⌋`
exactly when `q | jp+1`, i.e. `j ≡ −p^{-1} ≡ −q_− ≡ q_+ (mod q)` — a **single** index in
`1 ≤ j < q`. Differencing the partial sums gives `+1` at `q_+−1` and `−1` at `q_+`, which
over {0,1} forces `X = …01…` against `VU = …10…`. Finally
`(q_+−1)p/q = p_+ − (1+p)/q` with `0 < (1+p)/q ≤ 1`, so `⌊(q_+−1)p/q⌋ = p_+−1` and the
suffix after the swapped pair carries `p − (p_+−1) − 1 = p_−` ones.

**Lemma 7.5 (carry commutator)** `c_UV − c_VU = 2^{q_+−1} 3^{p_−}`. The ones of the
common suffix `R` are unmoved with unchanged suffix counts; the ones of the common prefix
`P` keep their suffix counts because the swapped pair contains exactly one `1` either
way; the pair contributes `2^{q_+}3^{p_−}` against `2^{q_+−1}3^{p_−}`. Degenerate case
`q_+ = 1` (so `P` empty) is fine.

**Theorem 7.6.** `d := gcd(c_X, |2^q−3^p|)` divides `c_UV` and, by Lemma 7.4, `c_VU`;
hence `d` divides `2^{q_+−1}3^{p_−}`. But `d` divides the wall, which is coprime to 6.
So `d = 1`. ∎

The argument is a genuine two-line arithmetic separation: the commutator is
`{2,3}`-smooth while the wall is a unit at 2 and 3. It uses **no** determinant, **no**
resultant, and nothing from [10, Cor. 4.2] — V4's disclaimer on that point is accurate.

**Verification.** `verify_sec7.py`, all coprime `0<p<q<160` (7741 pairs):

| statement | checks | result |
|---|---|---|
| Lemma 7.3, every identity incl. `S_j(VU) = ⌊(jp+1)/q⌋` for all `0≤j≤q` | 7741 pairs | exact |
| Lemma 7.4 eq. (21), **every** factorisation `w=AB` | 831435 | exact |
| Lemma 7.5 commutator | 7741 | exact |
| Theorem 7.6, parity alphabet, all rotations | 823694 | gcd = 1 |
| Theorem 7.6, valuation alphabet, all rotations | 823694 | gcd = 1 |

Total **2 494 305** checks, no failures.

**On the parameter dictionary.** The valuation clause reads
`C(UV) − C(VU) = −2^{p_+−1} 3^{q_−−1}`, whose 3-exponent (`q_−−1`) is *not* the mirror of
the parity 3-exponent (`p_−`, with no `−1`). This is correct, not a typo: in parity the
3-exponent is `κ(R) = p_−`, which absorbs the `−1` because the swapped pair holds one
`1`; under the dictionary (3-exponent ↔ length) its image is `L(R) = L(U) − 1 = q_−−1`.
I confirmed the formula, including the sign reversal, on all 7741 pairs. The recovered
definition is `C(D) = Σ_{i=1}^{L} 3^{L−i} 2^{d_1+⋯+d_{i−1}}` (so `C(122)=23`,
`C(212)=29`, matching V4's worked example).

Note also that the valuation wall is `2^{S} − 3^{L} = 2^{q+p} − 3^{q}` on the same
underlying binary word, a **different** wall from the parity `2^q − 3^p`. The valuation
clause is therefore a second theorem, not a restatement of the first.

**Scope, stated honestly.** Theorem 7.6 concerns a *single* Christoffel period and its
rotations. V4 Proposition 6.1 exhibits *products* of Christoffel blocks whose gcd grows
exponentially; the two are consistent and Theorem 7.6 does **not** resolve V4's Problem 1.

---

## §2 The López–Stoll determinant, from the primary source

Source: **Josefina López & Peter Stoll, "The 3x+1 conjugacy map over a Sturmian word",
INTEGERS 9 (2009), 141–162, #A13** (received 12/1/08, revised 2/25/09, accepted 3/5/09).
All statements below were read in the published text, not from secondary citation.

### Their conventions (§1, p. 143) — and why there is no error in them

López–Stoll are explicit, and correct:

- `c_α := ⌊(j+1)α⌋ − ⌊jα⌋ = ⌈(j+1)α⌉ − ⌈jα⌉` for **j = 1, 2, 3, …**, with the printed
  warning "*Note that here j ≠ 0*";
- `0c_α = ⌊(j+1)α⌋ − ⌊jα⌋` for j = 0, 1, 2, … — the **lower** mechanical word;
- `1c_α = ⌈(j+1)α⌉ − ⌈jα⌉` for j = 0, 1, 2, … — the **upper** mechanical word `= m_α`.

The three differ only in the j = 0 letter, and the `0`/`1` distinction is **floor versus
ceiling**, not an off-by-one. Their Theorem 1 computes `Φ(1c_α)` and uses ceilings.

> *Caution for anyone re-reading the PDF mechanically:* `pdftotext` renders `⌊ ⌋` as
> `+ ,` and `⌈ ⌉` as `- .`, so Theorem 1 appears to use floors. It does not.

The three shadows are related by explicit Möbius maps, stated on p. 144:

    Φ(c_α) = (3Φ(1c_α) + 1)/2,        Φ(0c_α) = 3Φ(1c_α) + 1.

**Attribution consequence.** The `j = 0` defect in `gcd_scan.py` and `above_beta.py` is
**not** inherited from López–Stoll. It is local to those two scripts.

### The machinery (§3, pp. 150–155)

- **Definition 10.** `M₂ = {m_x : m_x = ⌈(j+1)x⌉−⌈jx⌉, j ≥ 0, 0 < x ≤ 1}`. For `x = p/q`,
  `m_{p/q}` is the **Christoffel word**, length q, height p: "*It always starts with 1 and
  ends with 0, and thus m_{p/q} = 1z0*", with `z` palindromic, `ℓ(z)=q−2`, `h(z)=p−1`.
- **Lemma 11.** The positions of the ones are `d_i = ⌈i/x⌉`.
- **Lemma 12.** `Φ(m_{p/q}) = 3^p/(2^q−3^p) · Σ_{i=0}^{p−1} 3^{−(1+i)} 2^{⌈iq/p⌉}`.
- **Definition 13** (Halbeisen–Hungerbühler [5]). `φ(ε)=0`, `φ(w0)=φ(w)`,
  `φ(w1)=3φ(w)+2^{ℓ(w)}`; equivalently **(7)** `φ(w) = Σ_{i=0}^{h−1} 3^{h−1−i} 2^{d_i}`;
  and **(8)** `φ(uv) = 3^{h(v)}φ(u) + 2^{ℓ(u)}φ(v)`.
- **Lemma 14.** `Φ(m_{p/q}) = φ(m_{p/q})/(2^q − 3^p)`.
  (In the PDF a footnote marker `3` sits after `φ(m_{p/q})`; it is **not** a factor of 3.
  I re-derived the lemma from Lemma 12 and (7) to confirm this: the sum in Lemma 12 is
  `3^{−p}φ`, which cancels the leading `3^p`.)
- **Lemma 15.** `v_k := m_{p_k/q_k}` (k ≥ 2), `v_0 := 0`, `v_1 := 1 0^{a_1−1}`;
  `m_α = 1c_α = lim v_k`, with `v_{k+1} = v_k^{a_{k+1}} v_{k−1}` (k odd),
  `v_{k−1} v_k^{a_{k+1}}` (k even). Attributed to Lothaire, Exercise 2.2.10.
- **Definition 16.** `g(p/q) = (1/3)·2^{q−1}/(3^p − 2^q)`.
- **(9)–(10).** The sequence `Φ(v_k) + g(p_k/q_k)` (k even), `Φ(v_k)` (k odd) also tends to
  `Φ(m_α)`; its terms written over a common form give `−P_k/Q_k` with
  `P_k = 3φ(v_k) − 2^{q_k−1}`, `Q_k = 3(3^{p_k}−2^{q_k})` for even k and
  `P_k = φ(v_k)`, `Q_k = 3^{p_k}−2^{q_k}` for odd k.
- **Lemma 17.** `lim Φ(v_k) = −lim P_k/Q_k = Φ(m_α)`. Write `R_k := −P_k/Q_k`.
- **Lemma 18 / (11)–(12).** `P_{k+1} = B_{k+1}P_k + A_{k+1}P_{k−1}` and likewise for Q,
  with `B_{k+1} = 3^{(−1)^{k+1}}3^{p_{k−1}}c_k`, `A_{k+1} = 2^{q_{k+1}−q_{k−1}}`,
  `c_k = (3^{p_k a_{k+1}} − 2^{q_k a_{k+1}})/(3^{p_k} − 2^{q_k})`.
- **Lemma 19.** `P_{k+1}Q_k − P_kQ_{k+1} = (−1)^{k+1} 2^{q_{k+1}+q_k−1}` (k ≥ 0).
- **Lemma 20 / Theorem 1 / Corollary 2.** The telescoped series and its generalized
  continued fraction.
- **Lemma 21.** The tail form of the series starting at level k.

### What I verified, and the one gap I filled

**Lemma 19 holds exactly**, in the form the brief states. López–Stoll write "*We omit the
induction*"; it is two lines. From (12),

    D_k := P_{k+1}Q_k − P_kQ_{k+1} = −A_{k+1} D_{k−1},    A_{k+1} = 2^{q_{k+1}−q_{k−1}},

with `D_0 = P_1Q_0 − P_0Q_1 = −2^{q_1}`. Hence `D_k = (−1)^{k+1} 2^{E_k}` with

    E_k = q_1 + Σ_{j=1}^{k}(q_{j+1} − q_{j−1}) = q_1 + (q_{k+1}+q_k) − (q_0+q_1)
        = q_k + q_{k+1} − 1,

using `q_0 = 1`. The sum telescopes because `Σ_{j=1}^k q_{j+1} − Σ_{j=1}^k q_{j−1}`
collapses to `q_k + q_{k+1} − q_0 − q_1`.

**Exact coprimality — a corollary López–Stoll do not state.** Every `Q_k` is odd
(`3^{p_k}` is odd and `2^{q_k}` is even, and the extra factor is 3). Now `gcd(P_k,Q_k)`
divides `D_k = ±2^{q_k+q_{k+1}−1}` and also divides the odd number `Q_k`, so

    gcd(P_k, Q_k) = 1    for every k.

The López–Stoll approximants are therefore **automatically in lowest terms**, and
`H(R_k) = max(|P_k|,|Q_k|)` exactly. This is immediate but, so far as I can see, not
recorded in the 2009 paper.

**Lemma 21 is a corollary of Lemma 19**, not an independent input. Since

    R_{k+1} − R_k = −(P_{k+1}Q_k − P_kQ_{k+1})/(Q_kQ_{k+1})
                  = −(−1)^{k+1} 2^{q_k+q_{k+1}−1}/(Q_kQ_{k+1})

with `Q_kQ_{k+1}` odd, we get `v₂(R_{k+1}−R_k) = q_k+q_{k+1}−1` exactly. Because
`q_k+q_{k+1}` is strictly increasing, the later differences have strictly larger valuation,
so the j = 0 term of Lemma 21's tail dominates and

    v₂(Φ(1c_α) − R_k) = q_k + q_{k+1} − 1.

### Scope discipline (brief §1 and §11)

§3 of the 2009 paper — Definitions 10, 13, 16, Lemmas 11–21, Theorem 1, Corollary 2 — is
2-adic and is what I use. §4 of the *same* paper moves to the real-valued `Φ_ℝ` and opens
with "*Using the absolute value as the norm, the proof of Lemma 12 fails*"; its
devil's-staircase results (Definition 22, Lemmas 23–25, Definition 26, Lemma 27) are a
separate development, and §5 records that for slopes below `log 2/log 3` even Lemmas 12,
14, 24 and 25 fail in ℝ. **Nothing downstream of mine uses any real-to-2-adic transfer**,
and in particular nothing uses the disputed 2021 López–Stoll theorem
(see `lopez-stoll-2021-transfer-refuted`: the real→2-adic step is invalid).

---

## §3 Corrected approximants from characteristic-word shadows

Let `α` be irrational, `p_k/q_k` its convergents, and `W_k` the length-`q_k` prefix of the
**characteristic** word `c_α` (indices `j ≥ 1`). Set

    S_k := Φ(W_k^∞) = c_{W_k}/(2^{q_k} − 3^{p_k})          (Lemma 14, with φ = c).

**(i) `S_k = (3R_k + 1)/2`.** Verified exactly at all 74 levels tested.

> **Corrected after review.** My original one-line justification — that `W_k` and `v_k` are the
> length-`q_k` prefixes of `c_α` and `1c_α` — is **wrong in its second half**: at a *lower* (even)
> convergent the length-`q_k` prefix of `1c_α` is `1M1`, not `v_k = 1M0`. Measured, `v_k` is that
> prefix at only **36 of 76** levels. The identity is true but needs a two-case proof: with
> `Δ = 2^q − 3^p`, `C = c_M` and `κ(M) = p−1`,
> `c_{1M0} = 3^{p−1}+2C`, `c_{M01} = 3C+2^{q−1}`, `c_{M10} = 3C+2^{q−2}`, and then
> `(3R_k+1)/2 = c_{M01}/Δ` at upper convergents, `= c_{M10}/Δ` at lower ones. All three carry
> identities and both branches verified at 76 levels (`verify_v3rev.py`). See `ERRATA_V3.md` §F2.

**(ii) `W_k` is a cyclic rotation of `m_{p_k/q_k}`.** Verified at all 74 levels.
Structurally: `m_{p/q} = 1z0` is the upper Christoffel word and the lower one is `X(q,p) = 0z1`
with the same palindromic `z`; `1z0` is the rotation of `0z1` by one letter, and `W_k` is
another rotation of the same conjugacy class. **Hence Theorem 7.6 applies to `W_k`.**

**(iii) `S_k` is already in lowest terms, with reduced denominator exactly
`|2^{q_k} − 3^{p_k}|`.** This is Theorem 7.6 via (ii); verified at all 74 levels.
It is the content of the shadow-height law: `h_k := log₂H(S_k) = A(γ)q_k + O(log q_k)`,
because `log₂|2^{q_k}−3^{p_k}| = q_k + O(1)` when `γ < log₃2` and
`= p_k log₂3 + O(1) = γq_k log₂3 + O(1)` when `γ > log₃2`, i.e. `A(γ)q_k + O(1)` in both
cases, with `A(γ) = max(1, γ log₂3)`.

**(iv) The adjacent determinant — PROVED, and exact.** Put `Δ_k = 2^{q_k} − 3^{p_k}`, so that
`S_k = c_{W_k}/Δ_k`. Then

    c_{W_{k+1}} Δ_k − c_{W_k} Δ_{k+1} = (−1)^k 2^{q_k + q_{k+1} − 2},

and in the reduced form `S_k = N_k/D_k` one has `D_k = |Δ_k|` and **`N_k = sgn(Δ_k)·c_{W_k}`**,
whence `N_{k+1}D_k − N_kD_{k+1} = ±2^{q_k+q_{k+1}−2}`.

> **The sign is essential, and I originally omitted it.** `c_{W_k} > 0` always, while `Δ_k < 0` at
> upper convergents — at `γ = log₃2` the sign alternates at *every* level. Taking `N_k = c_{W_k}`
> unsigned represents the wrong rational and destroys the identity: at `log₃2` the unsigned
> determinants are `6` and `330`, neither a power of 2, against the signed `−8 = ±2³` and
> `512 = 2⁹`. My verification script was computing the signed object all along, because Python's
> `Fraction` normalises the sign into the numerator — so the checks passed while the printed
> statement was false. This is the sharpest lesson of the review. See `ERRATA_V3.md` §F1.

A consequence I had missed: this determinant follows from López–Stoll's Lemma 19 and the two-case
identification **with no coprimality input**, and `gcd(c_{W_k}, Δ_k) = 1` then falls out, a common
divisor dividing a power of 2 and dividing the odd `Δ_k`. So the coprimality the exponent argument
needs is a corollary of the 2009 determinant, and Theorem 7.6 is a strictly *more general*
statement rather than a necessary input — every rotation of every Christoffel word, against two of
`q` here.

*Proof.* By (i), `S_{k+1} − S_k = (3/2)(R_{k+1} − R_k)`, and by Lemma 19
`R_{k+1} − R_k = −(−1)^{k+1}2^{q_k+q_{k+1}−1}/(Q_kQ_{k+1})`. Exactly one of `k, k+1` is
even, so `Q_kQ_{k+1} = 3(3^{p_k}−2^{q_k})(3^{p_{k+1}}−2^{q_{k+1}})`: the factor 3 cancels
against the `3/2`, leaving

    S_{k+1} − S_k = (−1)^k 2^{q_k+q_{k+1}−2} / [(3^{p_k}−2^{q_k})(3^{p_{k+1}}−2^{q_{k+1}})],

whose denominator is `± D_k D_{k+1}` by (iii). Multiplying through by `D_kD_{k+1}` gives the
claim. ∎

So the corrected determinant is **one power of two smaller** than López–Stoll's Lemma 19,
and the single lost power of 2 is exactly the `x ↦ (3x+1)/2` passage from `1c_α` to `c_α`.
Note this is an equality, not a divisibility: `|det| = 2^{q_k+q_{k+1}−2}` on the nose.

### Verification (`verify_ls.py`, 9 slopes, `q_k ≤ 1500`, exact rational arithmetic)

| statement | checks | result |
|---|---|---|
| (10) + Lemma 14 + Def. 16 consistency of `P_k, Q_k` | 83 | exact |
| **Lemma 19** `P_{k+1}Q_k − P_kQ_{k+1} = (−1)^{k+1}2^{q_{k+1}+q_k−1}` | 83 | exact |
| `Q_k` odd and `gcd(P_k,Q_k) = 1` (*not in LS*) | 83 | exact |
| `v₂(R_{k+1}−R_k) = q_k+q_{k+1}−1` (**Lemma 21**) | 83 | exact |
| `q_k+q_{k+1}` strictly increasing | 74 | exact |
| `m_{p_k/q_k} = 1z0` with `z` palindromic | 74 | exact |
| `W_k` a rotation of `m_{p_k/q_k}` | 74 | exact |
| `S_k = Φ(W_k^∞)` reduced denominator `= |2^{q_k}−3^{p_k}|` | 74 | exact |
| `S_k = (3R_k+1)/2` | 74 | exact |
| `v₂(N_{k+1}D_k − N_kD_{k+1}) = q_k+q_{k+1}−2` | 65 | exact |
| …and `|det| = 2^{q_k+q_{k+1}−2}` **exactly** | 65 / 65 | exact |

Largest level reached: `q_k = 1186` (`[0;2,(1,1,3)]`), determinant `2^1517`.

---

## §4 addendum — two corrections to the *errata themselves*

### (a) The depth law is **true**, not false

`papers/exact-2adic-sturmian-realizer-edge/ERRATA.md` item (2) records the `j = 0`
indexing bug correctly, but draws the wrong conclusion from it: it states that the depth
law `L_k = q_{k+1} + q_k − 2` is **false at alternate k**, citing measured depths
`4, 3, 26, 19, 148, 84` against predicted `3, 9, 25, 82, 147, 567` at γ = log₃2.

The depth law is in fact **true at every level** for the characteristic word. I proved it
in §3(iv) above, and verified it at the errata's own example in fully exact arithmetic
(`depth_log32.py`). Every comparison with γ = log₃2 reduces to a comparison of exact
rationals, `U·γ < V ⟺ 2^U < 3^V`, and `⌊j log₃2⌋ = max{m : 3^m ≤ 2^j}`, so no
floating point or transcendence estimate enters. The convergents, obtained as certified
best-approximation records and confirmed unimodular at every adjacent pair, are

    0/1, 1/1, 1/2, 2/3, 5/8, 12/19, 41/65, 53/84, 306/485, 665/1054.

| k | q_k | p_k | κ(W_k) | predicted `q_k+q_{k+1}−2` | correct `j≥1` | buggy `j≥0` |
|---|---|---|---|---|---|---|
| 2 | 2 | 1 | 1 | 3 | **3** | 3 |
| 3 | 3 | 2 | 2 | 9 | **9** | 3 |
| 4 | 8 | 5 | 5 | 25 | **25** | 19 |
| 5 | 19 | 12 | 12 | 82 | **82** | 19 |
| 6 | 65 | 41 | 41 | 147 | **147** | 84 |
| 7 | 84 | 53 | 53 | 567 | **567** | 84 |

`κ(W_k) = p_k` at every level, and the law holds at **6 of 6** levels with correct
indexing and **1 of 6** with the buggy word. The buggy depths collapse into the repeated
pairs `3,3 · 19,19 · 84,84` — which is the "alternate k" failure the errata observed. The
errata's recorded figures `4, 26, 148` are the predicted values `3, 25, 147` plus one,
so that measurement used a slightly different convention, but the qualitative diagnosis
is the same and the corrected conclusion is unambiguous.

**ERRATA_V3 must therefore amend item (2):** the indexing bug is real; its stated
consequence — that the depth law fails — is not. The depth law is a theorem (§3(iv)).

### (b) The count of artefacts is 12, not 14

V4 §7.5 reports that over the twelve published slopes with `q_k ≤ 2200` there are "124
levels; the j = 0 word produces **14** nonunit gcds". The published `gcd_scan.py` scans
`k ≥ 2`, and its own printed table lists 12 (3+2+1+1+3+1+1). My independent scan agrees:

| starting level | levels | nonunit gcds |
|---|---|---|
| k ≥ 0 | 146 | 14 |
| k ≥ 1 | 134 | 14 |
| **k ≥ 2** (the published range) | **122** | **12** |

The two extra entries appear only at `k = 1`, `q_1 = 2`, for `[0;(2)]` and
`[0;2,(1,1,3)]`. There the buggy word is `00`: `κ = 0`, `c_W = 0`, wall `= 2²−3⁰ = 3`, and
`gcd(0,3) = 3`. These are precisely the `κ = 0` degenerate case that Lemma 7.4 explicitly
isolates and dismisses — not obstructions of any kind, and they are not Christoffel
conjugates either. **The correct statement is 12 genuine artefacts over 122 levels**
(or 14 over 134 if the two all-zero-word levels are counted, with that caveat stated).

V4 §7.5's other figure is confirmed: over the corrected scan the extreme deviation is
`−2.010 log₂ q_k` (attained at the trivial level `q_k = 2` of `[0;1,1,(1,2)]`), matching
the reported 2.01.

---

## §6–§7 Exponent classification and the bounded-type dichotomy

### Established input (not new here)

For every irrational `0 < γ ≤ log₃2` (V4 Theorem 2.4):

    μ₂(Φ(c_γ)) = 1 + limsup_k (q_{k+1}/q_k) = ice(c_γ),

with both sides `+∞` exactly when the partial quotients are unbounded, and the exact
spectral gap `μ₂ ∈ {φ²} ∪ [2+√2, ∞]` (V4 Proposition 2.7), `Λ = φ` precisely for
eventually-golden slopes. The continued-fraction inequality `Λ ≥ 2 + 1/Λ` behind the gap
is credited in V4 Remark 2.8 to Houze; the classification statement is V4's.
`μ₂ = 1 + ω₁^{(2)}` throughout. Transfer to `Φ(1c_γ)` and `Φ(0c_γ)` is by the rational
affine maps `Φ(c_γ) = (3Φ(1c_γ)+1)/2`, `Φ(0c_γ) = 3Φ(1c_γ)+1` of López–Stoll p. 144,
which preserve `μ₂`. **No extension to arbitrary intercepts is asserted** (V4 Remark 2.15
and Conjecture 2.16 keep that open).

### The dichotomy at all slopes

Write `λ = liminf q_{k+1}/q_k`, `Λ = limsup q_{k+1}/q_k`, `A = A(γ) = max(1, γ log₂3)`,
`Θ = (1+Λ)/A`, `F(t) = At/(1+t−A)`.

**Theorem (bounded-type dichotomy).** For every irrational `γ ∈ (0,1)`,

    μ₂(Φ(c_γ)) < ∞   ⟺   the partial quotients of γ are bounded,

and in the bounded case

    (1+Λ)/A  ≤  μ₂(Φ(c_γ))  ≤  max{ (1+Λ)/A , 1 + Aλ/(1+λ−A) }.

*Status: a new combination of established ingredients (category 4), not a new theorem in
its own right.* The unbounded direction is V4 Proposition 2.2 = Hexagon Theorem 6.1.
The bounded direction is the Bugeaud–Pejković measure lemma [11, Lem. 2] applied to the
approximants `Φ(W_k^∞)`, whose seven hypotheses V4 §7.4 checks; the two inputs that make
it run are now both available unconditionally:

- the **height law** `h_k = A q_k + O(log q_k)` — V4 Corollary 7.7, which rests on
  Theorem 7.6 (audited in §5 above) and, as V4's own remark after the proof notes, needs
  *no* bounded-type hypothesis: the critical-slope branch is argued from the numerator
  bound `c_{W_k} ≥ 2^{q_k−2}` (since `γ = log₃2 > 1/2` forbids the factor `00`) rather
  than from the wall;
- the **depth law** `L_k = q_k + q_{k+1} − 2` — §3(iv) above, now a proved identity
  rather than a measured regularity.

**What makes the upper bound finite, unconditionally.** The only way `1 + F(λ)` could
blow up is `1 + λ − A → 0`. That cannot happen:

    λ = liminf q_{k+1}/q_k ≥ 1   and   A ≤ log₂3,
    so  1 + λ − A ≥ 2 − log₂3 = 0.415037… > 0.

(Indeed `q_{k+1}/q_k = a_{k+1} + q_{k−1}/q_k > 1`.) Hence `F(λ) < ∞` whenever `Λ < ∞`,
and `Λ < ∞ ⟺ (a_k)` bounded, because `q_{k+1}/q_k = a_{k+1} + q_{k−1}/q_k`. This gives
both directions. The derivation of `F`: `h_{k+1}/(L_k − h_k) = A q_{k+1}/(q_k + q_{k+1} −
2 − A q_k) + o(1) = F(t) + o(1)` with `t = q_{k+1}/q_k`; and `F'(t)` has the sign of
`A(1−A)`, so for `A > 1` the function decreases and `limsup F(t_k) = F(λ)`, while at
`A = 1` it is identically 1 and the threshold is `max(1+Λ, 2) = 1+Λ` since `Λ ≥ φ > 1`.

### Region (20) and the exact exponents — independently recomputed

Region (20) is `1 + F(λ) ≤ Θ`; where it holds, the two bounds coincide and
`μ₂ = Θ = ice(c_γ)/A(γ)` exactly (V4 Corollary 7.8).

| slope | γ | A | λ | Λ | Θ = (1+Λ)/A | 1+F(λ) | region (20) |
|---|---|---|---|---|---|---|---|
| `[0;(1)]` golden | 0.618034 | 1.00000 | 1.61803 | 1.61803 | **2.61803** | 2.00000 | YES |
| `[0;(2)]` | 0.414214 | 1.00000 | 2.41421 | 2.41421 | **3.41421** | 2.00000 | YES |
| `[0;1,(2)]` 1/√2 | 0.707107 | 1.12074 | 2.41421 | 2.41421 | **3.04640** | 2.17974 | YES |
| `[0;(1,2)]` √3−1 | 0.732051 | 1.16027 | 1.36603 | 2.73205 | **3.21653** | 2.31450 | YES |
| `[0;(1,3)]` | 0.791288 | 1.25416 | 1.26376 | 3.79129 | **3.82031** | 2.56989 | YES |
| `[0;(1,5)]` | 0.854102 | 1.35372 | 1.17082 | 5.85410 | **5.06316** | 2.93974 | YES |
| `[0;1,3,(1)]` golden tail | 0.783458 | 1.24175 | 1.61803 | 1.61803 | 2.10834 | 2.45987 | **no** |
| `[0;1,5,(1)]` golden tail | 0.848898 | 1.34547 | 1.61803 | 1.61803 | **1.94581** | 2.71073 | **no** |
| `[0;(1,1,2)]` | 0.581139 | 1.00000 | 1.38743 | 2.58114 | **3.58114** | 2.00000 | YES |
| `[0;(1,1,4)]` | 0.549510 | 1.00000 | 1.21980 | 4.54951 | **5.54951** | 2.00000 | YES |
| `[0;(1,4,2)]` | 0.813275 | 1.28901 | 1.45182 | 4.68879 | **4.41330** | 2.60939 | YES |
| `[0;2,(1,1,3)]` | 0.390388 | 1.00000 | 1.28078 | 3.56155 | **4.56155** | 2.00000 | YES |
| `[0;(1,9)]` | 0.908327 | 1.43966 | 1.10093 | 9.90833 | **7.57699** | 3.39688 | YES |
| `[0;(7)]` | 0.140055 | 1.00000 | 7.14005 | 7.14005 | **8.14005** | 2.00000 | YES |

This reproduces **all four** of V4 Corollary 7.8's quoted exponents to the printed digits
— 3.046398335953854 (1/√2), 3.216527967717657 (√3−1), 3.820311496675064 (`[0;1,3]`),
5.063162286709175 (`[0;1,5]`) — from an independently written script.

> **Corrected after review.** I wrote that region (20) "fails exactly at the golden-tail slopes".
> **That is false in both directions.** `γ = [0;1,10,(2)] = 0.9123899343…` is **not** noble (its
> continued fraction is eventually all 2's) yet the region fails there: `λ = Λ = 1+√2`,
> `A = 1.4461038…`, `Θ = 2.3609740…`, `1+F(λ) = 2.7738866…`. Certified without decimals: with
> `r = 1+√2` the region is `(r−1)A² + 2(1+r)A − (1+r)² ≤ 0`, whose left side is increasing in `A`
> and equals `(209√2−240)/400 = +0.1389… > 0` already at `A = 27/20 < A`. Conversely the **golden**
> slope is noble and the region **holds** there. The region is the inequality
> `1 + Aλ/(1+λ−A) > (1+Λ)/A` and nothing about the tail. See `ERRATA_V3.md` §F3.

Two sufficient conditions, both established after review and both the reviewer's:

- **Transcendence at every non-noble slope.** If `Λ < ∞` and `a_{k+1} ≥ 2` infinitely often then
  `Λ ≥ 2 + 1/Λ`, so `Λ ≥ 1+√2` and `ice = 1+Λ ≥ 2+√2 = 3.4142136… > 3.1699250… = 2log₂3 ≥ 2A(γ)`.
  So **(T) holds at every non-noble slope, whatever its size**, giving transcendence and
  `μ₂ ≥ (2+√2)/log₂3 = 2.1541289215… > 2`. The only slopes outside the reach of the single-place
  argument are the **countably many noble ones with γ ≥ γ***. This sharpens Corollary 1.4 and
  replaces the vaguer "large partial quotients" remark.
- **`Λ ≥ 7` ⟹ exactness.** `1+F(λ) ≤ 2/(2−A)`, so the region holds once `Λ ≥ 2A/(2−A) − 1`, whose
  supremum over `A ≤ log₂3` is `6.6376833586… < 7`.

Both verified (`verify_v3rev.py`). They separate two notions I had conflated: **nobleness** governs
transcendence, the **region** governs exactness, and `[0;1,10,(2)]` sits on opposite sides.

### §8 — the universal formula above the critical slope is false

The 2-adic Dirichlet baseline `μ₂(ξ) ≥ 2` for irrational `ξ ∈ ℤ₂` (V4 Proposition 7.1)
already refutes the universal formula `μ₂ = ice/A`: at the noble slope
`γ = [0;1,5,(1)]` the table gives `Θ = 1.94581 < 2` (V4 Proposition 7.2). The crossing
point is exactly the Hexagon v2 critical slope: `Θ = 2` for an eventually-golden slope
means `φ²/(γ log₂3) = 2`, i.e.

    γ* = φ²/(2 log₂3) = (3+√5)/(4 log₂3) = 0.8258977…,

which is the constant `γ*` of Hexagon v2. So `γ*` is precisely where the conjectural
expression `(1+Λ)/A` crosses the Dirichlet floor. **The one-sided inequality
`μ₂ ≥ ice/A` is unaffected.** A formula of the shape `max(2, ice/A)` is consistent with
everything measured, but I have no evidence for it and do not assert it; V4 §7.6 reports
that the natural repair (a denser family of periodized factors of `c_γ`) does not close
the golden-tail gap. The weakest genuinely missing lemma is an upper bound on `μ₂` in the
golden-tail region, where `1 + F(λ) > Θ`.

---

## §9 Audit of the existing Hexagon paper (v2, arXiv 2611.00108v2)

**Baseline check first.** The repository sources *are* the posted version. `paper/main.tex`
and `paper/main_hexagon_v2.tex` differ only in bibliography handling (inlined
`thebibliography` versus `\bibliography{refs}`); all 168 diff lines are bibliographic.
`main_hexagon_v2.pdf` and `Transcendence_Sturmian_v2.pdf` are text-identical
(sha256 of extracted text `c64770863f23674d…`). Against the posted
`2611.00108v2.pdf` the whitespace-normalised text differs by exactly **20 characters**
— the arXiv watermark string `hexagon:2611.00108v2`. So the revision baseline is
unambiguous.

The paper is carefully built: explicit non-claims (§1.4) and three consistently applied
epistemic tiers (§1.5). I checked each of the nine flagged issues independently. Three are
genuine defects, two are overstatements, four are clean.

### Issue 1 — the exponent of a rational target. **DEFECT (real).**

§2.4 defines `ω₁^{(2)}(ξ)` as the supremum of real `w` with `|ξ−r|₂ ≤ H(r)^{−(1+w)}` for
**infinitely many** `r ∈ ℚ`, then asserts "*a rational r has ω₁^{(2)}(r) = ∞*" (repeated in
Step 5 of §3.1). Under that convention the value is **0**, not `∞`.

*Proof.* Let `ξ = a/b` reduced, `b` odd, and `r = p/q` reduced with `q` odd, `r ≠ ξ`. Then
`ξ − r = (aq−bp)/(bq)` with `bq` odd, so `|ξ−r|₂ = |aq−bp|₂ ≥ 1/|aq−bp|`, and
`|aq−bp| ≤ |a|q + b|p| ≤ (|a|+b)H`. So `|ξ−r|₂ ≤ H^{−(1+w)}` forces `H^{w} ≤ |a|+b`:
for every `w > 0` only finitely many `r` qualify. Hence `ω₁^{(2)}(a/b) = 0`, i.e. `μ₂ = 1`. ∎

The value `∞` belongs to the **polynomial (Mahler) formulation**, where one may take the
infinitely many distinct `P_n(X) = n(bX − a)` with `P_n(ξ) = 0` and `H(P_n) → ∞`. §2.4
identifies its `ω₁` with "Koksma's `w₁` in the p-adic normalisation of [8, Ch. 9]" via
`P(X) = den·X − num`, and the two formulations part company exactly here.

**Consequence for the proof.** Step 5 of §3.1 says "*It remains to exclude rationality,
which Theorem R cannot do*". In fact the approximant family already excludes it: the same
Liouville computation above, applied to the paper's own `R_k` with
`|Φ(c_γ) − R_k|₂ = H_k^{−θ_k}` and `θ_k → (1+λ)/A > 1`, gives `H_k^{θ_k−1} ≤ |a|+b`,
contradicting `H_k → ∞`. So Proposition 2.10 is a **redundant** (and welcome) independent
confirmation rather than a logically necessary input. Nothing is damaged; the stated reason
is simply wrong. V3 should state the convention once, give `ω₁^{(2)}(r) = 0` under it, and
keep Proposition 2.10 as corroboration.

### Issue 2 — the quantitative lower bound must not depend on (T). **DEFECT (real, easily repaired).**

Step 1 of §3.1, Case F, fixes `e` with `max(2A(γ),2) < e < ice(c_γ)` and justifies the
existence of such `e` **by (T)**. But §3.2 then proves Theorem 1.2 — stated "*for every
irrational γ ∈ (0,1)*" — by asserting "*In Case F, e may be any real number below
ice(c_γ)*". That is strictly wider than what Step 1 supplies, and when (T) fails Step 1
supplies no admissible `e` at all.

**Repair (clean).** Steps 2–4 need only `e > 2`: the sole place the hypothesis is used is
Proposition 2.3, which needs prefix power `≥ 2`. The condition `e > 2A(γ)` enters only at
Step 5, to make `w_j > 1` for Theorem R. Since `ice(c_γ) ≥ 1+φ = 2.618… > 2` always
(Proposition 2.8), `e ∈ (2, ice(c_γ))` is **always** available, and
`sup_{e<ice}(e/A − 1) = ice/A − 1`. So Theorem 1.2 is true as stated for every irrational
γ; V3 must restate Step 1 with the threshold `e > 2` and note that `e > max(2A,2)` is a
Step-5-only requirement.

### Issue 3 — an upper height bound does not give asymptotic equality. **OVERSTATEMENT (real, now fixable).**

Proposition 2.4 provides only `log₂H(Φ(W^∞)) < A(γ)ℓ + log₂(3ℓ) + log₂3`, and (10) uses it
correctly: an upper bound on the height yields a *lower* bound on the exponent. Remark 7.4
is admirably explicit that the matching lower bound is unavailable for `A(γ) > 1`.

One sentence breaks that discipline. §8.2 states that on noble slopes "*the limit of
`ω₁^{(2)}` along the levels **is** `(1+φ)/A(γ) − 1`*". Equality needs
`h_j ≥ A(γ)ℓ_j − o(ℓ_j)`, which v2 does not have; from (10) alone only
`liminf ω₁ ≥ (1+φ)/A − 1` follows. In v2 this should read "*the lower bound on `ω₁^{(2)}`
obtainable along the levels*".

**In V3 the equality becomes legitimate**, because Theorem 7.6 ⟹ Corollary 7.7 supplies
exactly the missing lower bound `h_k = A(γ)q_k + O(log q_k)`. This is the single most
important integration point: **Remark 7.4's stated obstruction — "we do not know whether
`gcd(c_W, 2^ℓ−3^k)` can be large enough to make `h_k` much smaller than `A(γ)q_k`" — is
answered. The gcd is 1.** Remark 7.4 must be replaced, and the §7 scope restriction
`γ ≤ log₃2` lifted to all bounded-type slopes (with the exact value confined to region (20)).

### Issue 4 — the exact formula for `ice(1c_γ)`. **CLEAN.**

Remark 2.7 is careful and correct. It records that [13, Thm 8.3] gives
`lcp(1c_γ, w_n^∞) = q_n+q_{n+1}−1` for **odd** `n` only, that the shift then yields
`q_n+q_{n+1}−2` for `c_γ` at odd levels, that for even `n` the same source gives only
`q_n−1` and hence `q_n−2`, and it says in terms "*It does not recover the even levels*".
The limsup over **all** `k` is quoted as Berthé–Holton–Zamboni's (Proposition 2.6) with the
approximant at every level being `W_k^∞` for `W_k` the length-`q_k` prefix of `c_γ` itself.
No exact formula for `ice(1c_γ)` is asserted anywhere, and none should be in V3 without
proof: `1c_γ` is not characteristic, so Proposition 2.6 does not apply to it, and prefix
powers at non-convergent lengths are not controlled by that formula.

### Issue 5 — linear combinations of consecutive truncations. **FALSE. REFUTED, and withdrawn.**

> **Correction to my own first verdict.** I originally reported that the claim "survives testing
> but remains unproved". That was wrong, and wrong for an instructive reason: my search box
> `|u|,|v| ≤ 24` was far too small. The claim is not merely unproved — it is false, and trivially
> so. See the refutation below.

Proposition 5.1 (`P_NQ_{N+1} − P_{N+1}Q_N = +3^N2^{S_N}`) I verified exactly for
`N = 1..47`, together with `3 ∤ C_N` (so the truncations are already reduced) and
`v₂(Φ(1c_β) − Ξ_N) = S_N` exactly for `N = 1..45`. Remark 5.2's product-formula
computation is correct: `|D_N|₂|D_N|₃|D_N|_∞ = 2^{−S_N}3^{−N}·3^N2^{S_N} = 1`, and
`v₂(D_N)/log₂|D_N| = S_N/(N log₂3 + S_N) → 1/2`.

The inference drawn — "*No linear combination of two consecutive truncations can therefore
cross the threshold; the obstruction is a conservation law, not a loose estimate*" — does
not follow from that computation by the stated "therefore"; no derivation is given, and
Remark 5.2 is not assigned an epistemic tier (§1.5 tiers "the two propositions of §5", not
the remark). I tested it directly (`lincomb.py`): over all lattice vectors
`(p,q) = u(P_N,Q_N) + v(P_{N+1},Q_{N+1})` with `|u|,|v| ≤ 24` and `8 ≤ N ≤ 44`, with odd
denominators and within certified 2-adic precision,

| family | best exponent `v₂(qΞ−p)/log₂H` |
|---|---|
| a single truncation | 0.950642 (N = 43) |
| lattice combinations | **1.684597** (N = 9, u = −10, v = 19) |
| threshold to cross | 2 |

**The refutation.** From `C_{N+1} = 3C_N + 2^{S_N}` the two vectors satisfy
`V_{N+1} = 3V_N + (−2^{S_N}, 0)` with `V_N := (P_N, Q_N)`. Hence for **any** rational `r = p/q`
with `q` odd and `v₂(Ξ − r) ≥ S_N`, the integer `v = −(3^N p + qC_N)/2^{S_N}` is well defined, and
with `u = q − 3v` one gets `uV_N + vV_{N+1} = (3^N p, 3^N q)`, which reduces to `r` itself. So
unrestricted combinations represent **every** sufficiently close odd-denominator rational —
including the periodic shadows, which do cross the threshold. Verified for `N = 8..19`, 12/12.

An explicit crossing at `N = 8`: `V_8 = (−13349, 6561)`, `V_9 = (−44143, 19683)`, and

    4404·V_8 − 1455·V_9 = (5439069, 255879) = 6561·(829, 39),

so `r = 829/39` with `H(r) = 829` and `v₂(Ξ − r) = 26`, giving exponent
`26/log₂829 = 2.68173159… > 2`. The crossing is **exact**: `2^26 = 67108864 > 829² = 687241`.
The coefficients `(4404, −1455)` lie far outside `|u|,|v| ≤ 24`, which is why my search missed it.

So: the finite measurement (best exponent **1.684597** in the box, against **0.950642** for a
single truncation) stands as a measurement, and the determinant identity and the subcriticality of
the truncations themselves stand as theorems. The impossibility claim is **withdrawn**. A wording
like "cannot improve" would also have been false, since combinations nearly double the exponent.

*Credit: this refutation is the reviewer's; I reproduced it exactly (`review_check.py`,
`lincomb.py`).*

### Issue 6 — full Hensel-digit complexity. **CLEAN but understated; now strengthened.**

§1.6 reports the factor counts for `n = 2..6` from 3000 exactly computed digits, attaining
`2^n` at every length computed, and §1.5 tiers this T2 "with the precision stated". The
claim is properly scoped. The abstract's "*are measured to have full complexity 2^n*" is
hedged by "measured" but should name the range.

I recomputed and extended it. Since `Φ(c_β)` agrees 2-adically with
`S_k = c_{W_k}/(2^{q_k}−3^{p_k})` to valuation `q_k+q_{k+1}−2` (§3(iv)), level `k = 9`
(`q_k = 1054`, `p_k = 665`, gcd 1 by Theorem 7.6) gives **25 779 certified digits**:

| n | distinct factors | `2^n` | missing | coupon-collector expectation | full? | `c_β` |
|---|---|---|---|---|---|---|
| 2 | 4 | 4 | 0 | 0.0 | yes | 3 |
| 6 | 64 | 64 | 0 | 0.0 | yes | 7 |
| 9 | 512 | 512 | 0 | 0.0 | yes | 10 |
| 11 | **2048** | 2048 | 0 | 0.0 | **yes** | 12 |
| 12 | 4092 | 4096 | 4 | 7.6 | no | 13 |
| 13 | 7876 | 8192 | 316 | 352.7 | no | 14 |
| 14 | 13059 | 16384 | 3325 | 3399.7 | no | 15 |

v2's figures reproduce exactly, and full complexity now holds up to **n = 11**. The
shortfalls from `n = 12` are a **sampling** effect, not a structural one: with `W` windows
the expected number of unseen factors is `2^n e^{−W/2^n}`, and the observed
`4, 316, 3325` track the predicted `7.6, 352.7, 3399.7`. The data is therefore consistent
with full complexity at every length, and remains T2 — measured, not proved. V3 should
state the table through `n = 11` and give the coupon-collector comparison rather than
leaving the reader to wonder why the census stops.

### Issue 7 — uncountably many slopes versus countably many intercepts. **DEFECT (real).**

§8.1 is correct: the shift orbit of `c_γ` is "*its tail-equivalence class, the countably
many intercepts `{kγ}`*". But §1.4 says the Periodicity Conjecture "*quantifies over an
uncountable family of aperiodic parity vectors; the Sturmian words form a measure-zero,
**countable-slope** subfamily*". There are **uncountably many** irrational slopes in
`(0,1)` — indeed a set of full Lebesgue measure in `(0,1)` — and uncountably many
intercepts per slope, so the Sturmian family has the cardinality of the continuum.
"measure-zero" is right (Sturmian words have zero entropy, hence measure zero in
`{0,1}^ℕ`); "countable-slope" is wrong. The correct contrast is the one §8.1 draws and
V4 Proposition 3.3 states: uncountably many slopes, but a **single shift orbit** reaches
only the countable, dense set `{{mγ} : m ∈ ℤ}`.

### Issue 8 — effectivity of the constants. **OVERSTATEMENT (real).**

Theorem 7.3 asserts "*there is an **effective** `C > 0`*". Lemma 7.2's proof is elementary
(Lemma 7.1's Liouville inequality plus the ultrametric equality), so effectivity is
*plausible*; but the proof twice says the exceptions "*are absorbed into `C`*" without
exhibiting a bound, and the choice of `N` depends on unquantified rates of convergence of
`L_k/h_k` and `h_{k+1}/h_k`. For bounded type with explicit `M = max a_k` these are
computable in principle, so the claim is defensible but **not established as written**.
V3 should either exhibit `C` explicitly or drop the word "effective" and say "a finite
irrationality measure". §7's own preamble already warns that its numerics were outside the
independent verification remit.

Two further observations on Theorem 7.3, both favourable:

- Its threshold `max(1+Λ, 1+Λ/λ)` **equals `1+Λ`**, because `λ > 1`. Combined with
  Theorem 1.2's lower bound `ice/A − 1 = Λ` (at `A = 1`), v2 therefore already contains
  the **exact** value `μ₂ = 1+Λ` for bounded-type `γ ≤ log₃2` — it is just never stated as
  an equality, the two bounds appearing in different sections. V4 Theorem 2.4 states it and
  correctly cites Hexagon Theorem 7.3 as the upper-bound input (V4 Proposition 2.3).
- The Bugeaud–Pejković joint-limsup lemma gives threshold `max(1+Λ, 1+F(λ))`, which at
  `A = 1` is `max(1+Λ, 2) = 1+Λ` since `Λ ≥ φ`. So at `A = 1` the two lemmas agree; the
  joint form is what buys the slopes **above** `log₃2` (V4 Remark 2.6). V3 must not call
  the Bugeaud–Pejković-based bound effective without checking that source's own effectivity.

### Issue 9 — S-units and multi-place theorems. **CLEAN in substance, one missing citation.**

Two distinct claims, both correct, one unsupported:

- Remark 5.2: `D_N = 3^N2^{S_N}` *is* an `S`-unit for `S = {2,3,∞}`. Verified above.
- §1.6 and §8.2: the shadow denominators `2^ℓ − 3^k` are "*not S-units for any fixed finite
  S*". This is **true but given no proof or citation in v2**. It follows from the finiteness
  of solutions of `S`-unit equations: if `2,3 ∈ S` and `2^ℓ − 3^k` were an `S`-unit `w`,
  then `2^ℓ/w − 3^k/w = 1` is a two-term `S`-unit equation, which has only finitely many
  solutions (Evertse; van der Poorten–Schlickewei). So only finitely many pairs `(ℓ,k)` can
  occur. V3 must supply this citation; note the finiteness is **ineffective**, which is
  harmless here since only finiteness is used.

On the multi-place route, v2 is appropriately careful: Question 8.2 is marked "settled in
the affirmative" by Allikvere [2, Thms 5.3–5.4]; Cassidy's sketch [12, §4.6] is labelled
"independent and unaudited"; the cost accounting (three forms need `H^{−3−ε}` against
`H^{−2−ε}` for two) is stated as such. No correction needed.

### Retained without change

The valid single-place Ridout argument is sound and I am not touching it: Step 1's case
split, Step 2's primitive-root reduction and Proposition 2.3, Step 3's exponent, Step 4's
distinctness via injectivity of Φ, Step 6's `Q`-affine transfer `2Φ(c_γ) = 3Φ(1c_γ)+1 =
Φ(0c_γ)` along the shift orbit, Lemma 3.1's fixed margin `δ = κ/2A(γ)` against the
`O(log log H/log H)` Liouville slack, Corollary 1.4's range, Theorem 6.1's Liouville
alternative, and the footnote in §2.4 refusing the several-primes form of Ridout's theorem
(with its exact quartic witness `X⁴−3X³+2X+6`). The `γ* = (1+φ)/(2log₂3)` arithmetic in
§3.4 is correct.

---

## §10 Realizer-edge integration

### The critical accelerated valuation word is the mechanical parity word at γ = log₃2

An accelerated step with letter `d` is one odd step of `T` followed by `d−1` even ones, so it
contributes the parity block `1 0^{d−1}` of length `d`. Hence the ones of the parity word
`v(β*)` of the same orbit sit exactly at the Beatty positions `{⌊jα+β*⌋ : j ≥ 0}` with
`α = log₂3`; a valuation prefix of `N` letters corresponds to a parity prefix of length
`S_N = Σd_i` containing exactly `N` ones, and counting the ones gives the parity slope

    γ = 1/α = log₃2.

**This is the point of the identification, and it is an equality, not an approximation:**
`γ = log₃2` is exactly the slope at which `A(γ) = 1` with equality, so the realizer edge does
not sit *near* the critical slope of the exponent theory — **it is that slope**. In the
Hecke–Mahler coordinates the same resonance reads `|z₁z₂^α| = 1`; in Houze's it is the corridor
condition `1 ≤ C_j ≤ 3`.

### The Hecke–Mahler transfer identity, with sign convention and intercept dictionary

With `Ξ_{α,β*} = −(1/3)Σ_{i≥0} 3^{−i} 2^{⌊iα+β*⌋} ∈ ℤ₂`, V4 Theorem 3.1 gives, for every
`β* ∈ [0,1)`,

    Ξ_{α,β*} = Φ(v(β*))     in ℤ₂, with no sign change and no affine correction,

where `v(β*)` is the mechanical word of slope `γ = log₃2` and intercept `−β*/α mod 1` in the
**upper** convention, `v_t = ⌈(t+1−β*)/α⌉ − ⌈(t−β*)/α⌉`. The **intercept dictionary** is
therefore `β* ↦ −β*/α mod 1`. At `β* = 0`, `v(0) = 1c_{log₃2}` and

    Ξ_{α,0} = Φ(1c_{log₃2}) = (2Φ(c_{log₃2}) − 1)/3,

which is exactly the Hexagon v2 relation (12) `Φ(1c_γ) = (2Φ(c_γ)−1)/3` — the two manuscripts
agree. V4 records that Versions 1–2 of the exponent paper printed `(3Φ(c)+1)/2` here, which is
`Φ(σc_{log₃2})`, the shift in the other direction, and is even whereas `Φ(1c_{log₃2})` is odd
(mod 16 the three values are 9, 11, 6). **Hexagon v2 does not carry that defect**; its eq. (12)
is correct, and V3 keeps it.

Which intercepts lie in the characteristic shift orbit: `v(β*)` is tail-equivalent to
`c_{log₃2}` **iff** `β* ∈ {{mα} : m ∈ ℤ}`, a countable dense subset of `[0,1)` containing no
rational but `0`. This is the correct form of the countability contrast that Hexagon v2 §1.4
got backwards (§9, Issue 7): **uncountably many slopes, countably many intercepts per shift
orbit.** Note also V4 Remark 3.4's warning, which I endorse: two mechanical words of the same
slope whose intercepts differ by `δ` agree on a prefix of length about `1/δ`, so finite prefix
agreement is *not* tail-equivalence — at `β* = 7/8` the parity word agrees with
`σ^{34}c_{log₃2}` for 120 letters and diverges before 400, yet `7/8 ∉ {{mα}}`. The criterion is
arithmetic, not numerical.

### `Dio` and `ice`, where rigorously established

`Dio(w)` is the symbolic Diophantine exponent (repetitions anywhere, not only initial);
`ice(w)` counts initial powers only, so `Dio ≥ ice` always. The established relations:

- **Lower bound at every word** (V4 Prop. 2.11): for non-eventually-periodic balanced `w` of
  ones-density `δ`, `μ₂(Φ(w)) ≥ Dio(w)/m(δ)` with `m(δ) = max(1, δ log₂3)`. For Sturmian
  `s ∈ X_γ` with `γ ≤ log₃2`, any intercept and either convention,
  `μ₂(Φ(s)) ≥ Dio(s) ≥ ice(s) ≥ 2`.
- **Agreement below the critical slope** (V4 Cor. 2.13): for every irrational `γ ∈ (0, log₃2]`,
  `Dio(c_γ) = ice(c_γ) = 1 + Λ`. This is a purely combinatorial identity obtained from a
  2-adic classification — the one place the exponent theorem feeds back into word
  combinatorics.
- **Not established at arbitrary intercepts.** V4 Remark 2.15 and Conjecture 2.16 keep
  `μ₂(Φ(s)) = Dio(s)` open for general `s ∈ X_γ`; only the lower bound is proved there. V3
  asserts nothing beyond that.

### The three distinct problems, kept distinct

This is the distinction the brief insists on, and it must not blur:

| problem | object | status |
|---|---|---|
| approximation by **all rationals** | `inf |ξ − p/q|₂` over reduced `p/q`, height `max(|p|,q)` | this is `μ₂`; what V3 settles (dichotomy at every slope; exact on region (20)) |
| approximation by **positive integers** | `|ξ − y|₂ ≥ C y^{−μ}` for integers `y ≥ 1` | **open**; problem (2) of `DJirr` §12. Equivalent, by `DJirr` Prop. 7.2, to a sublinear zero-run law on the Hensel digits |
| lower bounds on **least positive realizers** | `r(D_N)` = least positive residue of `Ξ_{α,β*}` mod `2^{S_N+1}` | a different quantity again; the realizer-edge problem |

**Nothing in V3 touches the second or third.** The Liouville blow-up of Theorem 6.1 does not
descend to `ℤ`: the shadows all have large odd denominators, `2^ℓ − 3^k = ±1` only for
`(ℓ,k) ∈ {(1,1),(2,1),(3,2)}`, so none is an integer. That is a negative fact, not progress.

### The integer-target literature, and the credit due

- **Houze**, *Sharp exit bounds for the critical Sturmian parity word of the 3x+1 map, with an
  effective 2-adic approximation bound*, SSRN preprint 2026, doi:10.2139/ssrn.7671945, with a
  Lean development at `github.com/whouxe82/hypothesis-m-lean`. Reported: an **effective**
  integer-target bound with exponent 2 at the critical slope, at intercept 0, with sharp
  constants. V4 records that Houze's exponent 2 "remains the only effective integer bound" and
  that his §2 independently identifies `e = 1c_{log₃2}` as the unique parity word keeping
  `C_j = 3^{a_j}/2^j` in the corridor `[1,3]`, states `ξ = Φ(e)`, and records this as the
  Hecke–Mahler constant `Ξ_{log₂3,0}` term by term. Houze is also the source of the
  continued-fraction inequality `Λ ≥ 2 + 1/Λ` behind the spectral gap. A notation warning worth
  carrying into V3: **Houze writes `α` for the parity slope `log₃2`, i.e. for our `γ`**, the
  reciprocal of our `α`.
- **Weaver**, *Finite approximation bounds for mechanical Collatz itineraries*, RStation Paper
  84, 2026; with an all-intercept extension (Paper 85, 2 November 2026) and a two-thirds source
  bound (Paper 140, 14 November 2026). Reported: finite approximation bounds at **every**
  intercept, and stronger **ineffective** exponents.

**I could not obtain either source and have not inspected their proofs.** Both are cited as
source-reported, with that stated. Scope discipline, stated for the record and carried into the
manuscript: *the rational-exponent classification of V3 does **not** improve Houze's or
Weaver's integer-target estimates, and does **not** rule out general Collatz divergence.* The
exponents are for a different approximation problem; `μ₂ < ∞` for a bounded-type slope says
nothing about how `Φ(c_γ)` sits relative to the positive integers.

---

## §11 Attribution — summary of findings

Full table in `ATTRIBUTION_AUDIT.md`. The substantive findings:

1. **The concatenation identity is 1997, not 2026.** `c_uv = 3^{κ(v)}c_u + 2^{|u|}c_v` is
   López–Stoll's equation **(8)**, p. 151, attributed there explicitly to
   **Halbeisen–Hungerbühler, Acta Arith. 78 (1997) 227–239** (their [5]), whose function `φ` —
   defined by `φ(ε)=0`, `φ(w0)=φ(w)`, `φ(w1)=3φ(w)+2^{ℓ(w)}`, with closed form
   `φ(w) = Σ_i 3^{h−1−i}2^{d_i}` — is **identically our `c_w`**. V4 §7.3 credits it instead to
   Fernández–Ibáñez Prop. 5.1 (arXiv:2607.24844v1, 24 July 2026). Correction made; it
   *strengthens* Theorem 7.6's novelty, since the identity is old and only the commutator
   pairing is new.
2. **López–Stoll contain no indexing error**; the `j = 0` defect is local to two scripts. Their
   §1 is explicit, with the printed warning "*Note that here j ≠ 0*", and the `0`/`1`
   distinction is floor-versus-ceiling.
3. **López–Stoll Lemma 14 has no factor 3** — the printed superscript is a footnote marker. I
   re-derived the lemma from their Lemma 12 and (7).
4. **`gcd(P_k,Q_k) = 1` is not in the 2009 paper**, though it is one line from their Lemma 19.
   Claimed here as a direct consequence (category 2).
5. **The 2009 and 2021 papers are kept apart**; only §3 of the 2009 paper (purely 2-adic) is
   used, and the disputed 2021 theorem is not used at all.
6. **Priority over Allikvere is disclaimed**, as in v2.
7. **Houze and Weaver** credited for the integer-target results, as source-reported, with the
   explicit statement that V3 does not improve them.
8. Literature checked before any priority claim: Reutenauer–Shallit (determinant theory — no
   coprimality statement, and Theorem 7.6 uses no determinant); Fernández–Ibáñez (extremality
   — no coprimality statement, and no implication to Theorem 7.6, a bound on a carry's *size*
   constraining nothing about its common factors with the wall); Bugeaud–Kim (archimedean
   analogue); Ooto / Adamczewski–Bugeaud / Ferenczi–Mauduit (digit criteria, none applies);
   Monks–Yazinski Thm 2.7(b) (prior partial irrationality coverage).

---

## §12 Verification and negative controls

Eleven scripts, `deliverables/verification/`, run by `run_all.sh`; logs in
`deliverables/logs/`. Standard library only. **All ten runnable scripts exit 0.**

Floors are certified by three independent mechanisms — exact quadratic-integer arithmetic for
`[0;(1,4,2)]`; certified convergent brackets for an arbitrary continued fraction; exact power
comparisons `2^U` vs `3^V` at `γ = log₃2`. No floating-point number decides any inequality.

Coverage against the brief's checklist:

| required | script | result |
|---|---|---|
| corrected approximants at both parities | `verify_ls.py` | 83 levels, 9 slopes, exact; both parities of the `(10)` branch |
| adjacent determinants | `verify_ls.py` | 65 levels; `v₂ = q_k+q_{k+1}−2` **and** `|det| = 2^{q_k+q_{k+1}−2}` exactly, 65/65 |
| exact reduced denominators | `verify_ls.py`, `verify_sec7.py` | 74 levels; plus 823 694 rotations per alphabet |
| characteristic-shadow identities | `verify_ls.py` | `S_k = (3R_k+1)/2` at 74 levels; `W_k` a rotation of `m_{p_k/q_k}` at 74 |
| exact approximation depths | `verify_ls.py`, `depth_log32.py` | 83 + 6 levels, exact |
| resonance numerator asymptotics | `hensel.py`, and the proof of Cor. 7.7 | `c_{W_k} ≥ 2^{q_k−2}` at `γ = log₃2` (no factor `00`), used to make the height law unconditional there |
| strengthened height laws | `dichotomy.py` | 122 levels, all gcds 1, extreme deviation `−2.010 log₂q_k` |
| exponent bounds and exact-exponent region | `dichotomy.py` | 14 slopes; all four of V4 Cor. 7.8's values reproduced to the printed digits |
| previously reported cancellation examples | `audit_scan.py`, `count_levels.py`, `depth_log32.py` | all twelve `j=0` artefacts, the two `κ=0` degenerate levels, and the buggy depth sequence retained as fixtures |

Controls required by the brief, all present:

- **rational-slope controls** — `verify_sec7.py` and `falsify_gcd.py` Part B work with rational
  slopes `p/q` throughout (54 066 + 823 694 rotations).
- **rational targets** — §9 Issue 1: `ω₁^{(2)}(a/b) = 0` proved; v2's Appendix B control is
  retained.
- **quadratic irrational targets** — v2's `√17 ∈ ℤ₂` control retained; `[0;(1,4,2)]`,
  `[0;(2)]`, `[0;(1,2)]`, `[0;1,(2)]` are quadratic and appear throughout.
- **wrong-indexing controls** — `audit_scan.py` runs every scan in both indexings.
- **golden-tail slopes near 1** — `[0;1,3,(1)]`, `[0;1,5,(1)]` in `dichotomy.py`, both failing
  region (20), the second with `Θ = 1.94581 < 2`.
- **slopes on both sides of the resonance** — `β = log₃2 = 0.6309`; the tables carry
  `[0;(7)] = 0.140`, `[0;(2)] = 0.414`, `[0;(1,1,4)] = 0.550` below and
  `[0;1,(2)] = 0.707` … `[0;(1,9)] = 0.908` above.
- **slopes with large partial quotients** — `[0;(1,9)]`, `[0;(7)]`, `[0;(1,1,1,13)]`,
  `[0;(1,1,1,1,20)]`, `[0;(11,2)]`, `[0;(2,3,5,7)]`, `[0;1,2,…,10,(1)]` in `falsify_gcd.py`.

### Lean

See `LEAN_AUDIT_V3.md`. `lake build Sturmian` completes (3227 jobs). Exactly **one** axiom
(`ridout_single_prime`); **zero `sorry`** outside the labelled stub file. The new module
`Sturmian/Coprime.lean` adds seven proved declarations — the concatenation identity on the
development's own `cw`, equation (21), the two wall lemmas, the separation step, and the
arithmetic core of Theorem 7.6 — all depending only on Lean's three standard axioms.

**The revised manuscript is NOT formally verified as a whole and is not described as such.**
Lemmas 7.3 and 7.5, López–Stoll's Lemma 19, the dichotomy, and §7 of the manuscript are not
formalised.

---

## Final research question — the answer

**How far does López–Stoll's exact determinant machinery, combined with the shadow-height and
irrationality-measure machinery, advance the classification?**

Further than I expected, and the reason is narrow and identifiable: their Lemma 19 is an
*exact* determinant, so transporting it through the `x ↦ (3x+1)/2` passage loses exactly one
power of two and nothing else. That gives the depth law as an identity, and combined with the
coprimality theorem — which makes the height law an identity up to `O(log q_k)` — the measure
lemma has exactly the two inputs it needs, at every slope.

**Is the previously missing height law fully resolved? YES.** `gcd(c_{W_k}, 2^{q_k}−3^{p_k}) = 1`
is a theorem (audited here symbolically and over 2.49 million exact checks, with 58 505 further
falsification attempts and no counterexample), so the reduced denominator is exactly
`|2^{q_k}−3^{p_k}|` and `h_k = A(γ)q_k + O(log q_k)` **unconditionally, at every slope** — the
critical slope included, via the numerator bound `c_{W_k} ≥ 2^{q_k−2}` rather than any linear
form in logarithms. The "obstruction" of V3 of the exponent paper does not exist; it was an
artefact of hashing `0c_γ` against the wall of a non-convergent exponent pair.

**Does the bounded-type dichotomy hold at every slope? YES**, as a new combination of
established ingredients. `μ₂(Φ(c_γ)) < ∞ ⟺ (a_k)` bounded, with
`(1+Λ)/A ≤ μ₂ ≤ max{(1+Λ)/A, 1+Aλ/(1+λ−A)}`. Finiteness is unconditional because
`1+λ−A ≥ 2−log₂3 = 0.415037… > 0` at every irrational slope.

**How far do exact exponents extend above the resonance?** Exactly as far as region (20),
`1+F(λ) ≤ Θ`, which holds at every bounded-type slope that is not eventually golden among those
tested, and fails precisely at golden-tail slopes where `λ = Λ = φ` is too small to beat the
growth term. Four exact exponents above `log₃2` are established:
`3.046398335953854…` at `1/√2`, `3.216527967717657…` at `√3−1`, `3.820311496675064…` at
`[0;(1,3)]`, `5.063162286709175…` at `[0;(1,5)]` — all reproduced here independently.

**What genuinely remains open.**

1. **The exponent in the golden-tail region.** The conjectural value `Θ = (1+Λ)/A` is
   *provably wrong* there: the 2-adic Dirichlet floor gives `μ₂ ≥ 2`, while at `[0;1,5,(1)]`,
   `Θ = 1.94581 < 2`. The crossing point is exactly Hexagon's own constant,
   `γ* = φ²/(2log₂3) = 0.8258977…` — the slope at which the transcendence margin closes is the
   same slope at which the conjectural exponent crosses the Dirichlet floor, which I had not
   expected and which seems worth recording. A formula of shape `max(2, ice/A)` is consistent
   with everything measured; I have no evidence for it and do not assert it.
2. **The weakest genuinely missing lemma**, now that the height obstruction is closed: an upper
   bound on `μ₂` when `1+F(λ) > Θ`. The natural repair is a denser approximant family with
   heights interleaving the `h_k`, shrinking the numerator of the growth term; V4 §7.6 reports
   that the largest such family of periodized factors of `c_γ` does not suffice at
   `[0;1,3,(1)]`. So the missing object is a family that is *not* built from factors of `c_γ`.
3. **Arbitrary intercepts.** `μ₂(Φ(s)) = Dio(s)` for `s ∈ X_γ` is open (V4 Conj. 2.16); only
   the lower bound is proved. Transcendence at all intercepts is settled, but by Allikvere's
   Subspace route, not this one.
4. **The integer target**, and lower bounds on least positive realizers. Untouched by any of
   this, and not advanced by it.
5. **`ice(1c_γ)` exactly**, including non-convergent prefix lengths. Hexagon v2 correctly
   declines to assert it; `1c_γ` is not characteristic so the `ice` formula does not apply, and
   the parity asymmetry of §4 is exactly the obstruction.

**One thing the investigation did not confirm.** I set out to test whether Remark 5.2's
conservation-law claim is a theorem. It is not established, and the stronger reading is false:
lattice combinations of consecutive truncations nearly double the exponent (0.9506 → 1.6846).
They do not reach 2 in the tested range, so the conclusion survives — but as measurement, not
as the "conservation law" the remark asserts.


---

## Post-review addendum (2026-11-30)

The first V3 build was returned for correction. Six defects were found, three of them introduced
by me in this revision; all are repaired, and every one was independently reproduced here in exact
arithmetic (`review_check.py`, `verify_v3rev.py`). The full record is `ERRATA_V3.md` §F. In
summary:

**What the review did not change.** The bounded-type dichotomy, the two-sided bound, the height
law, the depth law, Theorem 7.6 and its lemmas, and the exactness on the region all survive. The
reviewer's independent checks agreed: 44 230 cyclic rotations for the coprimality, the Hensel
census reproduced figure for figure, and Bugeaud–Pejković Lemma 2 confirmed as containing the
joint-limsup bound actually used.

**What it changed.** A wrong sign in the printed determinant (§F1); a proof of the identification
that fails at half the levels (§F2); a false description of the exact-exponent region (§F3); a
**false** impossibility claim about truncation combinations, which my own too-small search box had
let me call "survives testing" (§F4); a false Lean coverage sentence I had added (§F5); and a
dozen smaller repairs, including the systematic separation of single-level shadow exponents from
the asymptotic exponent, and a corrected DOI (§F6).

**What it added.** Transcendence at every non-noble slope, so the only slopes outside the reach of
the single-place argument are the countably many noble ones at or above `γ*`; `Λ ≥ 7` as a
sufficient condition for exactness; and the observation that the coprimality the exponent needs
follows from the 2009 determinant alone, which demotes Theorem 7.6 from a necessary input to a
more general statement (§F7, §F8).

**The methodological lesson, recorded because it cost the most.** The sign error survived
2.49 million exact checks because the script and the printed statement were not the same object:
`Fraction` normalises the sign into the numerator, so the code was always computing the signed
quantity while the text described the unsigned one. Exact verification at scale is worth little
against a statement that does not say what the code computes. Three of the six defects — the sign,
the half-valid proof, and the region description — are of exactly that kind, and none of them was
a numerical error.

**Still not done, and flagged rather than attempted.** The reviewer also recommends folding §7
into the general measure discussion (the restricted theorem is now a special case) and moving the
truncation experiment and the Hensel census to an appendix, leaving the main text on the
mathematical argument. Those are editorial restructurings that would touch many cross-references;
I have not made them, and they remain open for a decision.


---

## Consolidation pass (third build, 2026-11-30)

Editorial restructure plus five further mathematical corrections; full record in `ERRATA_V3.md` §G.
The mathematical core is unchanged. The corrections worth carrying forward:

1. **The sign of `Δ_k` is governed by `β`, not `γ`.** `Δ_k > 0 ⟺ p_k/q_k < β`. So it is eventually
   constant off resonance (positive below `β`, negative above) and alternates for ever only **at**
   `γ = β`. My sign remark had said "negative at upper convergents", which is false except at `β`.
2. **The threshold remark's `|2^ℓ−3^k| ≍ 2^ℓ` fails at `β`** — the wall is 1 at the first two
   convergent levels of `log₃2`. Restricted to `γ < β`; resonance carried by the numerator.
3. **The margin lemma's proof no longer invokes a height asymptotic.** The error comes from the
   defining denominator: `e/A − (1+w̃_j) = eB_j/[A(Aℓ_j+B_j)]`.
4. **The general coprimality follows from López–Stoll too**, via the odd-length continued-fraction
   representation of `p/q` plus rotation invariance (1469/1469 pairs). So the Christoffel carry
   proof is a *uniform and elementary alternative*, not a necessary input — and I have stopped
   describing it as one.
5. **The noble boundary table was a conservative upper bound for `A` in disguise**, and my own
   recomputation then truncated instead of rounding. Both fixed; the fixture `boundary.py` now
   pins all four rows to the printed digits and decides inside/outside by exact comparison.

Structure: the restricted `A(γ)=1` theorem is now a corollary of the dichotomy; the truncation
experiment, Hensel census and `829/39` counterexample live in a computational appendix; the Lean
inventory in a formal-verification appendix; the abstract is 229 words.

**Methodological note, second instalment.** The first review taught that a script and a printed
statement must be the same object. This pass taught a smaller version of the same lesson twice: a
table of *conservative bounds* printed as if exact, and then my own *truncation* printed as if
rounded. Both were caught only by writing a fixture that asserts the printed digits. Every numeric
table in the manuscript now has one.
