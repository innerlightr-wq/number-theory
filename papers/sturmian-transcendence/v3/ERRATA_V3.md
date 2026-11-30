# ERRATA_V3 — mathematical and computational corrections

Elias De Jesús · 2026-11-30. Every item was checked independently in exact arithmetic; the
script that establishes it is named. Nothing below is withdrawn on numerical grounds alone.

---

## A. Corrections to the published verification scripts (`papers/exact-2adic-sturmian-realizer-edge/verification/`)

### A1. The `j = 0` indexing defect — CONFIRMED, root cause

Two of the nine scripts build the characteristic word from `j = 0`:

- `gcd_scan.py:49` — `c = [int((j + 1) * gam) - int(j * gam) for j in range(L)]`
- `above_beta.py:45` — the same expression inside `char_word`

Since `⌊γ⌋ = 0`, the `j = 0` term prepends a spurious letter `0`, so both compute with `0c_γ`
rather than `c_γ`. Prefixes of `0c_γ` of length `q_k` are **not** standard words, lie outside the
Christoffel conjugacy class, and so fall outside Theorem 7.6, where a common factor is possible.

The other seven scripts are correct: `enriched.py:51`, `shadows.py:151` and `audit.py:64` all index
from `j = 1`; `residual.py`, `transfer.py`, `conventions.py` and `spectrum_gap.py` do not build a
characteristic word from floors in this way.

*Script:* `repro_indexing.py`, `audit_scan.py`.

### A2. The reported level is `q_k = 75`, not 74 — CONFIRMED

`gcd_scan.py`'s closing text places the gcd 10177 "at a level with `q_k = 74`". For
`γ = [0;(1,4,2)]` the convergent denominators are `1, 1, 5, 11, 16, 75, 166, 241, 1130, …`;
**74 is not among them**. The word hashed has length **75**, with `p_k = 61`. The number 74 is the
length of the prefix of `c_γ` that the spurious leading `0` displaces.

Verified with `γ = (√229 − 7)/10` — the root of `5x² + 7x − 9` in `(0,1)` — using pure integer
floors `⌊jγ⌋ = (isqrt(229j²) − 7j)//10`. Recomputing the continued fraction *from those floors*
returns `[0,1,4,2,1,4,2,…]`.

| indexing | length | ones κ | wall | gcd |
|---|---|---|---|---|
| `j ≥ 0` (published) | 75 | 60 | `2⁷⁵ − 3⁶⁰` | **10177** (prime) |
| `j ≥ 1` (standard) | 75 | **61** | `2⁷⁵ − 3⁶¹` | **1** |

*Script:* `repro_indexing.py`.

### A3. "always a single prime" is false even in the defective indexing — NEW

`gcd_scan.py`'s closing text asserts the gcds are "in this scan always a single prime". Its own
printed table contradicts this: `781 = 11·71` at `[0;(1,1,4)]` k=5, and `451 = 11·41` at the same
slope k=11.

*Script:* `audit_scan.py`.

### A4. `above_beta.py` PART 1 is contaminated; PART 2 is not — NEW

`above_beta.py` shares the defect at line 45, and `char_word` feeds PART 1. Its remark that the
`log₂ gcd` column "is 0 except for `[0;(1,5)]` at k = 7, where the gcd is 7 and `h_k` dips 3.18
below `A q_k`" is therefore an artefact. **PART 2 uses only convergents and is unaffected.**

*Script:* `audit_scan.py`.

---

## B. Corrections to `ERRATA.md` of the exponent paper

### B1. The depth law is TRUE, not false — the erratum's own conclusion was wrong

`ERRATA.md` item (2) records the indexing bug correctly but concludes that the depth law
`L_k = q_{k+1} + q_k − 2` is "false at alternate k", citing measured depths `4, 3, 26, 19, 148, 84`
against predicted `3, 9, 25, 82, 147, 567` at `γ = log₃2`.

