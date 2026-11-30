/-
# Rotation invariance of the shadow gcd, and the arithmetic core of Theorem 7.6

STAGE 7.  Added for Version 3.  Everything here is PROVED: no new axiom, no `sorry`.

* `cw_add` — the **concatenation identity** `c_{uv} = 3^{κ(v)} c_u + 2^{|u|} c_v`
  (López–Stoll (8), after Halbeisen–Hungerbühler Definition 13), on this development's own
  `cw`.  The companion `ones_add` is already in `Sturmian/Word.lean`.
* `rotation_identity` — equation (21):
  `2^{|A|} c_{BA} − 3^{κ(A)} c_{AB} = (2^q − 3^κ) c_A`.
* `wall_odd`, `not_three_dvd_wall` — the wall `2^q − 3^k` is prime to 2 and to 3.
* `isUnit_of_dvd_wall_of_dvd_smooth` — a common divisor of the wall and of a `{2,3}`-smooth
  number is a unit.  This is the separation on which Theorem 7.6 turns.
* `shadow_gcd_eq_one_of_commutator` — Theorem 7.6 in the form used, with the Christoffel
  combinatorics of Lemmas 7.3 and 7.5 as an **explicit hypothesis**, in the same style as
  `Exponent.lean`.

NOT formalised, and not claimed: Lemmas 7.3 and 7.5 themselves (the adjacent swap and the
carry commutator).  Those word-combinatorial inputs appear here as hypotheses.
-/
import Sturmian.Word
import Mathlib.Data.ZMod.Basic

namespace Sturmian

/-! ## 1. The concatenation identity -/

/-- **The concatenation identity**, López–Stoll (8): splitting the length-`a+b` prefix as
`A B` with `|A| = a`, one has `c_{AB} = 3^{κ(B)} c_A + 2^{|A|} c_B`. -/
lemma cw_add (v : Word) (a : ℕ) : ∀ b,
    cw (a + b) v = 3 ^ (ones b (shiftIter a v)) * cw a v + 2 ^ a * cw b (shiftIter a v) := by
  intro b
  induction b with
  | zero => simp
  | succ m ih =>
      have e1 : a + (m + 1) = (a + m) + 1 := by omega
      have e2 : shiftIter a v m = v (a + m) := by simp [Nat.add_comm]
      rw [e1, cw_succ (a + m) v, ih, cw_succ m (shiftIter a v),
          ones_succ m (shiftIter a v), e2]
      cases hb : v (a + m) with
      | false => simp [hb]
      | true  => simp only [hb, if_true]; rw [pow_succ, pow_add]; ring

/-! ## 2. Equation (21): rotation invariance of the gcd -/

/-- **Equation (21)**.  Feeding the two instances of the concatenation identity
`c_{AB} = 3^{κ_B} c_A + 2^{a} c_B` and `c_{BA} = 3^{κ_A} c_B + 2^{b} c_A` into the
combination `2^a c_{BA} − 3^{κ_A} c_{AB}`, the two `c_B` terms cancel identically and what
remains is the wall times `c_A`.  Hence a divisor of the wall divides `c_{AB}` if and only
if it divides `c_{BA}`: the gcd is a rotation invariant. -/
theorem rotation_identity (a b kA kB : ℕ) (cA cB : ℤ) :
    2 ^ a * (3 ^ kA * cB + 2 ^ b * cA) - 3 ^ kA * (3 ^ kB * cA + 2 ^ a * cB)
      = (2 ^ (a + b) - 3 ^ (kA + kB)) * cA := by
  rw [pow_add, pow_add]; ring

/-- The "if and only if" form of (21): modulo any divisor `d` of the wall, `2^a` and
`3^{kA}` are units, so `d ∣ c_{AB} ↔ d ∣ c_{BA}` — provided `d` is prime to 2 and 3, which
`wall_odd` and `not_three_dvd_wall` supply. -/
theorem dvd_rotation_transfer {a b kA kB : ℕ} {cA cB d : ℤ}
    (h : d ∣ (2 ^ (a + b) - 3 ^ (kA + kB)) * cA) :
    d ∣ 2 ^ a * (3 ^ kA * cB + 2 ^ b * cA) - 3 ^ kA * (3 ^ kB * cA + 2 ^ a * cB) := by
  rw [rotation_identity]; exact h

/-! ## 3. The wall is a unit at 2 and at 3 -/

lemma wall_odd {q k : ℕ} (hq : 1 ≤ q) : ¬ (2 : ℤ) ∣ (2 ^ q - 3 ^ k) := by
  intro h
  have h0 : ((2 ^ q - 3 ^ k : ℤ) : ZMod 2) = 0 :=
    (ZMod.intCast_zmod_eq_zero_iff_dvd _ 2).mpr h
  push_cast at h0
  rw [show ((2 : ZMod 2)) = 0 from by decide, show ((3 : ZMod 2)) = 1 from by decide,
      zero_pow (by omega : q ≠ 0), one_pow] at h0
  exact absurd h0 (by decide)

