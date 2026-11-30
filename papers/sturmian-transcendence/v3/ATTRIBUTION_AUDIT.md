# ATTRIBUTION_AUDIT — Hexagon Version 3

Elias De Jesús · 2026-11-30

Provenance of every main statement, with a primary-source locator. Categories, as the brief
specifies: **(1)** inherited theorem; **(2)** direct consequence of an earlier theorem;
**(3)** result from one of my previously deposited papers; **(4)** new combination or
refinement; **(5)** genuinely new theorem; **(6)** open problem or conjecture.

Every locator below was read in the primary source, not taken from a secondary citation.

## Primary sources, by locator

| source | what is taken from it | locator |
|---|---|---|
| **Bernstein–Lagarias**, *The 3x+1 conjugacy map*, Canad. J. Math. **48** (1996) 1154–1169 | the conjugacy map Φ, the isometry, Φ∘S∘Φ⁻¹ = T | the paper |
| **Halbeisen–Hungerbühler**, *Optimal bounds for the length of rational Collatz cycles*, Acta Arith. **78** (1997) 227–239 | the function `φ`, which **is** our `c_W`; and the concatenation identity | quoted as López–Stoll Def. 13 and eq. (8) |
| **López–Stoll**, *The 3x+1 conjugacy map over a Sturmian word*, INTEGERS **9** (2009) 141–162, #A13 | conventions `c_α / 0c_α / 1c_α`; the affine relations; `m_{p/q} = 1z0`; the periodic-shadow formula; `g`; the approximants; the determinant; the series | §1 p. 143; p. 144; Def. 10; Lemma 14; Def. 16; (9)–(10) p. 152; **Lemma 19**; Thm 1, Cor. 2, Lemmas 20–21 |
| **Berthé–Holton–Zamboni**, *Initial powers of Sturmian sequences*, Acta Arith. **122** (2006) 315–347 | `ice`; `ice(c_α) = 1 + limsup q_{k+1}/q_k`; the floor `1+φ`; the `ice = 2` slopes | §2; §4.2; Thm 1.1; Prop. 3.2 |
| **Ridout** (1958), in **Bugeaud–Kekeç**, Bull. Aust. Math. Soc. **98** (2018) 203–211 | Theorem R in single-prime form; the 2-adic Dirichlet floor `μ₂ ≥ 2` | Thm 1.3; Lem. 3 |
| **Bugeaud–Pejković**, *Explicit examples of p-adic numbers with prescribed irrationality exponent*, Integers **18A** (2018) #A5 | the joint-limsup measure lemma | **Lemma 2** |
| **Reutenauer**, *From Christoffel Words to Markoff Numbers*, OUP 2019 | standard factorisation, central words, Farey parents | the book |
| **Evertse**, Invent. Math. **75** (1984) 561–584; **Evertse–Győry**, CUP 2015 | finiteness for two-term `S`-unit equations | the S-unit theorem |
| **Lothaire**, *Algebraic Combinatorics on Words*, CUP 2002 | balanced ⟺ conjugate of a standard word; Exercise 2.2.10 | Ch. 2 |
| **Allikvere** (July 2026), doi:10.5281/zenodo.21543841 | transcendence for **every** Sturmian word of **every** slope and **every** intercept, by a Subspace-shadow criterion | Thms 5.3, 5.4; Cor. 3.4 |
| **Houze** (2026), doi:10.2139/ssrn.7671945 | effective integer-target 2-adic bound at the critical slope | source-reported |
| **Weaver** (2026), RStation Papers 84, 85, 140 | finite approximation bounds for mechanical itineraries; all-intercept extension | source-reported; proofs not inspected |

## Statement-by-statement