**The depth law holds at every level.** It is now a theorem — `v₂(S_{k+1} − S_k) =
v₂(Φ(c_γ) − S_k) = q_k + q_{k+1} − 2` — proved from López–Stoll's Lemma 19 and the affine passage
(V3 Proposition on the depth law). Verified at the errata's own example in fully exact arithmetic:
every comparison with `log₃2` reduces to `2^U` vs `3^V`, and `⌊j log₃2⌋ = max{m : 3^m ≤ 2^j}`.
The convergents, certified as best-approximation records and unimodular at every adjacent pair, are
`0/1, 1/1, 1/2, 2/3, 5/8, 12/19, 41/65, 53/84, 306/485, 665/1054`.

| k | q_k | p_k | κ(W_k) | predicted | correct `j≥1` | buggy `j≥0` |
|---|---|---|---|---|---|---|
| 2 | 2 | 1 | 1 | 3 | **3** | 3 |
| 3 | 3 | 2 | 2 | 9 | **9** | 3 |
| 4 | 8 | 5 | 5 | 25 | **25** | 19 |
| 5 | 19 | 12 | 12 | 82 | **82** | 19 |
| 6 | 65 | 41 | 41 | 147 | **147** | 84 |
| 7 | 84 | 53 | 53 | 567 | **567** | 84 |

Correct indexing: 6 of 6. Buggy indexing: 1 of 6, with depths collapsing into repeated pairs
`3,3 · 19,19 · 84,84` — the "alternate k" failure the errata observed. (The errata's `4, 26, 148`
are the predicted `3, 25, 147` plus one, so that measurement used a slightly different convention;
the diagnosis is unchanged, the conclusion is not.)

*Script:* `depth_log32.py`.

### B2. ERRATA item (1) — not re-examined here

The Allikvere attribution sentence in §3.4 of the exponent paper is outside this revision's remit;
I did not re-check it. V3's own Allikvere attribution was checked and is correct.

---

## C. Corrections to Version 4 of the exponent paper

### C1. The count of artefacts is 12 over 122 levels, not 14 over 124

V4 §7.5 reports "124 levels; the `j = 0` word produces **14** nonunit gcds". The published
`gcd_scan.py` scans `k ≥ 2`, and its own printed table lists 12.

| starting level | levels | nonunit gcds |
|---|---|---|
| k ≥ 0 | 146 | 14 |
| k ≥ 1 | 134 | 14 |
| **k ≥ 2** (the published range) | **122** | **12** |

The two extra entries occur only at `k = 1`, `q_1 = 2`, for `[0;(2)]` and `[0;2,(1,1,3)]`, where
the buggy word is `00`: `κ = 0`, `c_W = 0`, wall `= 2² − 3⁰ = 3`, `gcd(0,3) = 3`. These are exactly
the `κ = 0` degenerate case that V4's own Lemma 7.4 isolates and dismisses — not obstructions, and
not Christoffel conjugates either. Correct statement: **12 genuine artefacts over 122 levels**, or
14 over 134 with the two all-zero-word levels counted and that caveat stated.

V4's other figure in that subsection is confirmed: the extreme deviation over the corrected scan is
`−2.010 log₂ q_k`, matching the reported 2.01 (attained at the trivial level `q_k = 2` of
`[0;1,1,(1,2)]`).

*Scripts:* `count_levels.py`, `audit_scan.py`, `dichotomy.py`.

### C2. The concatenation identity is mis-attributed

V4 §7.3 writes that the identity is "inherited — from [19]", i.e. Fernández–Ibáñez Prop. 5.1
(arXiv:2607.24844v1, 24 July 2026). It is **López–Stoll (2009) equation (8), p. 151**, attributed
there to **Halbeisen–Hungerbühler, Acta Arith. 78 (1997) 227–239**, whose function `φ` is
identically `c_w`. See `ATTRIBUTION_AUDIT.md` item 1. This *strengthens* Theorem 7.6's novelty.

---

## D. Corrections to Hexagon Version 2 (arXiv:2611.00108v2)

Three genuine defects, two overstatements, four clean. Full reasoning in `RESEARCH_REPORT.md` §9.

