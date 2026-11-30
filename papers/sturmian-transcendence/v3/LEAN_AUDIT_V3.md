# Lean coverage and axiom audit — Version 3

Elias De Jesús · 2026-11-30 · `papers/sturmian-transcendence/lean`

Toolchain `leanprover/lean4:v4.34.0`, mathlib `v4.34.0`. Built here against an existing
mathlib build of the same toolchain. **`lake build Sturmian` completes successfully
(3227 jobs), warnings only.**

## State before this revision

- Exactly **one** axiom in the whole development: `Sturmian.ridout_single_prime`
  (`Sturmian/Axioms.lean`, the only file permitted to contain `axiom`). It is an external
  published theorem — Ridout, in Bugeaud–Kekeç's single-prime form — not proved there and not
  expected to be.
- **Zero `sorry`** outside `Stubs/TODO.lean`, which is an explicitly labelled stub file
  containing four (`bhz_floor`, `ice_formula`, `conjugate_of_standard`, `complements`), all
  with statement `True`. I re-ran the census: the only `:= sorry` occurrences in the tree are
  those four.
- Every main theorem depends on `ridout_single_prime` and nothing else;
  `one_add_phi_le_ice`, `two_lt_ice`, `twelve_fifths_le_ice` depend on **no** axiom beyond
  Lean's own.
- `Sturmian/Exponent.lean` already carries the exponent apparatus: `mu2`, `mu2_le_of_measure`,
  `measure_eventually_of_exponents`, `threshold_collapse` (the `λ > 1` collapse of
  `max(1+Λ, 1+Λ/λ)` to `1+Λ`), `mu2_eq_one_add_Lambda`, and distortion-transfer lemmas. The
  word combinatorics enters there as explicit **hypotheses**, as the module docstring states.

## What Version 3 adds: `Sturmian/Coprime.lean`

New module, imported from the root. **No new axiom, no `sorry`.** Seven declarations:

| declaration | content |
|---|---|
| `cw_add` | the concatenation identity `c_{AB} = 3^{κ(B)}c_A + 2^{|A|}c_B` on the development's own `cw`, by induction via `cw_succ`. (The companion `ones_add` was already in `Word.lean`.) |
| `rotation_identity` | equation (21): `2^a(3^{kA}c_B + 2^b c_A) − 3^{kA}(3^{kB}c_A + 2^a c_B) = (2^{a+b} − 3^{kA+kB})c_A` |
| `dvd_rotation_transfer` | the divisibility form of (21) |
| `wall_odd` | `¬ 2 ∣ (2^q − 3^k)` for `q ≥ 1`, via `ZMod 2` |
| `not_three_dvd_wall` | `¬ 3 ∣ (2^q − 3^k)` for `k ≥ 1`, via `ZMod 3` |
| `isUnit_of_dvd_wall_of_dvd_smooth` | a common divisor of the wall and of `2^e3^f` is a unit — the separation step, by ruling out every prime factor in `ℕ` |
| `shadow_gcd_eq_one_of_commutator` | **Theorem 7.6, arithmetic core**: if `d` divides the wall and both `c_UV`, `c_VU`, and `c_UV − c_VU = 2^e3^f`, then `IsUnit d` |

`#print axioms` on all seven:

    'Sturmian.cw_add'                            : [propext, Classical.choice, Quot.sound]
    'Sturmian.rotation_identity'                 : [propext, Quot.sound]
    'Sturmian.dvd_rotation_transfer'             : [propext, Quot.sound]
    'Sturmian.wall_odd'                          : [propext, Classical.choice, Quot.sound]
    'Sturmian.not_three_dvd_wall'                : [propext, Classical.choice, Quot.sound]
    'Sturmian.isUnit_of_dvd_wall_of_dvd_smooth'  : [propext, Classical.choice, Quot.sound]
    'Sturmian.shadow_gcd_eq_one_of_commutator'   : [propext, Classical.choice, Quot.sound]

So all seven rest on Lean's three standard axioms only — **not** on `ridout_single_prime`, and
on nothing new. The axiom count for the development is unchanged at one.