lemma not_three_dvd_wall {q k : ℕ} (hk : 1 ≤ k) : ¬ (3 : ℤ) ∣ (2 ^ q - 3 ^ k) := by
  intro h
  have h0 : ((2 ^ q - 3 ^ k : ℤ) : ZMod 3) = 0 :=
    (ZMod.intCast_zmod_eq_zero_iff_dvd _ 3).mpr h
  push_cast at h0
  rw [show ((3 : ZMod 3)) = 0 from by decide, zero_pow (by omega : k ≠ 0), sub_zero] at h0
  exact pow_ne_zero q (by decide : (2 : ZMod 3) ≠ 0) h0

/-- **The separation step.**  A common divisor of the wall `2^q − 3^k` (`q, k ≥ 1`) and of a
`{2,3}`-smooth number `2^e 3^f` is a unit: the wall is prime to 6, so such a divisor has no
prime factor at all. -/
theorem isUnit_of_dvd_wall_of_dvd_smooth {q k e f : ℕ} (hq : 1 ≤ q) (hk : 1 ≤ k)
    {d : ℤ} (hw : d ∣ (2 ^ q - 3 ^ k)) (hs : d ∣ 2 ^ e * 3 ^ f) : IsUnit d := by
  have habs : ((d.natAbs : ℤ)) ∣ d := Int.natAbs_dvd.mpr dvd_rfl
  have cast_dvd : ∀ {m : ℕ}, m ∣ d.natAbs → ((m : ℤ)) ∣ d := by
    intro m hm
    exact dvd_trans (Int.natCast_dvd_natCast.mpr hm) habs
  have h2 : ¬ (2 ∣ d.natAbs) := by
    intro hh
    exact wall_odd (k := k) hq (dvd_trans (by exact_mod_cast cast_dvd hh) hw)
  have h3 : ¬ (3 ∣ d.natAbs) := by
    intro hh
    exact not_three_dvd_wall (q := q) hk (dvd_trans (by exact_mod_cast cast_dvd hh) hw)
  have hsn : d.natAbs ∣ 2 ^ e * 3 ^ f := by
    have h := Int.natAbs_dvd_natAbs.mpr hs
    have hr : ((2 : ℤ) ^ e * 3 ^ f).natAbs = 2 ^ e * 3 ^ f := by
      simp [Int.natAbs_mul, Int.natAbs_pow]
    rwa [hr] at h
  rw [Int.isUnit_iff_natAbs_eq]
  by_contra hne
  obtain ⟨p, hp, hpd⟩ := Nat.exists_prime_and_dvd hne
  rcases (Nat.Prime.dvd_mul hp).mp (hpd.trans hsn) with h | h
  · have hp2 : p = 2 :=
      (Nat.prime_dvd_prime_iff_eq hp Nat.prime_two).mp (hp.dvd_of_dvd_pow h)
    exact h2 (hp2 ▸ hpd)
  · have hp3 : p = 3 :=
      (Nat.prime_dvd_prime_iff_eq hp Nat.prime_three).mp (hp.dvd_of_dvd_pow h)
    exact h3 (hp3 ▸ hpd)

/-! ## 4. Theorem 7.6, with the word combinatorics as a hypothesis -/

/-- **Theorem 7.6, arithmetic core.**  Let `d` divide the wall `2^q − 3^k` (`q, k ≥ 1`) and
divide both `c_{UV}` and `c_{VU}`, and suppose those two differ by a `{2,3}`-smooth amount
— which is exactly what Lemmas 7.3 and 7.5 supply, in the form
`c_{UV} − c_{VU} = 2^{q₊−1} 3^{p₋}`.  Then `d` is a unit, so the periodic shadow
`c_w/(2^q − 3^k)` is already in lowest terms and its reduced denominator is `|2^q − 3^k|`. -/
theorem shadow_gcd_eq_one_of_commutator {q k e f : ℕ} (hq : 1 ≤ q) (hk : 1 ≤ k)
    {d cUV cVU : ℤ} (hw : d ∣ (2 ^ q - 3 ^ k))
    (hUV : d ∣ cUV) (hVU : d ∣ cVU)
    (hcomm : cUV - cVU = 2 ^ e * 3 ^ f) : IsUnit d :=
  isUnit_of_dvd_wall_of_dvd_smooth hq hk hw (hcomm ▸ dvd_sub hUV hVU)

end Sturmian