| statement in V3 | category | provenance |
|---|---|---|
| Prop. (isometry, periodic shadows, affine transfer) | **1** | Bernstein–Lagarias; López–Stoll Lemma 14 (= our shadow formula); the 2-adic affine form is **3** (`DJirr`, Cors 7.1, 8.8) |
| `ice` formula and floor `1+φ` | **1** | Berthé–Holton–Zamboni §4.2 and Thm 1.1. The elementary re-derivation of the floor (Lemma 2.9) is **2** and is stated as such |
| Height of a shadow, `log₂H < A(γ)ℓ + log₂(3ℓ) + log₂3` | **3** | `DJirr` Lemma 10.4, resting on López–Stoll's term-size bound |
| Theorem R, single-prime form | **1** | Bugeaud–Kekeç Thm 1.3, after Ridout |
| **Theorem 1.2** (quantitative, `ω₁ ≥ ice/A − 1`) | **5** | mine; V3 repairs its proof (threshold `e > 2`, not `e > max(2A,2)`) |
| **Theorem 1.3 / Cor. 1.4** (transcendence, `γ < γ*`) | **5** | mine, independent of Allikvere, who has the stronger all-intercept result and **priority**; this route is single-place Ridout |
| Theorem 6.1 (Liouville alternative) | **2** | from Theorem 1.2 and the `ice` formula |
| Theorem 7.3 (bounded-type measure, `γ ≤ β`) | **5** | mine. Its threshold `max(1+Λ, 1+Λ/λ)` equals `1+Λ`; combined with Theorem 1.2 it already gives the exact exponent at `A = 1`, which `DJexp` Thm 2.4 states and correctly cites back to it |
| **Prop. (López–Stoll determinant)** | **1** for the determinant, **2** for the coprimality | Lemma 19 is theirs verbatim; its omitted induction is supplied here; `gcd(P_k,Q_k)=1` is an immediate corollary **not recorded in the 2009 paper** |
| **Prop. (corrected approximants `S_k = (3R_k+1)/2`; `W_k` a Christoffel rotation)** | **4** | combines López–Stoll p. 144 with the three-distance identification of the prefix; the `M10 / M01` dichotomy is **3** (`DJexp` Cor. 7.7) |
| Concatenation identity `c_uv = 3^{κ(v)}c_u + 2^{|u|}c_v` | **1** | **Halbeisen–Hungerbühler 1997**, via López–Stoll eq. (8). *Not* first in Fernández–Ibáñez (July 2026), whose Prop. 5.1 restates it — see the correction below |
| Lemma (adjacent swap) | **1** | classical floor calculus on Christoffel words and Farey parents (Reutenauer) |
| **Lemma (rotation invariance, eq. (21))** | **5** | mine (`DJexp` Lemma 7.4) |
| **Lemma (carry commutator)** | **5** | mine (`DJexp` Lemma 7.5) |
| **Theorem (Christoffel coprimality)** | **5** | mine (`DJexp` Thm 7.6). Uses no determinant, no resultant, and nothing from Reutenauer–Shallit Cor. 4.2 |
| **Cor. (shadow-height law)** | **2** | from the coprimality theorem (`DJexp` Cor. 7.7) |
| **Prop. (depth law; corrected determinant `2^{q_k+q_{k+1}−2}`)** | **4** | new combination: López–Stoll Lemma 19 + the affine passage. The depth value `q_k+q_{k+1}−2` is Berthé–Holton–Zamboni's; what is new is deriving it as a 2-adic valuation with the determinant **exactly** `2^{q_k+q_{k+1}−2}` |
| **Theorem (bounded-type dichotomy at every slope)** | **4** | new combination of Theorem 1.2, the height law, the depth law, and Bugeaud–Pejković Lemma 2. Not a new theorem in its own right |
| **Cor. (exact exponents, incl. four above `β`)** | **2** | from the dichotomy (`DJexp` Cor. 7.8) |
| `μ₂ ≥ 2` and the failure of the universal formula above `β` | **1** + **2** | Dirichlet/Bugeaud–Kekeç Lem. 3; the consequence is `DJexp` Props 7.1–7.2 |
| A formula of shape `max(2, ice/A)` | **6** | conjecture; **no evidence offered, not asserted** |
| Exact exponent in the golden-tail region | **6** | open |
| Arbitrary intercepts; the integer target | **6** | open; Allikvere settles transcendence at all intercepts by a different route |

