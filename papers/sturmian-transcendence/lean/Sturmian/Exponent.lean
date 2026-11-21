/-
# The 2-adic irrationality exponent, and the exact classification

STAGE 6.  Added for the research note *Exact 2-Adic Irrationality Exponents for the
Collatz Conjugacy Map on Critical and Subcritical Sturmian Words*.

Everything here is PROVED (no new axiom, no `sorry`).  The pieces that depend on the
Berthé–Holton–Zamboni / López–Stoll combinatorics are stated with that combinatorics as an
explicit **hypothesis**, exactly as the paper's Propositions 2.6 and 2.8 are T1 there; see
the note's §5 for the list.

Normalisation.  `mu2 ξ` is the supremum of the `μ` for which `|ξ − r|₂ ≤ H(r)^(-μ)` has
infinitely many solutions `r ∈ ℚ ∩ ℤ₂`; this is `1 + ω(ξ)` for the paper's Koksma
exponent `ω` (paper §2.4, `\eqref{eq:omdef}`), and it is the exponent in which the
measure of the paper's Theorem 7.3 is stated.
-/
import Sturmian.Basic
import Sturmian.Liouville
import Mathlib.Analysis.SpecialFunctions.Pow.Asymptotics
import Mathlib.Analysis.Normed.Group.Ultra
import Mathlib.Analysis.SpecialFunctions.Log.Base

namespace Sturmian

open Filter

/-! ## 1. The exponent -/

/-- The set of admissible exponents: those `μ` for which `|ξ − r|₂ ≤ H(r)^(-μ)` holds for
infinitely many rationals `r` with odd denominator. -/
def AdmExp (ξ : ℚ_[2]) : Set ℝ := {μ : ℝ | ApproxExp 2 ξ μ}

/-- **The 2-adic irrationality exponent** in the `H^(-μ)` normalisation. -/
noncomputable def mu2 (ξ : ℚ_[2]) : ENNReal :=
  sSup (ENNReal.ofReal '' AdmExp ξ)

lemma AdmExp_mono {ξ : ℚ_[2]} {μ ν : ℝ} (hμν : ν ≤ μ) (hμ : μ ∈ AdmExp ξ) :
    ν ∈ AdmExp ξ := by
  obtain ⟨S, hinf, hodd, hle⟩ := hμ
  refine ⟨S, hinf, hodd, fun r hr => ?_⟩
  have h1 : (1 : ℝ) ≤ (H r : ℝ) := by
    exact_mod_cast (H_pos r)
  calc ‖ξ - (r : ℚ_[2])‖ ≤ (H r : ℝ) ^ (-μ) := hle r hr
    _ ≤ (H r : ℝ) ^ (-ν) := by
        exact Real.rpow_le_rpow_of_exponent_le h1 (by linarith)

/-- Any admissible exponent is at most `mu2`. -/
lemma le_mu2 {ξ : ℚ_[2]} {μ : ℝ} (hμ : ApproxExp 2 ξ μ) :
    ENNReal.ofReal μ ≤ mu2 ξ :=
  le_sSup ⟨μ, hμ, rfl⟩

/-! ## 2. Finitely many rationals of bounded height -/

/-- There are only finitely many rationals of height at most `B`. -/
lemma finite_height_le (B : ℕ) : {r : ℚ | H r ≤ B}.Finite := by
  have hinj : Set.InjOn (fun r : ℚ => (r.num, r.den)) {r : ℚ | H r ≤ B} := by
    intro a _ b _ hab
    exact Rat.ext ((Prod.mk.injEq _ _ _ _).mp hab).1 ((Prod.mk.injEq _ _ _ _).mp hab).2
  refine Set.Finite.of_finite_image ?_ hinj
  refine Set.Finite.subset (Set.finite_Icc (-(B : ℤ), 0) ((B : ℤ), B)) ?_
  intro p hp
  obtain ⟨r, hr, hrp⟩ := hp
  simp only [Set.mem_setOf_eq] at hr
  have hnum : r.num.natAbs ≤ B := le_trans (H_num_le r) hr
  have hden : r.den ≤ B := le_trans (H_den_le r) hr
  have hnum' : |r.num| ≤ (B : ℤ) := by
    rw [Int.abs_eq_natAbs]; exact_mod_cast hnum
  subst hrp
  refine Set.mem_Icc.mpr ⟨⟨?_, ?_⟩, ⟨?_, ?_⟩⟩
  · exact neg_le_of_abs_le hnum'
  · exact Nat.zero_le _
  · exact le_of_abs_le hnum'
  · exact hden

/-- An infinite set of rationals contains elements of arbitrarily large height. -/
lemma exists_large_height {S : Set ℚ} (hS : S.Infinite) (B : ℝ) :
    ∃ r ∈ S, B < (H r : ℝ) := by
  by_contra hcon
  push_neg at hcon
  obtain ⟨N, hN⟩ := exists_nat_gt B
  refine hS (Set.Finite.subset (finite_height_le N) ?_)
  intro r hr
  have h1 : (H r : ℝ) ≤ B := hcon r hr
  have : (H r : ℝ) < (N : ℝ) := lt_of_le_of_lt h1 hN
  exact le_of_lt (by exact_mod_cast this)

/-! ## 3. From an effective measure to an upper bound on the exponent

The paper's passage from the measure of Theorem 7.3 to a bound on the exponent,
isolated. -/