| # | location | status | correction |
|---|---|---|---|
| D1 | §2.4, and Step 5 of §3.1 | **defect** | "a rational `r` has `ω₁^{(2)}(r) = ∞`". Under the paper's own convention (6) — infinitely many **reduced** `r` — the value is **0**. For `ξ = a/b` (b odd) and reduced `p/q ≠ ξ` with `q` odd, `|ξ−r|₂ = |aq−bp|₂ ≥ 1/((|a|+b)H)`, so `|ξ−r|₂ ≤ H^{−(1+w)}` forces `H^w ≤ |a|+b`. The value `∞` belongs to the *polynomial* (Mahler) formulation, via `P_n(X) = n(bX−a)`. Consequence: the approximant family **does** exclude rationality by itself, so Prop. 2.10 is an independent confirmation, not a necessary input. No theorem is damaged. |
| D2 | Step 1 of §3.1 vs §3.2 | **defect** | Step 1 Case F fixes `max(2A,2) < e < ice` **using (T)**, yet §3.2 proves Theorem 1.2 — stated for every irrational γ — by taking "any real number below `ice`". Repair: Steps 2–4 need only `e > 2` (Prop. 2.3 needs prefix power ≥ 2); `e > 2A` is needed only at Step 5 for Theorem R. Since `ice ≥ 1+φ > 2` always, `e ∈ (2, ice)` is always available and `sup(e/A − 1) = ice/A − 1`. **Theorem 1.2 is true as stated**; the proof needed the weaker threshold. |
| D3 | §1.4 | **defect** | "the Sturmian words form a measure-zero, **countable-slope** subfamily". The slopes are **uncountable** (every irrational in `(0,1)`, a set of full Lebesgue measure), as are the intercepts at a fixed slope. "measure-zero" is right (zero entropy in `{0,1}^ℕ`). What is countable is the set of intercepts reached by shifting one word, `{{mγ} : m ∈ ℤ}` — which §8.1 states correctly. |
| D4 | §8.2 | **overstatement** | "the limit of `ω₁^{(2)}` along the levels **is** `(1+φ)/A(γ) − 1`". From (10) alone only `liminf ω₁ ≥ …` follows; equality needs the height **lower** bound, which V2 lacks (and Remark 7.4 says so). V3 may now assert the equality, because Theorem 7.6 ⟹ the height law supplies it. |
| D5 | Theorem 7.3 | **overstatement** | "there is an **effective** `C > 0`". Lemma 7.2's proof twice absorbs exceptions into `C` without exhibiting a bound, and the index `N` depends on unquantified convergence rates. Computable in principle for a given bounded-type slope; not exhibited. V3 says "finite", with the reason stated. |
| D6 | Remark 5.2 | **overstatement (scope)** | "No linear combination of two consecutive truncations can therefore cross the threshold" does not follow from the product-formula computation by the stated "therefore", and the remark carries no epistemic tier. Measured: over all lattice vectors `u(P_N,Q_N)+v(P_{N+1},Q_{N+1})`, `|u|,|v| ≤ 24`, `8 ≤ N ≤ 44`, odd denominator, within certified precision, the best exponent is **1.684597** against **0.950642** for a single truncation and a threshold of **2**. So the threshold is not crossed in the tested range — but combinations **do** improve the exponent substantially, so a wording like "cannot improve" would be **false**. V3 marks it T3 and quotes the ceiling. *Script:* `lincomb.py` (which also verifies Prop. 5.1 exactly for `N = 1..47` and `v₂(Ξ−Ξ_N) = S_N` for `N = 1..45`). |
| D7 | §1.6 | **clean, understated** | The Hensel census is correctly scoped and tiered T2. Extended in V3 from `n ≤ 6` to `n ≤ 11` using 25 779 certified digits; the `n ≥ 12` shortfalls (4, 316, 3325) match the coupon-collector expectation (7.6, 352.7, 3399.7), so they are a sampling artefact and not evidence against full complexity. Still T2. *Script:* `hensel.py`. |
| D8 | §1.6, §8.2 | **clean, citation missing** | "`2^ℓ − 3^k` are not S-units for any fixed finite S" is true but unsupported in V2. It follows from the finiteness theorem for two-term `S`-unit equations (`2^ℓ/u − 3^k/u = 1`): Evertse 1984, Evertse–Győry 2015. Only finiteness is used, so the ineffectivity costs nothing. V3 supplies the citation. |
| D9 | Remark 2.7 | **clean** | The treatment of `ice(1c_γ)` is careful and correct: odd levels only are recovered from the `1c_γ` depth law, the even-level failure is stated explicitly, and the limsup over all `k` is quoted as Berthé–Holton–Zamboni's. **No exact formula for `ice(1c_γ)` is asserted**, and none should be in V3 without proof — `1c_γ` is not characteristic, so Prop. 2.6 does not apply to it. |
| D10 | §8.2, Question 8.2 | **clean** | The multi-place discussion is appropriately scoped: Allikvere settles the question affirmatively, Cassidy's sketch is labelled unaudited, and the three-forms cost accounting (`H^{−3−ε}` vs `H^{−2−ε}`) is stated as such. |
| D11 | Remark 7.4 | **superseded** | Its stated open question — whether `gcd(c_W, 2^ℓ−3^k)` can be large enough to make `h_k ≪ A(γ)q_k` — is answered: **the gcd is 1**. The remark is replaced in V3 and the restriction `γ ≤ β` is lifted. |

