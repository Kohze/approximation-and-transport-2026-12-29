import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-! Sharp tangent bounds for the function in the integer-height limit.
The critical equation for u is an explicit hypothesis. -/
namespace CuspResponse
open Real

noncomputable def psi (t : ℝ) : ℝ := t * log |t|

theorem tangent (t u : ℝ) (hu : 0 < u) (he : log u + 1 + u = 0)
    (ht : t ≤ 1) : psi t ≤ u * (1 - t) := by
  unfold psi
  by_cases h : 0 ≤ t
  · rw [abs_of_nonneg h]
    exact le_trans (mul_nonpos_of_nonneg_of_nonpos h (log_nonpos h ht))
      (mul_nonneg hu.le (sub_nonneg.mpr ht))
  · have hn : t < 0 := lt_of_not_ge h
    have ha := neg_pos.mpr hn
    rw [abs_of_neg hn]
    have b := Real.log_le_sub_one_of_pos (div_pos hu ha)
    rw [Real.log_div hu.ne' ha.ne'] at b
    have g := mul_le_mul_of_nonneg_right b ha.le
    rw [sub_mul, sub_mul, div_mul_cancel₀ _ ha.ne', one_mul] at g
    nlinarith [congrArg (fun z : ℝ => z * t) he]

theorem lower (t u : ℝ) (hu : 0 < u) (he : log u + 1 + u = 0)
    (ht : -1 ≤ t) : -u * (1 + t) ≤ psi t := by
  have g := tangent (-t) u hu he (by linarith)
  unfold psi at *
  rw [abs_neg] at g
  linarith

theorem extremal_pair (u : ℝ) (hu : 0 < u) (he : log u + 1 + u = 0) :
    u / (1 + u) * 1 + 1 / (1 + u) * (-u) = 0 ∧
    u / (1 + u) * psi 1 + 1 / (1 + u) * psi (-u) = u := by
  have h : 1 + u ≠ 0 := by linarith
  unfold psi
  rw [abs_one, log_one, abs_neg, abs_of_pos hu,
    show log u = -1 - u by linarith]
  constructor <;> field_simp <;> ring

#print axioms tangent
#print axioms lower
#print axioms extremal_pair
end CuspResponse