/-- **A measure at exponent `μ` bounds the exponent by `μ`.**  If
`|ξ − r|₂ ≥ C·H(r)^(-μ)` for every rational `r` with odd denominator, then `mu2 ξ ≤ μ`. -/
theorem mu2_le_of_measure {ξ : ℚ_[2]} {μ C : ℝ} (hC : 0 < C) (hμ : 0 ≤ μ)
    (hmeas : ∀ r : ℚ, Odd r.den → C * (H r : ℝ) ^ (-μ) ≤ ‖ξ - (r : ℚ_[2])‖) :
    mu2 ξ ≤ ENNReal.ofReal μ := by
  refine sSup_le ?_
  rintro x ⟨ν, hν, rfl⟩
  by_cases h : ν ≤ μ
  · exact ENNReal.ofReal_le_ofReal h
  push_neg at h
  exfalso
  obtain ⟨S, hinf, hodd, hle⟩ := hν
  -- x ^ (μ - ν) → 0 at infinity, since μ - ν < 0
  have hneg : (0 : ℝ) < ν - μ := by linarith
  have htend : Filter.Tendsto (fun x : ℝ => x ^ (-(ν - μ))) Filter.atTop (nhds 0) :=
    tendsto_rpow_neg_atTop hneg
  have hev : ∀ᶠ x : ℝ in Filter.atTop, x ^ (-(ν - μ)) < C := by
    have := htend.eventually (gt_mem_nhds hC)
    simpa using this
  obtain ⟨B, hB⟩ := Filter.eventually_atTop.mp hev
  obtain ⟨r, hrS, hrB⟩ := exists_large_height hinf (max B 1)
  have hH1 : (1 : ℝ) < (H r : ℝ) := lt_of_le_of_lt (le_max_right B 1) hrB
  have hHB : B ≤ (H r : ℝ) := le_of_lt (lt_of_le_of_lt (le_max_left B 1) hrB)
  have hkey : C * (H r : ℝ) ^ (-μ) ≤ (H r : ℝ) ^ (-ν) :=
    le_trans (hmeas r (hodd r hrS)) (hle r hrS)
  have hpos : (0 : ℝ) < (H r : ℝ) ^ (-μ) := Real.rpow_pos_of_pos (by linarith) _
  have hC_le : C ≤ (H r : ℝ) ^ (-(ν - μ)) := by
    have : C ≤ (H r : ℝ) ^ (-ν) / (H r : ℝ) ^ (-μ) := by
      rw [le_div_iff₀ hpos]; linarith [hkey]
    calc C ≤ (H r : ℝ) ^ (-ν) / (H r : ℝ) ^ (-μ) := this
      _ = (H r : ℝ) ^ (-ν - (-μ)) := by
          rw [← Real.rpow_sub (by linarith : (0:ℝ) < (H r : ℝ))]
      _ = (H r : ℝ) ^ (-(ν - μ)) := by ring_nf
  exact absurd (hB _ hHB) (not_lt.mpr hC_le)

/-! ## 4. The separation inequality (paper, Lemma 7.1) -/

/-- **Lemma 7.1, multiplicative form.**  Distinct rationals with odd denominators are
`2`-adically separated: `|R − R'|₂ ≥ 1/(2 H(R) H(R'))`.  The paper states it as
`v₂(R − R') ≤ log₂ H(R) + log₂ H(R') + 1`, which is the same inequality.