### Retained unchanged from V2

The single-place Ridout argument in full: Step 1's case split, Step 2's primitive-root reduction and
Prop. 2.3, Step 3's exponent, Step 4's distinctness via injectivity of Φ, Step 6's `ℚ`-affine
transfer along the shift orbit, Lemma 3.1's fixed margin `δ = κ/2A(γ)` against the
`O(log log H / log H)` Liouville slack, Corollary 1.4's range, Theorem 6.1, the `γ*` arithmetic of
§3.4, and the §2.4 footnote refusing the several-primes form of Ridout's theorem with its exact
quartic witness `X⁴ − 3X³ + 2X + 6`.

---

## E. Negative controls retained, not deleted

Per the brief, the incorrectly indexed examples are preserved as regression fixtures. All twelve
`j = 0` artefacts over the published twelve slopes with `q_k ≤ 2200` are printed by
`audit_scan.py` (slope, k, q_k, gcd, κ):

`[0;(1)]` k=5 q=8 g=7 κ=4 · k=9 q=55 g=23 κ=33 · k=15 q=987 g=5 κ=609;
`[0;(1,1,2)]` k=5 q=12 g=37 κ=6 · k=11 q=456 g=13 κ=264;
`[0;1,3,(1)]` k=15 q=1741 g=5 κ=1363;
`[0;(1,5)]` k=7 q=329 g=7 κ=280;
`[0;(1,1,4)]` k=5 q=20 g=781 κ=10 · k=7 q=111 g=7 κ=60 · k=11 q=2040 g=451 κ=1120;
`[0;1,1,(1,2)]` k=9 q=153 g=7 κ=96;
`[0;(1,4,2)]` k=5 q=75 g=10177 κ=60.

The two `κ = 0` degenerate levels of §C1 are printed by `count_levels.py` at `kstart = 1`.
The buggy depth sequence `3,3,19,19,84,84` at `γ = log₃2` is printed by `depth_log32.py`
alongside the correct one.

---

## F. Corrections to Version 3's own first draft (post-review pass, 2026-11-30)

The first build of the V3 manuscript was returned for correction. Six defects were found in it,
three of which I had introduced in this revision. All are now repaired in the manuscript, and the
items below are the record. Credit for finding them is the reviewer's; every one was independently
reproduced here in exact arithmetic (`review_check.py`, `verify_v3rev.py`).

### F1. The reduced numerator lost its sign — **a wrong theorem, now corrected**

The depth-law proposition printed `S_k = N_k/D_k` with `N_k = c_{W_k}` and
`D_k = |2^{q_k} − 3^{p_k}|`. But `c_{W_k} > 0` always, while `Δ_k := 2^{q_k} − 3^{p_k}` is negative
at upper convergents, so that pair represents the **wrong rational number**, and the determinant
identity fails. The correct statement is

    Δ_k = 2^{q_k} − 3^{p_k},   D_k = |Δ_k|,   N_k = sgn(Δ_k)·c_{W_k},
    N_{k+1}D_k − N_kD_{k+1} = ±2^{q_k+q_{k+1}−2}.

At `γ = log₃2` the sign alternates at **every** level (`+,−,+,−,+,−,…`), so this is not a
small-index exception:

| k | W_k | c_{W_k} | Δ_k | S_k |
|---|---|---|---|---|
| 2 | 10 | 1 | 1 | 1 |
| 3 | 101 | 7 | −1 | −7 |
| 4 | 10110110 | 421 | 13 | 421/13 |

Unsigned determinants: `7−1 = 6`, `421−91 = 330` — neither a power of 2. Signed: `−7−1 = −8 = ±2³`,
`421+91 = 512 = 2⁹` ✓. **Why the verification suite did not catch it:** `verify_ls.py` builds the
shadow as `Fraction(phi(W), 2**q − 3**p)`, and Python's `Fraction` normalises the sign **into the
numerator**. The script was therefore computing the signed object all along while the printed
proposition described the unsigned one. This is the sharpest lesson of the review: millions of
exact checks cannot detect a theorem stated with the wrong sign, because the script and the
statement were not the same object. The manuscript now carries the worked table above as a remark,
so the two cannot drift apart again.

### F2. The identification `S_k = (3R_k+1)/2` had a one-line proof that fails at half the levels

The printed proof asserted that `W_k` and `v_k` are the length-`q_k` prefixes of `c_γ` and `1c_γ`
respectively. The second half is false at **lower** (even) convergents: there the length-`q_k`
prefix of `1c_γ` is `1M1`, not `v_k = 1M0`. Measured: `v_k` is that prefix at **36 of 76** levels
tested and fails at the other **40** — i.e. at every lower convergent.

The identity is true; it needs the two-case calculation, which the manuscript now gives. With
`Δ = 2^q − 3^p`, `C = c_M` and `κ(M) = p−1`:

    c_{1M0} = 3^{p−1} + 2C,     c_{M01} = 3C + 2^{q−1},     c_{M10} = 3C + 2^{q−2},

and then at an upper convergent (`k` odd, `R = c_v/Δ`, `W = M01`) one gets
`(3R+1)/2 = (3C + 2^{q−1})/Δ = c_{M01}/Δ`, while at a lower convergent
(`k` even, `R = (3c_v − 2^{q−1})/(3Δ)`, `W = M10`) one gets
`(3R+1)/2 = (3C + 2^{q−2})/Δ = c_{M10}/Δ`. All three carry identities and both branches verified
exactly at 76 levels across 9 slopes. The order of the proposition is now reversed: the word
description is proved first, then used.

### F3. "Region (19) fails exactly at the golden-tail slopes" — **false in both directions**

A non-noble counterexample: `γ = [0;1,10,(2)] = 0.9123899343…`, whose continued fraction is
eventually all **2**'s, has `λ = Λ = 1+√2`, `A = 1.4461038…`, `Θ = 2.3609740…` and
`1+F(λ) = 2.7738866…`, so the region **fails**. Certified without decimals: with `r = 1+√2` the
region is equivalent to `(r−1)A² + 2(1+r)A − (1+r)² ≤ 0`, whose left side is increasing in `A > 0`
and already equals `(209√2 − 240)/400 = +0.13892659… > 0` at `A = 27/20`, while `A > 27/20` here.