## Corrections to earlier attribution

1. **The concatenation identity is older than `DJexp` records.** `DJexp` §7.3 writes that the
   identity is "inherited — from [19] and, in the valuation picture, from [13]", [19] being
   Fernández–Ibáñez, arXiv:2607.24844v1 (24 July 2026), Proposition 5.1. The identity is
   **López–Stoll (2009), equation (8), p. 151**, and López–Stoll attribute it there explicitly
   to **Halbeisen–Hungerbühler, Acta Arith. 78 (1997), 227–239** (their reference [5]), whose
   function `φ` — defined by `φ(ε)=0`, `φ(w0)=φ(w)`, `φ(w1)=3φ(w)+2^{ℓ(w)}` — satisfies
   `φ(w) = Σ_i 3^{h−1−i}2^{d_i}` and is therefore **identically our `c_w`**. V3 cites HH97 via
   LS09 (8), and lists Fernández–Ibáñez as nearest related work only. This strengthens rather
   than weakens the novelty of Theorem 7.6: the *identity* is 1997, and what is new is the
   commutator pairing.

2. **López–Stoll contain no indexing error.** The `j = 0` defect found in `gcd_scan.py` and
   `above_beta.py` is **not** inherited. López–Stoll §1 p. 143 states `c_α` for `j ≥ 1` with
   the printed warning "*Note that here j ≠ 0*", and distinguishes `0c_α` (floors from `j=0`)
   from `1c_α` (**ceilings** from `j=0`). Anyone re-reading the PDF mechanically should note
   that `pdftotext` renders `⌊ ⌋` as `+ ,` and `⌈ ⌉` as `- .`, which makes Theorem 1 appear to
   use floors; it does not.

3. **The 2009 and 2021 López–Stoll papers are kept apart.** V3 uses only §3 of the 2009 paper,
   which is purely 2-adic. §4 of the same paper leaves ℤ₂ for `Φ_ℝ` and opens by noting that
   "using the absolute value as the norm, the proof of Lemma 12 fails"; §5 records that below
   `log2/log3` even their Lemmas 12, 14, 24, 25 fail in ℝ. **No real-to-2-adic transfer is used
   anywhere, and the disputed 2021 theorem is not used** (see `lopez-stoll-2021-transfer-refuted`:
   the real→2-adic step is invalid). V2's "We do not rely on [LS21, Theorem 1]" is retained.

4. **Lemma 14 of López–Stoll has no factor 3.** The printed `φ(m_{p/q})` carries a superscript
   `3` which is a **footnote marker**, not a multiplier. I re-derived the lemma from their
   Lemma 12 and (7): the sum there equals `3^{−p}φ`, which cancels the leading `3^p`, giving
   `Φ(m_{p/q}) = φ(m_{p/q})/(2^q − 3^p)`.

5. **Priority over Allikvere is not claimed, and is explicitly disclaimed.** Allikvere (25 July
   2026) proved transcendence for every Sturmian word of every slope and every intercept, and
   obtained irrationality earlier than the other three independent 2026 routes. V3 retains V2's
   acknowledgment in §1.2, §1.9 and §9 unchanged.

6. **Houze and Weaver concern the integer target, which V3 does not touch.** Their reported
   results are effective bounds against **positive integers** `y`. V3's results are about
   approximation by **rationals**. The brief's constraint is respected literally: nothing here
   improves their integer-target estimates, and nothing here bears on general `3x+1`
   divergence. I was not able to inspect their proofs, and they are cited as source-reported.

