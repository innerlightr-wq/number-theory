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