## What is NOT formalised, and is not claimed to be

Stated plainly, because the brief requires it and because the distinction matters:

- **Lemmas 7.3 and 7.5** — that the one-place rotation of a Christoffel word differs from it in
  exactly two adjacent letters, and that the resulting commutator equals `2^{q₊−1}3^{p₋}`. These
  are the word-combinatorial inputs; in `Coprime.lean` they appear as hypotheses of
  `shadow_gcd_eq_one_of_commutator`. Formalising them needs Christoffel/Farey theory that
  mathlib does not have.
- **López–Stoll's Lemma 19** and the corrected adjacent determinant. Formalisable in principle
  (a two-term recursion determinant plus a telescoping exponent), not attempted here.
- **The bounded-type dichotomy** and the exact-exponent corollary. `Exponent.lean` has the
  abstract measure machinery, but the Bugeaud–Pejković joint-limsup lemma is not formalised and
  neither are the height and depth laws as statements about `c_γ`.
- **§7 of the manuscript** (the bounded-type measure) and the whole of the new §
  (determinant / coprimality / dichotomy) beyond the arithmetic core above.

**The revised manuscript is therefore NOT formally verified as a whole, and must not be
described as such.**

> **Correction.** An earlier draft of this audit, and a sentence I added to the manuscript's
> epistemic-tiers subsection, said the development "covers Theorems 1.2–1.3 and Corollary 1.4".
> **That is false**, and the repository's own `STATEMENTS.md` says so. The accurate coverage,
> taken from that inventory:
>
> | result | in Lean? |
> |---|---|
> | Prop. 2.1 (isometry), Prop. 2.2 (periodic shadows), Prop. 2.4 (height of a shadow) | proved |
> | Def. 2.5 (`ice`) | formalised |
> | Prop. 2.6 (the `ice` formula) | **not formalised**, and not used |
> | Prop. 2.8 (`ice ≥ 1+φ`) | inequality proved; equality case not |
> | Prop. 2.10 (irrationality) | not used at all |
> | Theorem R | **axiom** |
> | **Theorem 1.2** (quantitative `ω` bound) | **NOT formalised** |
> | Theorem 1.3 (transcendence under (T)) | conclusion proved at `γ < γ*`, shifts included; **(T) is not a stated Lean hypothesis** |
> | **Corollary 1.4** (unconditional range) | **proved in full**, shifts included |
> | Theorem 6.1 (Liouville alternative) | **not formalised** |
> | Theorem 7.3 (bounded-type measure) | **not formalised** |
> | Theorem 7.6 (Christoffel coprimality) | arithmetic core proved (below); Lemmas 7.3 and 7.5 are hypotheses |
> | §4, §5, §8 (the exponent section), §9 | **not formalised** |
>
> The manuscript now carries this table verbatim as its own §1.7, so the claim and the
> inventory cannot drift apart again. *Credit: the reviewer caught this by checking the
> inventory at the cited tag.*

Also machine-checked, with no axiom: `ice(c_γ) ≥ 1+φ`, `ice(c_γ) > 2`, the irrationality of
`log₃2`, the 2-adic Liouville inequality, and the exclusion of rational targets.

## Natural next steps, in order of feasibility

1. **López–Stoll's Lemma 19** — self-contained: define `P_k, Q_k` by the recursion, prove
   `D_k = −A_{k+1}D_{k−1}` and the telescoping exponent. No new mathlib theory needed.
2. **`gcd(P_k,Q_k) = 1`** — immediate from 1 plus oddness of `Q_k`.
3. **`1 + λ − A(γ) ≥ 2 − log₂3 > 0`** — a one-line real inequality; gives the finiteness half
   of the dichotomy once the rest is in place.
4. **Lemma 7.3** — needs a Christoffel-word API (standard factorisation, Farey parents, central
   words). This is the real cost, and it would be worth building for its own sake.
5. Lemma 7.5 then follows from 4 by the suffix-count argument, and Theorem 7.6 closes against
   `shadow_gcd_eq_one_of_commutator`, which is already proved.