Conversely the golden slope itself — noble, `λ = Λ = φ` — **satisfies** the region (it is the first
row of the manuscript's own table). So the region is not a condition on the continued-fraction
tail at all, and is now defined only by the inequality `1 + Aλ/(1+λ−A) > (1+Λ)/A`.

This also separates two things I had conflated: **nobleness** governs *transcendence* (§F6 below),
while the **region** governs *exactness*, and `[0;1,10,(2)]` lies on opposite sides of the two.

### F4. The linear-combination claim is **FALSE** — see §D6 as revised, and the correction there

My own earlier verdict ("survives testing but unproved") was wrong, because my search box
`|u|,|v| ≤ 24` was far too small. Withdrawn in the manuscript, with the counterexample and the
general representability argument printed. Details in `RESEARCH_REPORT.md` §9 Issue 5.

### F5. The Lean coverage sentence I added was false

I wrote that the development "covers Theorems 1.2–1.3 and Corollary 1.4". The repository's own
`STATEMENTS.md` records **Theorem 1.2 as not formalised** and **(T) as not a stated Lean
hypothesis**; only Corollary 1.4 is proved in full. The manuscript now carries a
theorem-by-theorem table (its §1.7) taken from that inventory. See `LEAN_AUDIT_V3.md`.

### F6. Smaller repairs, all applied

| item | repair |
|---|---|
| `ω₁ ≥ 1 for every ξ ∈ ℤ₂` | restricted to **irrational** `ξ`, consistent with `ω₁(rational) = 0` |
| Step 5 still said `ω₁(rational) = ∞` | the stale paragraph is deleted; rationality is excluded by the approximants themselves |
| the "Mahler formulation gives ∞" explanation | **withdrawn**: the Mahler exponent of Bugeaud–Kekeç carries `0 < |P(ξ)|_p`, so vanishing polynomials do not give `∞` either. Only the convention actually used is now described |
| Theorem 8.9's distinctness argument | now runs through the strictly increasing **depths**; the reduced denominators need not be monotone, and at `γ = β` they are not (`|Δ₂| = |Δ₃| = 1`) |
| Lemma 3.1 asserted `w_j → 1+δ` | replaced by a **certified** exponent `1+w̃_j := eℓ_j/(Aℓ_j + log₂(3ℓ_j) + log₂3)`, which is all the transcendence argument needs; the limit for `w_j` would require a height lower bound that §3 does not have |
| finite vs asymptotic exponents | a separate symbol `w^sh(R) := v₂(ξ−R)/log₂H(R) − 1` is introduced and used in **every** numerical table; `ω₁`/`μ₂` now appear only where an infinite family or an upper-bound theorem justifies them. The figures 16.886 and 23.274 and the boundary-table labels are relabelled accordingly |
| Hensel census interpretation | confined to what it establishes: the digit word is **not Sturmian** (2048 ≠ 12 at `n = 11`) and admits no bound `Cn` with `C < 186.2`; the coupon-collector comparison is flagged heuristic, since overlapping windows are not independent trials. Full complexity, non-automaticity and the failure of every criterion are **not** claimed. The stale "3000 Hensel digits" is now 25 779 |
| "computable in principle" (effectivity) | deleted; boundedness of the partial quotients does not supply the convergence data needed to choose the index |
| integer targets | a finite rational measure **does** restrict to integers, so the bounded-type results give an *ineffective* integer bound; what is open is the *effective* one, which is Houze's contribution. Stated explicitly |
| "the Liouville blow-up does not descend to ℤ" | softened to "**this construction** does not establish an integer Liouville property" |
| `[19, ?]` | the `S`-unit citation now resolves (`Evertse84`, `EvertseGyory15`) |
| malformed Proposition heading showing literal `LS09` | `\cite` removed from the optional argument |
| `[9, Lem. 3]` for `μ₂ ≥ 2` | **withdrawn**: Bugeaud–Kekeç has no such lemma. Now cited to `DJexp` Prop. 7.1, which proves it in full by a 2-adic pigeonhole |
| DOI of Bugeaud–Kekeç | **corrected to 10.1017/S0004972718000515** (verified against the publisher's record: Bull. Aust. Math. Soc. **98** (2018), no. 2, 203–211). My `refs.bib` had `…000345` |
| "Allikvere's is the earliest" | separated: Pham (22 July) is earliest on **irrationality**; Allikvere (25 July) is earliest on **transcendence**, and first anywhere |
| "no statement of Versions 1–2 is withdrawn" | corrected — one subsidiary conclusion now *is* withdrawn. The version history says which |

### F7. Two new corollaries, both from the reviewer, both verified

- **Transcendence at every non-noble slope.** If `Λ < ∞` and `a_{k+1} ≥ 2` infinitely often then
  `r_k ≥ 2 + 1/r_{k−1}` along those indices, so `Λ ≥ 2 + 1/Λ`, i.e. `Λ ≥ 1+√2`. Hence
  `ice = 1+Λ ≥ 2+√2 = 3.4142136… > 3.1699250… = 2log₂3 ≥ 2A(γ)`, so **(T) holds at every
  non-noble slope, irrespective of its size**, and `μ₂ ≥ (2+√2)/log₂3 = 2.1541289215… > 2`.
  The only slopes left outside the single-place argument are the **countably many noble ones with
  `γ ≥ γ*`**. This sharpens Corollary 1.4 substantially and replaces the vaguer §8.2 remark about
  "large partial quotients". Verified at 8 non-noble slopes.
- **`Λ ≥ 7` ⟹ exactness.** Since `F` is non-increasing for `A ≥ 1` and `λ ≥ 1`,
  `1+F(λ) ≤ 1 + A/(2−A) = 2/(2−A)`, so the region holds once `Λ ≥ 2A/(2−A) − 1`, whose supremum
  over `A ≤ log₂3` is `6.6376833586… < 7`. Verified at 4 slopes.

### F8. The coprimality the exponent needs follows from the 2009 determinant alone

The reviewer observed, correctly, that the signed adjacent determinant can be derived from
López–Stoll's Lemma 19 and the affine identification **without any coprimality input**, and that
coprimality then falls out: a common divisor of `c_{W_k}` and `Δ_k` divides
`±2^{q_k+q_{k+1}−2}` and divides the odd `Δ_k`, hence is 1. Verified at 67 levels.

The manuscript now presents this short route as the one the exponent results use, and
**Theorem 7.6 as a strictly more general statement** — it covers every rotation of every
Christoffel word for every coprime `0<p<q`, whereas the determinant route reaches only the two
rotations `M10`, `M01` that arise as convergent prefixes. The claim that the canonical coprimality
was inaccessible from the 2009 identities is **withdrawn**; see `ATTRIBUTION_AUDIT.md`.

---

## G. Consolidation pass (2026-11-30, third build)

A coordinated editorial restructure, together with five further mathematical corrections. All
verified; the fixtures are named and each is tied to the exact printed statement.

### G1. Mathematical corrections

| # | item | correction | fixture |
|---|---|---|---|
| G1a | the sign of `Δ_k` | The sign remark said `Δ_k` is "positive at lower convergents and negative at upper ones". **False.** `Δ_k = 2^{q_k}−3^{p_k} > 0 ⟺ q_k > p_k log₂3 ⟺ p_k/q_k < β`, so the sign is governed by `p_k/q_k` against **β**, not against `γ`. Hence it is eventually `+` for `γ < β`, eventually `−` for `γ > β`, and alternates for ever **only at `γ = β`** — where alone it tracks lower/upper. So `N_k = −c_{W_k}` infinitely often precisely when `γ ≥ β`; the unqualified "infinitely often" is corrected everywhere | `sign_check2.py`, `verify_v3rev.py` (7) |
| G1b | the margin lemma's proof | removed the stale `log₂H_j ≍ A(γ)ℓ_j`, which is the height lower bound that is *not* available for an arbitrary family. The error is now computed from the defining denominator alone: with `B_j = log₂(3ℓ_j)+log₂3`, `e/A − (1+w̃_j) = eB_j/[A(Aℓ_j+B_j)] = O(log ℓ_j/ℓ_j)` | `verify_v3rev.py` (9), 4000/4000 |
| G1c | the threshold remark | its claim that `|2^ℓ−3^k| ≍ 2^ℓ` for `γ ≤ β` is false **at** `β`, where `2^ℓ` and `3^k` have the same order and the wall can be as small as 1 (it is 1 at the first two convergent levels of `log₃2`). Restricted to `γ < β`; the resonance case is carried by the numerator estimate `c_{W_k} ≥ 2^{q_k−2}` | `review_check.py` |
| G1d | `w^sh` | now defined only where `H(R) > 1` and `0 < |ξ−R|₂`, so that both sides are finite. The sweep separating individual exponents from `ω₁`/`μ₂` is completed: the "Trend of `ω₁`" heading, the two "certified lower bound" phrasings, and the ambiguous equality claim in the slopes-above-`γ*` subsection are all corrected | — |
| G1e | the general coprimality | **also follows from the inherited determinant**: take the odd-length continued-fraction representation of `p/q` (every rational has exactly two, of consecutive lengths), extend it to an irrational slope with `|q_kγ−p_k|` small, so that `p_k/q_k = p/q` at an **upper** convergent and `W_k = M01`; the signed determinant gives the gcd there, and eq. (21) — which needs no Christoffel theory — spreads it to every rotation. Stated as a proposition. The Christoffel carry proof is retained and described as a **uniform formulation and an alternative elementary proof**, not as a necessary input | `oddindex.py`, 1469/1469; `verify_v3rev.py` (8), 603/603 |

### G2. A further numerical correction found while recomputing

The noble boundary table printed `A = 1.302873, 1.345503, 1.420205` with limits
`1.009432, 0.945766, 0.843419`. Those are a **deliberate upper bound for `A` paired with the
matching lower bound for the limit** — conservative and correct, but unlabelled. Recomputed from the
exact quadratic slopes `[0;1,a,(1)]`:

| slope | γ | A(γ) | lim w^sh | side of γ* |
|---|---|---|---|---|
| `[0;(1)]` | 0.61803399 | 1.00000000 | 1.61803399 | inside |
| `[0;1,4,(1)]` | 0.82200179 | 1.30284201 | 1.00947925 | inside |
| `[0;1,5,(1)]` | 0.84889772 | **1.34547106** | 0.94581219 | outside |
| `[0;1,8,(1)]` | 0.89602865 | **1.42017181** | **0.84346287** | outside |

My own first attempt at this table **truncated** rather than rounded, giving `1.34547105`,
`1.42017180`, `0.84346286`; the fixture caught it. Inside/outside is decided by the exact
comparison `1+φ` against `2A`, never by the displayed decimals. Fixture: `boundary.py`, 4/4 rows.

### G3. Global consistency

- The integer-target scope is now stated the same way in the introduction, the non-claims and the
  open-problem subsection: a finite rational measure **does** restrict to integers, so the
  bounded-type results give an integer bound — but ineffectively, with an exponent far from 2, and
  with nothing at `γ = β`. The effective bound is Houze's.
- "This remains open" is reconciled: at the critical slope and intercept 0 the integer problem is
  answered effectively by `Houze26`, and at every intercept there are the bounds reported by
  `Weaver26`; neither proof was inspected, and both are labelled source-reported. What remains open
  is what *this paper's* methods could add.
- The categorical claim that every digit-based criterion provably fails is replaced throughout by
  the accurate one: their Hensel-digit hypotheses **have not been established**. The finite census
  proves non-Sturmian behaviour at `β` and no bound `Cn` with `C < 186.2`; it does not prove
  non-automaticity or the failure of an asymptotic linear bound.
- The withdrawn conservation-law interpretation is removed from the epistemic-tier list, not merely
  qualified.
- The limitations in the slopes-above-`γ*` subsection are those of the **convergent-shadow
  criterion**, not of transcendence and not of every single-place argument — and by the non-noble
  corollary that criterion already reaches every non-noble slope.
- The rational-target control no longer claims the exponents "must" be `≤ 1`; the bound is
  height-dependent, `w^sh(r) ≤ log₂(2H(ξ))/log₂H(r)`, and the observations are reported as such.
- Matching bounds are distinguished from mere upper bounds wherever the region is discussed.

### G4. Editorial restructure

- The restricted bounded-type section is folded into the exponent section: its two measure lemmas
  become a subsection there, and its theorem becomes the **corollary** `A(γ) = 1` of the general
  dichotomy — retained because it needs only the elementary measure lemma, not Bugeaud–Pejković.
- The truncation comparison, the Hensel census and the `829/39` counterexample with its
  representation argument move to a **computational appendix**; the Lean inventory moves to a
  **formal-verification appendix**, each with a one-line main-text pointer.
- The abstract is rewritten to 229 words around the exponent classification, the exactness results
  and the transcendence corollaries.
- Title and filenames unchanged. PDF `/Title`, `/Author`, `/Subject` and `/Keywords` now set.

### G5. Unresolved

Nothing in the review list is left unaddressed. Two things remain genuinely open and are flagged as
such in the manuscript: a **matching** upper bound for `μ₂` where `1 + F(λ) > Θ`, and the
effective integer target at a general slope. One dependency is stated but not inspected: the proofs
of `Houze26` and `Weaver26`.