7. **Houze is credited for the continued-fraction inequality behind the gap.** `Λ ≥ 2 + 1/Λ`,
   which with `Λ ≥ φ` produces the spectral gap `μ₂ ∈ {φ²} ∪ [2+√2, ∞]`, is credited in `DJexp`
   Remark 2.8 to Houze's Remark 24. The classification statement assembled from it is mine.

## Literature checks made before any priority claim

- **Reutenauer–Shallit**, *Christoffel matrices and Sturmian determinants*, RAIRO ITA **60**
  (2026) 6 (arXiv:2409.09824). Their Cor. 4.2 gives `det M_n(a,b,r) = ((n−r)a+rb)(b−a)^{n−1}
  sgn(ω_r)`, which over `{0,1}` is `±p` and not a unit. They state no resultant and no gcd, and
  Theorem 7.6 uses no determinant or eigenvalue input. Closely related, not superseding.
- **Fernández–Ibáñez** (arXiv:2607.24844v1). Prop. 5.1 is the concatenation identity (older, see
  above); Thm 7.3 is an extremality statement about Christoffel words. **No coprimality
  statement**, and I see no implication from their extremal bounds to Theorem 7.6: a bound on
  the *size* of a carry places no constraint on its common factors with the wall.
- **Bugeaud–Kim**, Trans. AMS **371** (2019) 3281–3308, on irrationality exponents of Sturmian
  numbers: the archimedean analogue, different objects.
- **Ooto** (2016), **Adamczewski–Bugeaud** (2007), **Ferenczi–Mauduit** (1997): digit-based
  criteria; V2 §1.6 already records why none applies, and the extended Hensel census of V3
  strengthens that.
- **Monks–Yazinski**, Discrete Math. **275** (2004) 219–236: Thm 2.7(b) gives irrationality
  whenever the lower ones-density is `< β`; prior partial coverage, already cited in V2.

---

## Addendum (post-review, 2026-11-30)

**9. The canonical coprimality was accessible from the 2009 identities, and the manuscript no
longer implies otherwise.** The signed adjacent determinant

    c_{W_{k+1}}Δ_k − c_{W_k}Δ_{k+1} = (−1)^k 2^{q_k+q_{k+1}−2},     Δ_k = 2^{q_k} − 3^{p_k},

follows from **López–Stoll Lemma 19** together with the two-case affine identification, with no
coprimality input; and `gcd(c_{W_k}, Δ_k) = 1` then follows because a common divisor divides a
power of 2 and divides the odd number `Δ_k`. So the coprimality the exponent argument needs is a
**direct consequence of the inherited determinant** (category **2**), not a new theorem.

Theorem 7.6 remains category **5**, but for a precisely stated reason: it covers **every** cyclic
rotation of **every** Christoffel word `X(q,p)`, for every coprime `0 < p < q`, whereas the
determinant route reaches only the two rotations `M10` and `M01` that arise as convergent prefixes
of a characteristic word — two of `q`. The revised manuscript uses the determinant route for the
exponent results and records Theorem 7.6 for its own sake, with the generality stated.

**10. The DOI of Bugeaud–Kekeç is 10.1017/S0004972718000515.** Verified against the publisher's
record (Bull. Aust. Math. Soc. **98** (2018), no. 2, 203–211). The Hexagon `refs.bib` carried
`10.1017/S0004972718000345`; corrected.

**11. `μ₂(ξ) ≥ 2` is not Bugeaud–Kekeç Lemma 3.** That paper has no such lemma. The statement is
proved in full in `DJexp` Proposition 7.1, by a 2-adic pigeonhole, and is now cited there.

**12. Priority on irrationality versus transcendence, separated.** Of the four independent 2026
irrationality routes, **Pham's (22 July)** is the earliest; **Allikvere's (25 July)** is the
earliest on **transcendence**, and the first anywhere. The manuscript previously said
"Allikvere's is the earliest" without that distinction, which conflicted with its own dates.
