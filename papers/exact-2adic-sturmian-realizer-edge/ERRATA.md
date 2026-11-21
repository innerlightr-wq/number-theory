# Errata — *Exact 2-Adic Irrationality Exponents and the Critical Sturmian Realizer Edge*

Zenodo [10.5281/zenodo.24426774](https://doi.org/10.5281/zenodo.24426774), 21 November 2026.
The deposited record is **not** altered. Corrections are recorded here with their provenance, and
[`paper/main.tex`](paper/main.tex) is the source exactly as deposited.

## 1. The attribution sentence about Allikvere (§3.4) is wrong

**What the note says.** In §3.4, discussing dates: *"[All26] is of 25 July 2026 and
[DJtr, Thm. 1.3] of the revision of 6 November 2026, which does not cite it."*

**What is correct.** The 6 November 2026 revision of *Transcendence of the 3x+1 conjugacy map on
Sturmian words* **does cite Allikvere**, and does so prominently. Its abstract states that
"Transcendence of Φ on Sturmian words was first proved by Allikvere in July 2026, for every
Sturmian word of every slope; the proof here is independent and takes a different route";
its introduction lists the four independent 2026 irrationality routes with dates, Allikvere's
among them; §9.1 marks the general-intercept question **"[settled]"**, crediting
[Allikvere, Theorem 5.4]; and it states that no claim of priority is made over that work. The
incomparability of the two slope ranges — `γ* = 0.8259…` at intercept 0 against `0.791798…` at
every intercept — which the consolidated note presents as an observation, is already in that
abstract.

**How the error arose.** The audit behind the consolidated note read a local pre-revision copy of
the manuscript source (`~/transcendence-paper-v2/main.tex`,
sha256 `9b58d07d8b9826b2a8aca51a779d25a659cdcdc0225c267f1596a2a52e5e051b`) instead of the
repository copy
([`papers/sturmian-transcendence/paper/main.tex`](../sturmian-transcendence/paper/main.tex),
sha256 `8058dbeb6f48a5d9b3ecb64ad32a87a80b719b9e606120df9d133a9713640c64`), which carries the
attribution. The attribution was added in commits `27ea591` and `ced1025`, both dated
6 November 2026 — that is, the revision the sentence names is precisely the one that introduced
the citation.

**What is unaffected.** The mathematics. Allikvere's Theorem 5.4 is in every case credited to him
in the note, Corollary 3.8 is attributed to his mechanism, and no result changes. What is wrong is
one clause about the citation history of the author's own earlier manuscript, and, with it, the
implication that the incomparability observation was first made in the consolidated note.

## 2. Indexing erratum carried forward from the transcendence manuscript

Remark 1.1 of the consolidated note records an erratum in §2 of the transcendence manuscript: the
characteristic word is defined there as `c_γ(j) = ⌊(j+1)γ⌋ − ⌊jγ⌋` **for `j ≥ 0`**, which prepends
a spurious letter `⌊γ⌋ = 0`. The depth law `L_k = q_{k+1} + q_k − 2` is **false** for that word at
alternate `k` — measured, at `γ = log₃2`: agreement depths `4, 3, 26, 19, 148, 84` at
`q_k = 2, 3, 8, 19, 65, 84`, against the predicted `3, 9, 25, 82, 147, 567`. With the standard
indexing `j ≥ 1` the law holds at every `k`, verified at seven slopes
(`verification/conventions.py`).

**No downstream consequence:** every use of the law, in the transcendence manuscript and in the
consolidated note, is to the standard word. What needs correcting is the index range on the
definition line. This erratum is recorded, not silently applied to the deposited manuscripts.

## 3. Sign conventions across the three manuscripts

Not an error, but a trap worth stating once, verified numerically in
`verification/conventions.py`: the June realizer note and Houze both use `+ξ`, while the
Christoffel depth-invariant note uses `Ξ_α = −Φ(1c_{log₃2})`, as that note states itself. With
that flip its depth `ℓ(D) = v₂(Q(D) + Ξ_α)` is the agreement depth with `ξ`. The two notes also
use different anchors — the upper word `1c_γ` versus `c_γ` — so their depth laws differ by a
bounded amount; `limsup L/h`, and hence the exponent, is unaffected.