Proved from the project's `liouville_two_adic_real` together with
`|num R| + den R ≤ 2 H(R)`. -/
theorem sep_height {R R' : ℚ} (hR : Odd R.den) (hR' : Odd R'.den) (hne : R ≠ R') :
    1 / (2 * (H R : ℝ) * (H R' : ℝ)) ≤ ‖((R : ℚ) : ℚ_[2]) - (R' : ℚ_[2])‖ := by
  have hbase := liouville_two_adic_real hR hR' hne
  have hnum : (|R.num| : ℝ) ≤ (H R : ℝ) := by
    have h1 : R.num.natAbs ≤ H R := H_num_le R
    have h2 : (|R.num| : ℤ) ≤ (H R : ℤ) := by
      rw [Int.abs_eq_natAbs]; exact_mod_cast h1
    exact_mod_cast h2
  have hden : (R.den : ℝ) ≤ (H R : ℝ) := by exact_mod_cast H_den_le R
  have hHR : (0 : ℝ) < (H R : ℝ) := by exact_mod_cast H_pos R
  have hHR' : (0 : ℝ) < (H R' : ℝ) := by exact_mod_cast H_pos R'
  have hsum : (|R.num| : ℝ) + (R.den : ℝ) ≤ 2 * (H R : ℝ) := by linarith
  refine le_trans ?_ hbase
  apply one_div_le_one_div_of_le
  · positivity
  · nlinarith [hHR', hsum]

/-! ## 5. The ultrametric basic step (paper, Lemma 7.2, "Basic step") -/

/-- **The basic step.**  If the approximant `R` is `2`-adically closer to `ξ` than the
separation of `R` from `r` allows, then `ξ` inherits `r`'s distance from `R`:
`|ξ − r|₂ ≥ 1/(2 H(R) H(r))`. -/
theorem basic_step {ξ : ℚ_[2]} {R r : ℚ} (hR : Odd R.den) (hr : Odd r.den)
    (hne : R ≠ r) (hclose : ‖ξ - (R : ℚ_[2])‖ < 1 / (2 * (H R : ℝ) * (H r : ℝ))) :
    1 / (2 * (H R : ℝ) * (H r : ℝ)) ≤ ‖ξ - (r : ℚ_[2])‖ := by
  set s : ℝ := 1 / (2 * (H R : ℝ) * (H r : ℝ)) with hs
  have hsep : s ≤ ‖((R : ℚ) : ℚ_[2]) - (r : ℚ_[2])‖ := sep_height hR hr hne
  -- all triangles are isosceles: ‖ξ − R‖ ≠ ‖R − r‖ forces ‖ξ − r‖ = max of the two
  have hRr : s ≤ ‖((R : ℚ) : ℚ_[2]) - (r : ℚ_[2])‖ := hsep
  have hne' : ‖ξ - ((R : ℚ) : ℚ_[2])‖ ≠ ‖((R : ℚ) : ℚ_[2]) - (r : ℚ_[2])‖ := by
    intro heq
    rw [heq] at hclose
    exact absurd hclose (not_lt.mpr hRr)
  have hiso : ‖ξ - (r : ℚ_[2])‖
      = max ‖ξ - ((R : ℚ) : ℚ_[2])‖ ‖((R : ℚ) : ℚ_[2]) - (r : ℚ_[2])‖ :=
    IsUltrametricDist.norm_sub_eq_max_of_norm_sub_ne_norm_sub ξ _ _ hne'
  rw [hiso]
  exact le_trans hRr (le_max_right _ _)

/-! ## 6. Heights and depths in the paper's logarithmic normalisation -/

/-- `h(r) = log₂ H(r)`, the paper's `h_k`. -/
noncomputable def hgt (r : ℚ) : ℝ := Real.logb 2 (H r)

/-- `L(ξ,r) = v₂(ξ − r) = −log₂ |ξ − r|₂`, the paper's `L_k`. -/
noncomputable def dep (ξ : ℚ_[2]) (r : ℚ) : ℝ := -Real.logb 2 ‖ξ - (r : ℚ_[2])‖

lemma two_rpow_hgt (r : ℚ) : (2 : ℝ) ^ hgt r = (H r : ℝ) := by
  have hH : (0 : ℝ) < (H r : ℝ) := by exact_mod_cast H_pos r
  exact Real.rpow_logb (by norm_num) (by norm_num) hH

lemma two_rpow_neg_dep {ξ : ℚ_[2]} {r : ℚ} (hne : ξ ≠ (r : ℚ_[2])) :
    (2 : ℝ) ^ (-dep ξ r) = ‖ξ - (r : ℚ_[2])‖ := by
  have hpos : (0 : ℝ) < ‖ξ - (r : ℚ_[2])‖ := by
    rw [norm_pos_iff]; exact sub_ne_zero_of_ne hne
  simp only [dep, neg_neg]
  exact Real.rpow_logb (by norm_num) (by norm_num) hpos

/-! ## 7. The index window -/

/-- If `f` is strictly increasing to infinity and `f 0 ≤ Y`, there is a last index at
which `f` is still `≤ Y`.  (The paper's "let `k` be the largest index with
`h_k ≤ (μ−1)X−1`".) -/
lemma exists_window {f : ℕ → ℝ} (htop : Filter.Tendsto f Filter.atTop Filter.atTop)
    {Y : ℝ} (h0 : f 0 ≤ Y) : ∃ k, f k ≤ Y ∧ Y < f (k + 1) := by
  have hex : ∃ n, Y < f n := by
    obtain ⟨n, hn⟩ := (Filter.tendsto_atTop.mp htop (Y + 1)).exists
    exact ⟨n, by linarith⟩
  classical
  set m := Nat.find hex with hm
  have hmspec : Y < f m := Nat.find_spec hex
  have hm0 : m ≠ 0 := by
    intro h
    rw [h] at hmspec
    exact absurd hmspec (not_lt.mpr h0)
  obtain ⟨k, hk⟩ : ∃ k, m = k + 1 := ⟨m - 1, by omega⟩
  refine ⟨k, ?_, by rw [← hk]; exact hmspec⟩
  have : ¬ (Y < f k) := Nat.find_min hex (by omega)
  exact not_lt.mp this


/-! ## 8. Two rpow bridges -/

lemma two_rpow_neg_one : (2 : ℝ) ^ (-1 : ℝ) = 1 / 2 := by
  rw [Real.rpow_neg (by norm_num), Real.rpow_one]
  norm_num

/-- The separation scale `1/(2 H(R) H(r))` in logarithmic form. -/
lemma two_rpow_sep (R r : ℚ) :
    (2 : ℝ) ^ (-1 - hgt R - hgt r) = 1 / (2 * (H R : ℝ) * (H r : ℝ)) := by
  have h2 : (0 : ℝ) < 2 := by norm_num
  have hHR : (0 : ℝ) < (H R : ℝ) := by exact_mod_cast H_pos R
  have hHr : (0 : ℝ) < (H r : ℝ) := by exact_mod_cast H_pos r
  have hsplit : (-1 - hgt R - hgt r) = (-1 : ℝ) + (-hgt R) + (-hgt r) := by ring
  rw [hsplit, Real.rpow_add h2, Real.rpow_add h2, two_rpow_neg_one,
      Real.rpow_neg (le_of_lt h2), Real.rpow_neg (le_of_lt h2), two_rpow_hgt, two_rpow_hgt]
  field_simp

/-- The target scale `H(r)^(-μ)` in logarithmic form. -/
lemma height_rpow_eq (r : ℚ) (μ : ℝ) :
    (H r : ℝ) ^ (-μ) = (2 : ℝ) ^ (-(μ * hgt r)) := by
  rw [← two_rpow_hgt r, ← Real.rpow_mul (by norm_num : (0:ℝ) ≤ 2)]
  ring_nf

lemma two_rpow_le_two_rpow {a b : ℝ} (hab : a ≤ b) : (2 : ℝ) ^ a ≤ (2 : ℝ) ^ b :=
  Real.rpow_le_rpow_of_exponent_le (by norm_num) hab

/-! ## 9. The abstract measure lemma (paper, Lemma 7.2) -/

/-- **Lemma 7.2, effective ε-free form.**  Given an approximation sequence `R` with odd
denominators, heights `hgt (R k) → ∞`, depths sandwiched by `θ · hgt ≤ dep ≤ Θ · hgt`
with `θ > 1`, and height growth `hgt (R (k+1)) ≤ g · hgt (R k)`, every
`μ ≥ Θ` with `μ > 1 + g/(θ − 1)` is a *measure* exponent for `ξ`:
all rationals of odd denominator and large enough height satisfy
`|ξ − r|₂ ≥ H(r)^(-μ)`.

The paper's `liminf`/`limsup` statement follows by choosing `ε > 0`, replacing
`(θ, Θ, g)` by `(θ−ε, Θ+ε, g+ε)` and reindexing from the resulting `N`; the finitely
many discarded indices and the finitely many small heights are what the paper's constant
`C` absorbs, which here is the threshold `B`. -/
theorem measure_eventually_of_exponents {ξ : ℚ_[2]} {R : ℕ → ℚ} {θ Θ g μ : ℝ}
    (hodd : ∀ k, Odd (R k).den) (hne : ∀ k, ξ ≠ ((R k : ℚ) : ℚ_[2]))
    (htop : Filter.Tendsto (fun k => hgt (R k)) Filter.atTop Filter.atTop)
    (hθ : 1 < θ) (hg : 0 < g)
    (hlow : ∀ k, θ * hgt (R k) ≤ dep ξ (R k))
    (hhigh : ∀ k, dep ξ (R k) ≤ Θ * hgt (R k))
    (hgrow : ∀ k, hgt (R (k + 1)) ≤ g * hgt (R k))
    (hΘμ : Θ ≤ μ) (hμ : 1 + g / (θ - 1) < μ) :
    ∃ B : ℝ, ∀ r : ℚ, Odd r.den → B < hgt r → (H r : ℝ) ^ (-μ) ≤ ‖ξ - (r : ℚ_[2])‖ := by
  -- the two numerical consequences of `hμ`
  have hθ1 : (0 : ℝ) < θ - 1 := by linarith
  have hμ1 : (1 : ℝ) < μ := by
    have : (0 : ℝ) < g / (θ - 1) := div_pos hg hθ1
    linarith
  have hc : 0 < (θ - 1) * (μ - 1) - g := by
    have h := (div_lt_iff₀ hθ1).mp (by linarith : g / (θ - 1) < μ - 1)
    linarith
  set c : ℝ := (θ - 1) * (μ - 1) - g with hcdef
  refine ⟨max (max 0 ((hgt (R 0) + 1) / (μ - 1))) ((g + θ - 1) / c), ?_⟩
  intro r hr hX
  set X : ℝ := hgt r with hXdef
  have hX0 : 0 < X := lt_of_le_of_lt (le_max_of_le_left (le_max_left _ _)) hX
  have hXB1 : (hgt (R 0) + 1) / (μ - 1) < X :=
    lt_of_le_of_lt (le_max_of_le_left (le_max_right _ _)) hX
  have hXB2 : (g + θ - 1) / c < X := lt_of_le_of_lt (le_max_right _ _) hX
  have hXc : g + θ - 1 < c * X := by
    have := (div_lt_iff₀' hc).mp hXB2
    linarith
  rw [height_rpow_eq r μ]
  by_cases hcase : ∃ k, r = R k
  · -- `r` is one of the approximants: the upper depth bound is the conclusion
    obtain ⟨k, rfl⟩ := hcase
    rw [← two_rpow_neg_dep (hne k)]
    refine two_rpow_le_two_rpow ?_
    have h1 : dep ξ (R k) ≤ Θ * X := hhigh k
    have h2 : Θ * X ≤ μ * X := by
      have := mul_le_mul_of_nonneg_right hΘμ (le_of_lt hX0)
      linarith
    linarith
  · -- `r` is a new rational: pick the window index and run the basic step
    push_neg at hcase
    have hRne : ∀ k, R k ≠ r := fun k h => hcase k h.symm
    have h0 : hgt (R 0) ≤ (μ - 1) * X - 1 := by
      have := (div_lt_iff₀ (by linarith : (0:ℝ) < μ - 1)).mp hXB1
      linarith
    obtain ⟨k, hk1, hk2⟩ := exists_window htop h0
    -- the window forces `hgt (R k)` to be large
    have hgk : (μ - 1) * X - 1 < g * hgt (R k) := lt_of_lt_of_le hk2 (hgrow k)
    have hdeep : X + 1 < (θ - 1) * hgt (R k) := by
      have hA : g * ((θ - 1) * hgt (R k)) = (θ - 1) * (g * hgt (R k)) := by ring
      have hB : (θ - 1) * ((μ - 1) * X - 1) < (θ - 1) * (g * hgt (R k)) :=
        mul_lt_mul_of_pos_left hgk hθ1
      have hC : g * (X + 1) < (θ - 1) * ((μ - 1) * X - 1) := by
        have : c * X = (θ - 1) * (μ - 1) * X - g * X := by rw [hcdef]; ring
        nlinarith [hXc]
      have hD : g * (X + 1) < g * ((θ - 1) * hgt (R k)) := by
        rw [hA]; linarith
      exact lt_of_mul_lt_mul_left hD (le_of_lt hg)
    -- the basic step applies
    have hclose : ‖ξ - ((R k : ℚ) : ℚ_[2])‖ < 1 / (2 * (H (R k) : ℝ) * (H r : ℝ)) := by
      rw [← two_rpow_neg_dep (hne k), ← two_rpow_sep (R k) r]
      refine Real.rpow_lt_rpow_of_exponent_lt (by norm_num) ?_
      have := hlow k
      simp only [← hXdef]
      linarith
    have hstep := basic_step (hodd k) hr (hRne k) hclose
    refine le_trans ?_ hstep
    rw [← two_rpow_sep (R k) r]
    refine two_rpow_le_two_rpow ?_
    simp only [← hXdef]
    linarith


/-! ## 10. From the eventual measure to the exponent -/

/-- **An eventual measure at exponent `μ` bounds the exponent by `μ`.**  This is the
version of `mu2_le_of_measure` that the abstract measure lemma actually delivers: no
constant `C`, but a height threshold `B`.  The two are equivalent, because the rationals
of height below the threshold are finitely many. -/
theorem mu2_le_of_measure_eventually {ξ : ℚ_[2]} {μ : ℝ}
    (hmeas : ∃ B : ℝ, ∀ r : ℚ, Odd r.den → B < hgt r →
      (H r : ℝ) ^ (-μ) ≤ ‖ξ - (r : ℚ_[2])‖) :
    mu2 ξ ≤ ENNReal.ofReal μ := by
  obtain ⟨B, hB⟩ := hmeas
  refine sSup_le ?_
  rintro x ⟨ν, hν, rfl⟩
  by_cases h : ν ≤ μ
  · exact ENNReal.ofReal_le_ofReal h
  push_neg at h
  exfalso
  obtain ⟨S, hinf, hodd, hle⟩ := hν
  obtain ⟨r, hrS, hrB⟩ := exists_large_height hinf (max ((2 : ℝ) ^ B) 2)
  have hH2 : (2 : ℝ) < (H r : ℝ) := lt_of_le_of_lt (le_max_right _ _) hrB
  have hHB : (2 : ℝ) ^ B < (H r : ℝ) := lt_of_le_of_lt (le_max_left _ _) hrB
  -- the height threshold is met
  have hgtB : B < hgt r := by
    have h1 : (2 : ℝ) ^ B < (2 : ℝ) ^ hgt r := by rw [two_rpow_hgt]; exact hHB
    exact (Real.rpow_lt_rpow_left_iff (by norm_num)).mp h1
  -- and the two estimates collide
  have h1 : (H r : ℝ) ^ (-μ) ≤ (H r : ℝ) ^ (-ν) := le_trans (hB r (hodd r hrS) hgtB) (hle r hrS)
  have h2 : (H r : ℝ) ^ (-ν) < (H r : ℝ) ^ (-μ) :=
    Real.rpow_lt_rpow_of_exponent_lt (by linarith) (by linarith)
  exact absurd h1 (not_le.mpr h2)

/-- If `μ` bounds the exponent for every `μ > m`, then `m` does. -/
lemma mu2_le_of_forall_gt {ξ : ℚ_[2]} {m : ℝ} (hm : 0 ≤ m)
    (h : ∀ μ : ℝ, m < μ → mu2 ξ ≤ ENNReal.ofReal μ) :
    mu2 ξ ≤ ENNReal.ofReal m := by
  by_contra hcon
  push_neg at hcon
  obtain ⟨x, hxmem, hx⟩ := lt_sSup_iff.mp hcon
  obtain ⟨ν, hν, rfl⟩ := hxmem
  have hmν : m < ν := by
    by_contra hle
    push_neg at hle
    exact absurd (ENNReal.ofReal_le_ofReal hle) (not_le.mpr hx)
  set μ : ℝ := (m + ν) / 2 with hμdef
  have h1 : m < μ := by rw [hμdef]; linarith
  have h2 : μ < ν := by rw [hμdef]; linarith
  have h3 : ENNReal.ofReal ν ≤ ENNReal.ofReal μ := le_trans (le_mu2 hν) (h μ h1)
  have h4 : ν ≤ μ := (ENNReal.ofReal_le_ofReal_iff (by linarith)).mp h3
  linarith

/-- If every `μ < m` is an approximation exponent, then `m ≤ mu2 ξ`. -/
lemma le_mu2_of_forall_lt {ξ : ℚ_[2]} {m : ℝ} (hm : 0 < m)
    (h : ∀ μ : ℝ, μ < m → ApproxExp 2 ξ μ) :
    ENNReal.ofReal m ≤ mu2 ξ := by
  by_contra hcon
  push_neg at hcon
  have htop : mu2 ξ ≠ ⊤ := ne_top_of_lt hcon
  set s : ℝ := (mu2 ξ).toReal with hsdef
  have hs : mu2 ξ = ENNReal.ofReal s := (ENNReal.ofReal_toReal htop).symm
  have hs0 : 0 ≤ s := ENNReal.toReal_nonneg
  have hsm : s < m := by
    rw [hs] at hcon
    exact (ENNReal.ofReal_lt_ofReal_iff hm).mp hcon
  set μ : ℝ := (s + m) / 2 with hμdef
  have h1 : μ < m := by rw [hμdef]; linarith
  have h2 : s < μ := by rw [hμdef]; linarith
  have h3 : ENNReal.ofReal μ ≤ ENNReal.ofReal s := by rw [← hs]; exact le_mu2 (h μ h1)
  have h4 : μ ≤ s := (ENNReal.ofReal_le_ofReal_iff hs0).mp h3
  linarith

/-! ## 11. Stage 5: the unbounded (Liouville) case -/

/-- **Unbounded partial quotients: the exponent is infinite.**  Paper, Theorem 6.1: if
`ξ` admits approximations to every exponent then `mu2 ξ = ∞`, i.e. `ξ` is a
`2`-adic `U₁`-number. -/
theorem mu2_eq_top_of_liouville {ξ : ℚ_[2]} (h : ∀ μ : ℝ, ApproxExp 2 ξ μ) :
    mu2 ξ = ⊤ := by
  refine ENNReal.eq_top_of_forall_nnreal_le ?_
  intro q
  have := le_mu2 (h (q : ℝ))
  rwa [ENNReal.ofReal_coe_nnreal] at this

/-! ## 12. Stage 6: the exact classification -/

/-- **The exact 2-adic irrationality exponent.**  If every exponent below `m` is attained
and every exponent above `m` is a measure exponent, then `mu2 ξ = m` exactly. -/
theorem mu2_eq_of_two_sided {ξ : ℚ_[2]} {m : ℝ} (hm : 0 < m)
    (hlow : ∀ μ : ℝ, μ < m → ApproxExp 2 ξ μ)
    (hup : ∀ μ : ℝ, m < μ → ∃ B : ℝ, ∀ r : ℚ, Odd r.den → B < hgt r →
      (H r : ℝ) ^ (-μ) ≤ ‖ξ - (r : ℚ_[2])‖) :
    mu2 ξ = ENNReal.ofReal m :=
  le_antisymm
    (mu2_le_of_forall_gt (le_of_lt hm)
      (fun μ hμ => mu2_le_of_measure_eventually (hup μ hμ)))
    (le_mu2_of_forall_lt hm hlow)

/-! ## 13. Stage 4: the bounded-partial-quotient collapse

The point of the classification: on `(0, β]` the paper's threshold
`max(1+Λ, 1+Λ/λ)` collapses to `1+Λ`, because `λ > 1`.  That collapse is what turns the
paper's Theorems 1.2 and 7.3 into an equality, and it is proved here. -/

/-- `max(1+Λ, 1+Λ/λ) = 1+Λ` whenever `1 < λ ≤ Λ`. -/
lemma threshold_collapse {lam Lam : ℝ} (hlam : 1 < lam) (hLam : lam ≤ Lam) :
    max (1 + Lam) (1 + Lam / lam) = 1 + Lam := by
  refine max_eq_left ?_
  have h0 : 0 < lam := by linarith
  have h1 : Lam / lam ≤ Lam := by
    rw [div_le_iff₀ h0]
    nlinarith
  linarith

/-- **Stage 4.**  The measure at every `μ > 1+Λ`, from the Sturmian data
`θ = 1+λ`, `Θ = 1+Λ`, `g = Λ` with `λ > 1` (paper, Theorem 7.3 together with the
collapse above). -/
theorem measure_of_sturmian_data {ξ : ℚ_[2]} {R : ℕ → ℚ} {lam Lam μ : ℝ}
    (hodd : ∀ k, Odd (R k).den) (hne : ∀ k, ξ ≠ ((R k : ℚ) : ℚ_[2]))
    (htop : Filter.Tendsto (fun k => hgt (R k)) Filter.atTop Filter.atTop)
    (hlam : 1 < lam) (hLam : lam ≤ Lam)
    (hlow : ∀ k, (1 + lam) * hgt (R k) ≤ dep ξ (R k))
    (hhigh : ∀ k, dep ξ (R k) ≤ (1 + Lam) * hgt (R k))
    (hgrow : ∀ k, hgt (R (k + 1)) ≤ Lam * hgt (R k))
    (hμ : 1 + Lam < μ) :
    ∃ B : ℝ, ∀ r : ℚ, Odd r.den → B < hgt r → (H r : ℝ) ^ (-μ) ≤ ‖ξ - (r : ℚ_[2])‖ := by
  have hLam0 : 0 < Lam := by linarith
  have hlam0 : 0 < lam := by linarith
  have hthr : 1 + Lam / ((1 + lam) - 1) < μ := by
    have h1 : Lam / lam ≤ Lam := by
      rw [div_le_iff₀ hlam0]; nlinarith
    have h2 : (1 + lam) - 1 = lam := by ring
    rw [h2]
    linarith
  exact measure_eventually_of_exponents hodd hne htop (by linarith) hLam0 hlow hhigh hgrow
    (le_of_lt hμ) hthr

/-- **The classification on `(0, β]`, in the form the note states it.**  With the Sturmian
data as hypotheses, `mu2 (Φ cγ) = 1 + Λ` exactly. -/
theorem mu2_eq_one_add_Lambda {ξ : ℚ_[2]} {R : ℕ → ℚ} {lam Lam : ℝ}
    (hodd : ∀ k, Odd (R k).den) (hne : ∀ k, ξ ≠ ((R k : ℚ) : ℚ_[2]))
    (htop : Filter.Tendsto (fun k => hgt (R k)) Filter.atTop Filter.atTop)
    (hlam : 1 < lam) (hLam : lam ≤ Lam)
    (hlow : ∀ k, (1 + lam) * hgt (R k) ≤ dep ξ (R k))
    (hhigh : ∀ k, dep ξ (R k) ≤ (1 + Lam) * hgt (R k))
    (hgrow : ∀ k, hgt (R (k + 1)) ≤ Lam * hgt (R k))
    (hattain : ∀ μ : ℝ, μ < 1 + Lam → ApproxExp 2 ξ μ) :
    mu2 ξ = ENNReal.ofReal (1 + Lam) := by
  refine mu2_eq_of_two_sided (by linarith) hattain ?_
  intro μ hμ
  exact measure_of_sturmian_data hodd hne htop hlam hLam hlow hhigh hgrow hμ


/-! ## 14. Stage 7: transfer along a bounded-distortion map

Paper, `\eqref{eq:affine}`: the relations `2Φ(1v) = 3Φ(v) + 1` and `2Φ(0v) = 3Φ(v)`
identify `Φ(1c_γ)`, `Φ(0c_γ)` and `Φ(σ^m c_γ)` with `Φ(c_γ)` up to a rational affine
change of variable, which moves heights by a bounded factor only.  The content of
"the exponent is unchanged" is isolated here, with the two distortion bounds as
hypotheses; no property of `Φ` is used. -/

/-- **Bounded distortion does not change the exponent (one inequality).**  If a map `T`
on rationals of odd denominator keeps odd denominators, is injective, contracts
`2`-adic distances by at most a factor `K`, and distorts heights by at most a factor `D`
in both directions, then `mu2 ξ ≤ mu2 ξ'`. -/
theorem mu2_le_of_distortion {ξ ξ' : ℚ_[2]} {K D : ℝ} (hK : 0 < K) (hD : 0 < D)
    {T : ℚ → ℚ} (hinj : Function.Injective T)
    (hTodd : ∀ r : ℚ, Odd r.den → Odd (T r).den)
    (hnorm : ∀ r : ℚ, Odd r.den → ‖ξ' - ((T r : ℚ) : ℚ_[2])‖ ≤ K * ‖ξ - (r : ℚ_[2])‖)
    (hHup : ∀ r : ℚ, Odd r.den → (H (T r) : ℝ) ≤ D * (H r : ℝ))
    (hHlow : ∀ r : ℚ, Odd r.den → (H r : ℝ) ≤ D * (H (T r) : ℝ)) :
    mu2 ξ ≤ mu2 ξ' := by
  refine sSup_le ?_
  rintro x ⟨ν, hν, rfl⟩
  by_cases hν0 : 0 < ν
  swap
  · push_neg at hν0
    simpa [ENNReal.ofReal_eq_zero.mpr hν0] using (zero_le (mu2 ξ'))
  -- the main step: every exponent strictly below `ν` is attained by `ξ'`
  have key : ∀ μ : ℝ, 0 < μ → μ < ν → ApproxExp 2 ξ' μ := by
    intro μ hμ0 hμν
    obtain ⟨S, hinf, hodd, hle⟩ := hν
    set W : ℝ := K * D ^ ν with hW
    have hW0 : 0 < W := by
      have : (0 : ℝ) < D ^ ν := Real.rpow_pos_of_pos hD ν
      positivity
    -- `x ^ (ν − μ) → ∞`, so `W ≤ x ^ (ν − μ)` for `x` large
    obtain ⟨M, hM⟩ := Filter.eventually_atTop.mp
      ((tendsto_rpow_atTop (by linarith : (0:ℝ) < ν - μ)).eventually_ge_atTop W)
    obtain ⟨N, hN⟩ := exists_nat_gt (D * max M 1)
    refine ⟨T '' (S \ {r : ℚ | H r ≤ N}), ?_, ?_, ?_⟩
    · exact (hinf.diff (finite_height_le N)).image hinj.injOn
    · rintro r' ⟨r, hr, rfl⟩
      exact hTodd r (hodd r hr.1)
    · rintro r' ⟨r, hr, rfl⟩
      have hrS : r ∈ S := hr.1
      have hrodd : Odd r.den := hodd r hrS
      have hrbig : (N : ℝ) < (H r : ℝ) := by
        have : N < H r := by
          simpa using lt_of_not_ge (fun h => hr.2 (Set.mem_setOf_eq ▸ h))
        exact_mod_cast this
      have hHr0 : (0 : ℝ) < (H r : ℝ) := by exact_mod_cast H_pos r
      have hHT0 : (0 : ℝ) < (H (T r) : ℝ) := by exact_mod_cast H_pos (T r)
      -- `H (T r)` is large
      have hMT : M ≤ (H (T r) : ℝ) := by
        have h1 : (H r : ℝ) ≤ D * (H (T r) : ℝ) := hHlow r hrodd
        have h2 : D * max M 1 < D * (H (T r) : ℝ) := by
          calc D * max M 1 < (N : ℝ) := hN
            _ < (H r : ℝ) := hrbig
            _ ≤ D * (H (T r) : ℝ) := h1
        have h3 : max M 1 < (H (T r) : ℝ) := lt_of_mul_lt_mul_left h2 (le_of_lt hD)
        exact le_trans (le_max_left M 1) (le_of_lt h3)
      have hWT : W ≤ (H (T r) : ℝ) ^ (ν - μ) := hM _ hMT
      -- assemble
      have hsplit : (H (T r) : ℝ) ^ (-μ)
          = (H (T r) : ℝ) ^ (ν - μ) * (H (T r) : ℝ) ^ (-ν) := by
        rw [← Real.rpow_add hHT0]; ring_nf
      have hinvν : (0 : ℝ) < (H (T r) : ℝ) ^ (-ν) := Real.rpow_pos_of_pos hHT0 _
      calc ‖ξ' - ((T r : ℚ) : ℚ_[2])‖ ≤ K * ‖ξ - (r : ℚ_[2])‖ := hnorm r hrodd
        _ ≤ K * (H r : ℝ) ^ (-ν) := by
            exact mul_le_mul_of_nonneg_left (hle r hrS) (le_of_lt hK)
        _ ≤ K * (D ^ ν * (H (T r) : ℝ) ^ (-ν)) := by
            refine mul_le_mul_of_nonneg_left ?_ (le_of_lt hK)
            have hdiv : (H (T r) : ℝ) / D ≤ (H r : ℝ) := by
              rw [div_le_iff₀ hD]
              have := hHup r hrodd; linarith [this]
            have h1 : ((H (T r) : ℝ) / D) ^ ν ≤ (H r : ℝ) ^ ν :=
              Real.rpow_le_rpow (by positivity) hdiv (le_of_lt hν0)
            have h2 : (H r : ℝ) ^ (-ν) ≤ (((H (T r) : ℝ) / D) ^ ν)⁻¹ := by
              rw [Real.rpow_neg (le_of_lt hHr0)]
              simp only [← one_div]
              exact one_div_le_one_div_of_le (Real.rpow_pos_of_pos (by positivity) ν) h1
            have h3 : (((H (T r) : ℝ) / D) ^ ν)⁻¹ = D ^ ν * (H (T r) : ℝ) ^ (-ν) := by
              rw [Real.div_rpow (le_of_lt hHT0) (le_of_lt hD), Real.rpow_neg (le_of_lt hHT0)]
              field_simp
            rw [← h3]; exact h2
        _ = W * (H (T r) : ℝ) ^ (-ν) := by rw [hW]; ring
        _ ≤ (H (T r) : ℝ) ^ (ν - μ) * (H (T r) : ℝ) ^ (-ν) :=
            mul_le_mul_of_nonneg_right hWT (le_of_lt hinvν)
        _ = (H (T r) : ℝ) ^ (-μ) := hsplit.symm
  -- conclude `ofReal ν ≤ mu2 ξ'`
  refine le_trans (le_of_eq ?_) (le_mu2_of_forall_lt hν0 ?_)
  · rfl
  · intro μ hμ
    by_cases h : 0 < μ
    · exact key μ h hμ
    · push_neg at h
      exact AdmExp_mono (by linarith) (key (ν / 2) (by linarith) (by linarith))


/-- **The exponent is preserved by a two-sided bounded-distortion correspondence.**
Applying `mu2_le_of_distortion` to `T` and to a backward map `T'` gives equality.  This
is the abstract content of "a rational affine change of variable does not change the
exponent"; the concrete instantiation to `Φ(1c_γ)`, `Φ(0c_γ)` and the shifts
`Φ(σ^m c_γ)` uses the paper's `\eqref{eq:affine}` and is *not* formalised here (see the
note's §5). -/
theorem mu2_eq_of_distortion {ξ ξ' : ℚ_[2]} {K D K' D' : ℝ}
    (hK : 0 < K) (hD : 0 < D) (hK' : 0 < K') (hD' : 0 < D')
    {T T' : ℚ → ℚ} (hinj : Function.Injective T) (hinj' : Function.Injective T')
    (hTodd : ∀ r : ℚ, Odd r.den → Odd (T r).den)
    (hTodd' : ∀ r : ℚ, Odd r.den → Odd (T' r).den)
    (hnorm : ∀ r : ℚ, Odd r.den → ‖ξ' - ((T r : ℚ) : ℚ_[2])‖ ≤ K * ‖ξ - (r : ℚ_[2])‖)
    (hnorm' : ∀ r : ℚ, Odd r.den → ‖ξ - ((T' r : ℚ) : ℚ_[2])‖ ≤ K' * ‖ξ' - (r : ℚ_[2])‖)
    (hHup : ∀ r : ℚ, Odd r.den → (H (T r) : ℝ) ≤ D * (H r : ℝ))
    (hHlow : ∀ r : ℚ, Odd r.den → (H r : ℝ) ≤ D * (H (T r) : ℝ))
    (hHup' : ∀ r : ℚ, Odd r.den → (H (T' r) : ℝ) ≤ D' * (H r : ℝ))
    (hHlow' : ∀ r : ℚ, Odd r.den → (H r : ℝ) ≤ D' * (H (T' r) : ℝ)) :
    mu2 ξ = mu2 ξ' :=
  le_antisymm
    (mu2_le_of_distortion hK hD hinj hTodd hnorm hHup hHlow)
    (mu2_le_of_distortion hK' hD' hinj' hTodd' hnorm' hHup' hHlow')

end Sturmian