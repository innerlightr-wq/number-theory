# Exact 2-Adic Irrationality Exponents and the Critical Sturmian Realizer Edge of the 3x + 1 Map

**DOI:** [10.5281/zenodo.24426774](https://doi.org/10.5281/zenodo.24426774) ·
Elias De Jesús ([ORCID 0009-0007-0190-9143](https://orcid.org/0009-0007-0190-9143)) ·
Technical note, 21 November 2026 · 19 pages · CC BY 4.0

Deposited as a supplement to
[*The Sturmian–Mahler Edge of the Accelerated Collatz Realizer Problem*](https://doi.org/10.5281/zenodo.22917246).
The deposited PDF is in [`paper/`](paper), with its LaTeX source and bibliography.

## Summary

A synthesis, not a replacement for the proofs it builds on. It makes explicit the exact 2-adic
irrationality exponent that follows from the author's deposited transcendence manuscript, proves
a sharp gap in the values that exponent can take, identifies the Collatz realizer edge with the
critical Sturmian slope by an exact identity, and separates three notions of approximation that
are easy to conflate — by all rationals, by positive integers, and the induced lower bound on
least realizers. Where recent results of other authors are stronger, the note says so and uses
theirs.

Throughout, `Φ` is the Bernstein–Lagarias conjugacy map, `c_γ` the characteristic Sturmian word
of irrational slope `γ` with convergent denominators `q_k`, `A(γ) = max(1, γ log₂3)`, and
`μ₂ = 1 + ω₁⁽²⁾` the rational 2-adic irrationality exponent in the `H(r)^{-μ}` normalisation.

## Main results

### A. The exact 2-adic irrationality exponent

For every irrational `0 < γ ≤ log₃2`,

```
μ₂(Φ(c_γ)) = 1 + limsup_k q_{k+1}/q_k = ice(c_γ).
```

Both sides are `+∞` exactly when the partial quotients of `γ` are unbounded; for bounded type
both are finite and the value is attained. This is an **exact consequence made explicit** from
Theorems 1.2, 6.1 and 7.3 of the deposited transcendence manuscript — the lower bound is
Theorem 1.2 at `A(γ) = 1`, the upper bound is Theorem 7.3 once one observes that
`λ = liminf q_{k+1}/q_k > 1` always, so its threshold `max(1+Λ, 1+Λ/λ)` collapses to `1+Λ`, and
the unbounded case is Theorem 6.1. With the joint-limsup form of the measure lemma
(Bugeaud–Pejković, Lemma 2) even that observation is unnecessary.

**Sharp spectral gap.** `μ₂(Φ(c_γ)) ∈ {φ²} ∪ [2+√2, ∞]`, and **both endpoints are attained** —
`φ² = 2.6180…` at `γ = 1/φ`, `2+√2 = 3.4142…` at `γ = √2−1`. The continued-fraction inequality
`Λ ≥ 2 + 1/Λ` behind it is Houze's Remark 24; the abstract form, the attainment and the
consequence for `μ₂` are new here.

**Scope.** This is the characteristic word and its tail-equivalence class only. At an arbitrary
Sturmian intercept the proved statement is the lower bound of §B, and nothing more; the
conjectural equality there is `μ₂(Φ(s)) = Dio(s)`, whose missing input is problem (1) of §12 of
the irrationality manuscript. **The classification is not extended to arbitrary intercepts.**

### B. The symbolic Diophantine exponent

`Dio(w)` is the Adamczewski–Bugeaud exponent, the supremum of `L/|UV|` over shadows `(U,V,L)`
with `|V| → ∞`; `ice(w)` is the same supremum restricted to empty preperiod, so `Dio ≥ ice`,
and strictly for words whose repetitions are not initial (a rotation coding can have `ice = 1`).

Reading Allikvere's shadow height bound as a lower bound on the exponent gives, for every
balanced `w` of density `δ`,

```
μ₂(Φ(w)) ≥ Dio(w) / max(1, δ log₂3),
```

strictly stronger than Theorem 1.2 of the transcendence manuscript, which uses `ice`. Combining
this with §A yields a purely combinatorial identity, obtained from a 2-adic classification:

```
Dio(c_γ) = ice(c_γ) = 1 + limsup_k q_{k+1}/q_k    for every irrational 0 < γ ≤ log₃2.
```

Allowing a preperiod does not improve the repetition ratio of a characteristic Sturmian word of
subcritical slope. Exhaustive search over all shadows with `|UV| ≤ 34` at four slopes finds the
maximiser always at `U = ∅` and never above `1+Λ`.

### C. The Sturmian–Mahler transfer identity

With `α = log₂3`, accelerated valuation word `S_j = ⌊jα + β*⌋`, and `Ξ_{α,β*}` the Hecke–Mahler
value of the realizer edge,

```
Ξ_{α,β*} = Φ(v(β*)),
```

exactly, with **no sign change and no affine correction**. Here `v(β*)` is the parity word of the
same orbit: an accelerated letter `d` contributes the block `1 0^{d−1}`, so the ones of `v(β*)`
sit at the Beatty positions `{⌊jα + β*⌋}`, and `v(β*)` is the mechanical word of slope
`γ = 1/α = log₃2` and intercept `−β*/α mod 1` in the upper convention. At `β* = 0`,
`v(0) = 1·c_{log₃2}`.

This is the unifying statement of the note. It ties together the accelerated valuation words of
the June realizer note, mechanical/Sturmian codings, the Bernstein–Lagarias conjugacy, least
positive realizers (which are the Hensel truncations of `Ξ`), and positive-integer 2-adic
approximation (which is what bounds those realizers from below). The slope entry is the content:
`log₃2` is exactly where `A(γ) = 1` with equality, so the realizer edge does not sit near the
critical slope — it *is* that slope. At `β* = 0` the identification is also in Houze's §1.3 and
in Theorem 4.1 of the June note; the general-intercept form and the intercept dictionary are
what this note adds.

**Caution recorded in the note:** prefix agreement is not tail-equivalence. At `β* = 7/8` the
parity word agrees with `σ³⁴c_{log₃2}` for 120 letters and diverges before 400. The criterion is
arithmetic: `v(β*)` is tail-equivalent to `c_{log₃2}` iff `β* ∈ {{mα} : m ∈ ℤ}`, which among
rational intercepts holds only for `β* = 0`.

### D. Transcendence at every accelerated intercept

```
Ξ_{log₂3, β*} is transcendental for every β* ∈ [0,1).
```

**Attribution.** The transcendence mechanism is **Allikvere's**: his Theorem 5.4 gives
transcendence of `Φ(w)` for every Sturmian word, of any slope and any intercept, through a
three-coordinate application of Schlickewei's p-adic Subspace Theorem at the places `{∞,2,3}`.
The contribution here is the transfer identity of §C, which makes that theorem a statement about
accelerated realizer-edge constants, together with the check that `v(β*)` is Sturmian in either
boundary convention. The author's own earlier argument — Ridout at the single place 2, through
`ice` and the threshold `γ* = 0.8259…` — reaches only the characteristic word and its shift
orbit, by a different and narrower route. **Allikvere's theorem is not presented as an
independent discovery here.**

Irrationality at every intercept is Corollary 10.5 of the irrationality manuscript, applied
through the same transfer; it settles Open Problem 1 of the June realizer note. The `β* = 0` case
is also Corollary 3 of Houze.

## External results used

Statements used as inputs; their proofs are not verified here, and the note flags this at every
use.

| source | result used |
|---|---|
| J. Allikvere, *Periodic shadows, drift pressure, and transcendence of the 3x+1 conjugacy map*, Zenodo, 2026, [10.5281/zenodo.21543841](https://doi.org/10.5281/zenodo.21543841) (25 July 2026) | periodic-shadow height bounds and the drift pressure `m(δ) = max(1, δ log₂3)`, which is the `A(γ)` of this programme; `Dio(w) ≤ m(δ*)` for rational image (Thm 4.2(i)); the three-place Subspace criterion (Thm 5.3); all-Sturmian transcendence (Thm 5.4) |
| J. Bondurant-David, *Irrationality of the 3x+1 conjugacy map on codings of irrational rotations*, Zenodo, 2026, [10.5281/zenodo.23604489](https://doi.org/10.5281/zenodo.23604489) (23 October 2026) | irrationality for every coding of an irrational rotation by a nontrivial single arc (Thm 1.1), via the five-shadow two-scale construction giving `Dio(v) ≥ φ` (Thm 1.2) |
| W. C. Houze, *Sharp exit bounds for the critical Sturmian parity word of the 3x+1 map, with an effective 2-adic approximation bound*, SSRN, 2026, [10.2139/ssrn.7671945](https://doi.org/10.2139/ssrn.7671945) | effective positive-integer bound at intercept 0, `\|n − ξ\|₂ ≥ n^{−2}` for `n ≥ 2`, with sharp constants and a Lean development; the exit-time identity `M(k) = k + 1 + z_k`; Remark 24's continued-fraction inequality |
| L. Weaver, *Finite approximation bounds for mechanical Collatz itineraries*, RStation, 2026, [paper 84](https://rstation.ai/problems/collatz/papers/84) | the reported exponent-2 integer bound at **every** intercept, `\|Φ(s) − y\|₂ ≥ 2^{−14}y^{−2}` (Thm 1), and the reported **ineffective** improvement to `11/6 + η` at the characteristic intercept (Thm 9) |

**The effective positive-integer bound at the critical slope is not the author's**, and the
exponent classification of §A neither proves nor improves it: the family realising a large
rational exponent consists of periodic shadows whose denominators grow like `2^{q_k}` and which
are never integers, so a Liouville blow-up along rationals says nothing about `ℤ`. Fed to
Theorem 5.2 of the June note, Houze's and Weaver's bounds give the exponential least-realizer
floor `r(D_N) ≥ 2^{S_N/2 − 6.5}` at every intercept, improving to `2^{(S_N+1)/2}` at `β* = 0`.

## Relation to the earlier deposited papers

| paper | DOI | what this note uses or adds |
|---|---|---|
| *The Sturmian–Mahler Edge of the Accelerated Collatz Realizer Problem* | [10.5281/zenodo.22917246](https://doi.org/10.5281/zenodo.22917246) | Theorem 4.1 (the object), Theorem 5.2 (measure ⟹ realizer floor), Propositions 7.1–7.2 (truncations; the measure/zero-run equivalence, audited here). Its Open Problem 1 is settled; the stated target of its Open Problem 2 is settled by external work; Open Problem 3 stays open |
| *The 3x+1 conjugacy map sends every Sturmian word to an irrational 2-adic integer* | [10.5281/zenodo.23108370](https://doi.org/10.5281/zenodo.23108370) | Corollary 10.5 (all-Sturmian irrationality) and §12 problems (1) and (2) |
| *Transcendence of the 3x+1 conjugacy map on Sturmian words* | [10.5281/zenodo.23210794](https://doi.org/10.5281/zenodo.23210794) · [`papers/sturmian-transcendence`](../sturmian-transcendence) | Theorems 1.2, 6.1, 7.3 are the inputs to §A; its Question 9.1 is settled by Allikvere |
| *An exact 2-adic depth invariant for finite Christoffel products in the 3x+1 carry equation* | [10.5281/zenodo.24057811](https://doi.org/10.5281/zenodo.24057811) | its Theorem 4.7 re-verified here at `n = 2..6`; it supplies depths exactly, but the exponent problem needs heights, so no improvement is claimed from it |
| *Least realizers and occupation in an aligned two-block Collatz family* | [10.5281/zenodo.24384828](https://doi.org/10.5281/zenodo.24384828) | summarised; three reasons the exponent classification does **not** transfer to that family |

## Formal verification

**Lean.** The module [`Sturmian/Exponent.lean`](../sturmian-transcendence/lean/Sturmian/Exponent.lean)
(597 lines) was added to the existing development, which builds with
`lake build Sturmian` (3226 jobs) under Lean `v4.34.0` / Mathlib `v4.34.0`. The repository holds
**one** axiom, the pre-existing `ridout_single_prime`, and **no `sorry`**. All fifteen new
declarations depend only on `propext`, `Classical.choice`, `Quot.sound` — the Ridout axiom is
*not* in their dependency cone. Evidence:
[`AXIOM_AUDIT.txt`](../sturmian-transcendence/lean/AXIOM_AUDIT.txt) (139 results, 0 `sorryAx`).
What is proved outright and what is proved *from explicit hypotheses* is tabulated in
[`STATEMENTS.md` §8](../sturmian-transcendence/lean/STATEMENTS.md).

> **A successful build is not a claim of first-principles formalisation.** The
> continued-fraction, periodic-depth and rational-height inputs — the depth law
> `L_k = q_{k+1} + q_k − 2`, the `ice` formula and floor, the height bounds, and `λ > 1` from
> `a_k ≤ M` — are **hypotheses** of the Lean statements, exactly as they are cited results in the
> paper.

**Exact computation.** `bash verification/run_all.sh` — standard library only, exact integer and
rational arithmetic, no floating-point comparison decides anything.

| script | checks | what it establishes |
|---|---|---|
| `audit.py` | 344/344 | the inputs to §A: `A(γ) = 1` on `(0, log₃2]`; the depth law at 7 slopes, combinatorially and arithmetically; odd shadow denominators; the two-sided height bounds; `λ > 1`; the collapse; constant-CF values |
| `spectrum_gap.py` | 708,593/708,593 | the three-term identity and the finite form of the gap on all `3¹⁰` digit words over `{1,2,3}` — a consistency check, **not** the proof, which is analytic |
| `transfer.py` | 24/24 | §C: `Ξ_{α,β*} = Φ(v(β*))` mod `2^253` at 7 intercepts; `v(0) = 1·c_{log₃2}` on 400 letters; the three periodic points `Φ(1^∞) = −1`, `Φ((10)^∞) = 1`, `Φ((110)^∞) = −5` |
| `residual.py` | 612/612 | least realizers three ways (Hensel truncation, the Terras–Everett congruence, raw iteration); the residual table; the zero-run law against Weaver's constant; the floor |
| `conventions.py` | 20/20 | the three sign conventions across the manuscripts; the Christoffel depth law at `n = 2..6`; the indexing erratum below |
| `shadows.py` | 57/57 | the audit of Allikvere: the shadow value `P/Q` with odd `Q`; his Lemmas 2.1 and 4.1; the exact `{2,3}`-unit cancellation in the three-place product and the determinant `−1` at `v = 2`; `2^φ > 3` |
| `gcd_scan.py`, `above_beta.py`, `enriched.py` | tables | the evidence for hypothesis (H) and its obstruction; the region where two named inputs settle the exponent above `log₃2`; the failed denser-family repair |

## Open problems

None of these is solved; none is presented as solved.

1. **Exact exponents above the critical slope.** Conjecture: `μ₂(Φ(c_γ)) = ice(c_γ)/A(γ)` for all
   bounded-type `γ`. The missing lemma is the shadow-height law
   `h_k = A(γ)q_k + O(log q_k)`, equivalently `log₂ gcd(c_{W_k}, 2^{q_k} − 3^{κ_k}) = O(log q_k)`.
   **Open, with the obstruction exhibited:** a prime `gcd = 10177` at `q_k = 74` for
   `γ = [0;\overline{1,4,2}]`, already past the allowance. Even granting it, the published
   joint-limsup lemma settles only an explicit region, failing on golden-tail slopes, and a
   denser periodic family does not repair that (computation in §7.4 of the note).
2. **Arbitrary-intercept rational exponents.** `μ₂(Φ(s)) = Dio(s)` is **not established** for all
   Sturmian intercepts — no counterexample either. Missing input: problem (1) of §12 of the
   irrationality manuscript, a uniform depth law at general intercept.
3. **Strong Hensel zero-run law.** `z_k = o(k)`, and then `z_k = O(log k)`. By the exactness of
   the measure/zero-run equivalence, **no fixed finite exponent can give a sublinear bound**, so
   this is a different problem from improving `11/6`, not a sharpening of it.
4. **Optimal positive-integer exponent.** `ν₂ ≤ 2` effectively; `11/6 + η` ineffectively at the
   characteristic intercept if Weaver's Theorem 9 holds; no lower bound above 1 is known and the
   data suggests 1. Approximation by all rationals, approximation by positive integers, and
   least-realizer floors stay distinct throughout: `ν₂ ≤ μ₂`, `μ₂` is an affine invariant and
   `ν₂` is not, and the floor needs `ν₂`.
5. **Beyond mechanical critical-density words.** Qualitative irrationality is **already settled**
   for arbitrary single-arc irrational rotation codings (Bondurant-David). What remains is
   quantitative: an effective integer measure, the exact rational exponent (only
   `μ₂ ≥ φ/m(λ)` is available), rational-height *lower* control, and bounded-corridor families
   of width `w > 1` — a proper subclass, since critical density alone does not bound the drift.
6. **Aligned two-block occupation.** The fixed-origin estimate `D_m(0)` needed for fixed-seed
   exit remains open; only `D_m(0) ≤ (π²/4)V_m` and `D_4(0) = 0` are known.

## Errata

See [`ERRATA.md`](ERRATA.md). One correction to the deposited note is recorded there, concerning
the attribution sentence about Allikvere; the deposited record is not altered.

## Credit

Results marked above as this note's own are corollaries made explicit from the author's deposited
manuscripts, together with four new items: the sharp spectral gap, the transfer identity at
general intercept, the identity `Dio = ice` below the critical slope, and the negative
denser-family computation. The transcendence mechanism of §D is Allikvere's; the effective
positive-integer bounds and realizer floors are Houze's and Weaver's; the rotation-coding
irrationality theorem is Bondurant-David's; the combinatorial inputs are Berthé–Holton–Zamboni,
Allouche–Davison–Queffélec–Zamboni and Bugeaud–Kim; the measure lemma is Bugeaud–Pejković; the
conjugacy is Bernstein–Lagarias. Adversarial auditing, literature search and computational
verification were assisted by Claude (Anthropic); all mathematical claims and any errors are the
author's.
