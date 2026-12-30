import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/- For draft 67 normalize the positive endpoint to 1.
For an interval containing both signs this checks the support
lines, the two-point attainment and the rescaling identity. -/
namespace OffsetRange
open Real

noncomputable def psi (x : ℝ) : ℝ := x * log |x|

theorem rescale (b x : ℝ) (hb : 0 < b) :
    psi (b*x) = b*psi x + b*x*log b := by
  by_cases hx : x = 0
  · simp [hx, psi]
  unfold psi
  rw [abs_mul, abs_of_pos hb, Real.log_mul hb.ne' (abs_ne_zero.mpr hx)]
  ring

theorem on_negative {v x : ℝ} (hv : 0 < v) (hx : x < 0) :
    psi x ≤ v + (1 + log v)*x := by
  have hn := neg_pos.mpr hx
  have h := Real.log_le_sub_one_of_pos (div_pos hv hn)
  rw [Real.log_div hv.ne' hn.ne'] at h
  have g := mul_le_mul_of_nonneg_right h hn.le
  rw [sub_mul, sub_mul, div_mul_cancel₀ _ hn.ne', one_mul] at g
  unfold psi
  rw [abs_of_neg hx]
  linarith

theorem on_positive {x : ℝ} (hx : 0 ≤ x) (hb : x ≤ 1) : psi x ≤ 0 := by
  unfold psi
  rw [abs_of_nonneg hx]
  exact mul_nonpos_of_nonneg_of_nonpos hx (Real.log_nonpos hx hb)

/-- For v at least u, the tangent at -v dominates on the whole
interval to the left of 1. At v=u it also touches the right end. -/
theorem tangent {u v x : ℝ} (hu : 0 < u) (he : log u + 1 + u = 0)
    (hv : u ≤ v) (hx : x ≤ 1) :
    psi x ≤ v + (1+log v)*x ∧ psi (-v) = v + (1+log v)*(-v) := by
  have hp := hu.trans_le hv
  constructor
  · rcases lt_or_ge x 0 with hn | hn
    · exact on_negative hp hn
    have hc : 0 ≤ v+1+log v := by linarith [Real.log_le_log hu hv]
    apply (on_positive hn hx).trans
    linarith [mul_nonneg hp.le (sub_nonneg.mpr hx), mul_nonneg hc hn]
  · unfold psi
    rw [abs_neg,abs_of_pos hp]
    ring

/-- When the normalized interval starts at -v to the right of
the contact, its endpoint chord dominates the whole interval. -/
theorem chord {u v x : ℝ} (he : log u + 1 + u = 0)
    (hp : 0 < v) (hv : v ≤ u) (hl : -v ≤ x) (hr : x ≤ 1) :
    psi x ≤ psi (-v)/(1+v)*(1-x) := by
  have hd : 0 < 1+v := by linarith
  have hc : log v + 1 + v ≤ 0 := by linarith [Real.log_le_log hp hv]
  have hi : psi (-v) = -v*log v := by simp [psi,abs_of_pos hp]
  rw [hi]
  rcases lt_or_ge x 0 with hn | hn
  · apply (on_negative hp hn).trans
    rw [div_mul_eq_mul_div, le_div_iff₀ hd]
    linarith [mul_nonpos_of_nonpos_of_nonneg hc (show 0 ≤ v+x by linarith)]
  · apply (on_positive hn hr).trans
    have hlog : log v ≤ 0 := by linarith
    exact mul_nonneg (div_nonneg (mul_nonneg_of_nonpos_of_nonpos
      (neg_nonpos.mpr hp.le) hlog) hd.le) (sub_nonneg.mpr hr)

/-- Attainment by the extremizing two-point distribution.
Use v=u when the full tangent is available. -/
theorem attain {v r : ℝ} (hp : 0 < v) (hl : -v ≤ r) (hr : r ≤ 1) :
    ∃ a : ℝ, 0 ≤ a ∧ a ≤ 1 ∧ a*(-v)+(1-a)*1 = r ∧
       a*psi (-v)+(1-a)*psi 1 = psi (-v)/(1+v)*(1-r) := by
  have hd : 0 < 1+v := by linarith
  refine ⟨(1-r)/(1+v), div_nonneg (by linarith) hd.le, ?_, ?_, ?_⟩
  · rw [div_le_iff₀ hd]
    linarith
  · field_simp
    ring
  · rw [show psi 1=0 by simp [psi]]
    ring

theorem transition {u r : ℝ} (hu : 0 < u) :
    -u*(r+1) < r ↔ -u/(1+u) < r := by
  rw [div_lt_iff₀ (show 0 < 1+u by linarith)]
  constructor <;> intro h <;> linarith

end OffsetRange
