import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/- In draft 65 let B=b^2 and u=(q/Q)^2. The real error
in the displacement denominator is in [0,2]. The same
right digit works with both choices of sign on the left. -/
namespace RationalArms

theorem signs {B u j x y z : ℝ} (hb : 1 ≤ B) (hu : 1 ≤ B*u)
    (hj : 6 * max 1 u ≤ j) (hj' : j ≤ 6 * max 1 u + 1)
    (hx : 0 ≤ x) (hy : 0 ≤ y) (hy' : y ≤ 2)
    (hz : 0 ≤ z) (hz' : z ≤ 2) :
    1/(16*B+x) < u/(j+y) ∧ u/(j+y) < 1/(2+z) ∧
    0 < u/(j+y) ∧ u/(j+y) ≤ 1/6 := by
  have hb' : 0 < B := by linarith
  have hu' : 0 < u := by
    by_contra! h
    linarith [mul_nonpos_of_nonneg_of_nonpos hb'.le h]
  have hju : 6*u ≤ j := le_trans
    (mul_le_mul_of_nonneg_left (le_max_right _ _) (by norm_num)) hj
  have hjv : 6*1 ≤ j := le_trans
    (mul_le_mul_of_nonneg_left (le_max_left _ _) (by norm_num)) hj
  have h1 : 0 < 16*B+x := by linarith
  have h2 : 0 < j+y := by linarith
  have h3 : 0 < 2+z := by linarith
  have hm : max 1 u ≤ B*u := max_le hu (by nlinarith)
  refine ⟨?_,?_,div_pos hu' h2,?_⟩
  · rw [div_lt_div_iff₀ h1 h2]
    nlinarith [mul_nonneg hu'.le hx]
  · rw [div_lt_div_iff₀ h2 h3]
    nlinarith
  · rw [div_le_div_iff₀ h2 (by norm_num : (0:ℝ) < 6)]
    linarith

/-- Sufficient margin for the second arm after reduction. The incoming
tail may add 1/Q^2. The normalization is omega = (q/Q)^2. -/
theorem transfer {T R H B q Q gap h : ℝ}
    (hb : 1 ≤ B) (hq : 0 < q) (hQ : 0 < Q)
    (hr : (q/Q)^2 * R ≤ T)
    (loss : H + 2*B^2/q^2 + gap ≤ R)
    (small : h ≤ (q/Q)^2*gap) :
    (q/Q)^2 * H + 1/Q^2 ≤ T - h := by
  have h0 := le_trans (mul_le_mul_of_nonneg_left loss (sq_nonneg (q/Q))) hr
  have h1 : 1/Q^2 ≤ (q/Q)^2*(2*B^2/q^2) := by
    field_simp
    nlinarith
  linarith

/-- A small change in the sum of the two arms produces a one-sided
upper error for the height after reflection. Only one reciprocal
needs an a priori upper bound. -/
theorem reciprocal {x y K e : ℝ} (hx : 0 < x) (hy : 0 < y)
    (he : 0 ≤ e) (hk : 1/x ≤ K) (h : y ≤ x+e) :
    1/x ≤ 1/y + K^2*e := by
  rcases le_total y x with h'|h'
  · exact le_add_of_le_of_nonneg (one_div_le_one_div_of_le hy h')
      (mul_nonneg (sq_nonneg K) he)
  · have hy' := (one_div_le_one_div_of_le hx h').trans hk
    have hk' : 0 ≤ K := le_trans (by positivity : 0 ≤ 1/x) hk
    have hmul := mul_le_mul hk hy' (by positivity) hk'
    have hsub : 1/x - 1/y = (1/x*(1/y))*(y-x) := by field_simp
    rw [← sub_le_iff_le_add', hsub, sq]
    exact mul_le_mul hmul (by linarith) (by linarith) (mul_self_nonneg K)

end RationalArms
