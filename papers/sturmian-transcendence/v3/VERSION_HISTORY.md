# Version-history statement for Hexagon Mathematics

**Irrationality Exponents and Transcendence of the 3x+1 Conjugacy Map on Sturmian Words**
Elias De Jesús · Version 3, November 2026

**Version 1** (October 2026) established transcendence of `Φ(c_γ)`, `Φ(1c_γ)`, `Φ(0c_γ)` and
every shift, for all irrational `γ < γ* = (3+√5)/(4 log₂3) = 0.8258977…`, by Ridout's theorem at
the single place 2 together with the Berthé–Holton–Zamboni floor on initial powers, with an
accompanying Lean 4 formalization in which Ridout's theorem is the sole axiom.

**Version 2** (arXiv:2611.00108v2) added the parity obstruction separating `c_γ` from `1c_γ`, the
comparison with Hensel truncations and its product-formula accounting, the Liouville alternative
for unbounded partial quotients, a finite irrationality measure for bounded partial quotients at
slopes `γ ≤ log₃2`, and the related-work record.

**Version 3** is a revision and a substantive extension. Every **principal theorem** of
Versions 1–2 is retained with its statement unchanged. One subsidiary conclusion **is** withdrawn:
the claim that no linear combination of two consecutive Hensel truncations can cross the Ridout
threshold. That claim is false — an explicit crossing is exhibited, and such combinations in fact
represent every sufficiently close odd-denominator rational — and the determinant identity and the
subcriticality of the truncations themselves are unaffected.

*New.* A section on the exponent, built on López–Stoll's 2-adic determinant identity
(INTEGERS 9 (2009) #A13, Lemma 19), whose omitted induction is supplied and from which the
coprimality `gcd(P_k,Q_k) = 1` of their approximants — not recorded in 2009 — follows at once.
Transporting that identity across the affine passage from the mechanical word `1c_γ` to the
characteristic word `c_γ` shows that the corrected approximants `S_k = Φ(W_k^∞)` satisfy
`S_k = (3R_k+1)/2`, are already in lowest terms with reduced denominator exactly
`|2^{q_k} − 3^{p_k}|`, have approximation depth exactly `q_k + q_{k+1} − 2`, and have adjacent
determinant exactly `2^{q_k+q_{k+1}−2}` — one power of two smaller than López–Stoll's, the lost
power being the map `x ↦ (3x+1)/2`. The reduced-denominator statement rests on a coprimality
theorem for Christoffel words, proved here in full by a carry commutator: the two orderings of the
Farey factorisation differ by a `{2,3}`-smooth amount, while the wall `2^q − 3^p` is a unit at 2
and at 3. That theorem supplies the height **lower** bound which Version 2 left explicitly open,
and with it `log₂H(S_k) = A(γ)q_k + O(log q_k)` at every slope. Consequently `μ₂(Φ(c_γ))` is
finite if and only if the partial quotients of `γ` are bounded — at every slope, not only below
the resonance — with two-sided bounds that coincide on an explicit region, where the exponent is
exact; four exact exponents above the resonance are recorded.

*Corrected.* The sign of the reduced numerator in the adjacent-determinant proposition: with
`Δ_k = 2^{q_k} − 3^{p_k}` the reduced numerator is `sgn(Δ_k)·c_{W_k}`, and the unsigned form is
wrong whenever `2^{q_k} < 3^{p_k}`, which at the resonance slope happens at every other level. The
proof of the identification `S_k = (3R_k+1)/2`, which requires a two-case calculation because the
upper mechanical approximant is the prefix of `1c_γ` only at upper convergents. The description of
the exact-exponent region, which is **not** a condition on the tail of the continued fraction: a
non-noble slope is exhibited at which it fails, and a noble one at which it holds. The distinctness
argument in the dichotomy, which now runs through the strictly increasing approximation depths
rather than the reduced denominators, those not being monotone at the resonance slope. The margin
lemma, which now bounds a certified exponent from below rather than asserting a limit. The
systematic separation of the single-level shadow exponent from the asymptotic Koksma exponent in
every numerical table. The value of the Koksma exponent at a rational target (it is 0 under the
reduced-rational convention used here, not ∞; the approximant family therefore excludes
rationality by itself). The threshold on the prefix power in Step 1 of the main proof, which is
`e > 2` for the quantitative theorem and `e > max(2A(γ),2)` only for the transcendence theorem, so
that the quantitative theorem is unconditional as stated. The description of the Sturmian family,
whose slopes are uncountable. The epistemic status of the conservation-law reading of the
determinant, now marked as interpretation and accompanied by a measured ceiling. The word
"effective" in the bounded-type measure. A claim of a limit where only a bound was available.

*Supplied.* A citation for the claim that the shadow denominators are not `S`-units for any fixed
finite `S` (the finiteness theorem for two-term `S`-unit equations). The correct attribution of
the concatenation identity, which is Halbeisen–Hungerbühler (Acta Arith. 78 (1997) 227–239) via
López–Stoll's equation (8), and not a 2026 source.

*Added.* Two corollaries. If the partial quotients are not eventually all 1 then the transcendence
hypothesis holds at **every** slope, so the only slopes outside the reach of the single-place
argument are the countably many noble ones at or above the critical slope, and there
`μ₂ ≥ (2+√2)/log₂3 = 2.1541289…`. And if the slope is of bounded type with `Λ ≥ 7` then the
exponent is exact.

*Extended.* The Hensel-digit complexity census, from lengths `n ≤ 6` to `n ≤ 11`, from 25 779
certified digits. Its conclusion is confined to what a finite census establishes: the digit word is
not Sturmian and admits no linear complexity bound with a modest constant. Full complexity at every
length is **not** claimed.

*Structure.* The restricted bounded-type development is folded into the exponent section, its
theorem becoming the case `A(γ) = 1` of the general dichotomy, retained because it needs only an
elementary measure lemma. The truncation comparison and the Hensel-digit census move to a
computational appendix, and the formal-verification inventory to an appendix of its own, each with a
pointer from the main text. The abstract is rewritten around the exponent classification.

*Verification.* A reproducible exact-arithmetic suite of eleven scripts accompanies the paper;
floors are certified by exact quadratic-integer arithmetic, by convergent brackets, or by exact
power comparisons, and no floating-point number decides any inequality. The Lean 4 development
gains a module containing the arithmetic core of the coprimality theorem, with no new axiom and no
`sorry`; the development still has exactly one axiom, Ridout's theorem, and the appendix states its
coverage result by result. The manuscript as a whole
is **not** formally verified, and is not described as such.

*Priority.* No claim of priority is made over Allikvere, who proved transcendence for every
Sturmian word of every slope and every intercept in July 2026 by a different route; that
acknowledgment is retained unchanged. Nothing in this paper bears on the convergence of the 3x+1
map on the positive integers, on divergent or cyclic orbits, on approximation by integers, or on
the effective integer-target bounds of Houze and Weaver.
