import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace RecentHistory

/-- An empty buffer is one minus the indicator of at least one hit. -/
theorem buffer (a b c d : ℝ) :
    a*(1-b)*(1-c)*(1-d) =
    a*(1-c)*(1-d) - a*b*(1-d) + a*b*c - a*b*c*d := by ring

/-- Bound a quotient when the excluded mass is small. -/
theorem conditional {p q e d : ℝ} (hd : 1/2 ≤ d) (he : 0 ≤ e)
    (hu : p - q*d ≤ e) (hl : q*d - p ≤ e) :
    p/d - q ≤ 2*e ∧ q-p/d ≤ 2*e := by
  have hp : 0 < d := by linarith
  have h := mul_le_mul_of_nonneg_left hd he
  constructor
  · rw [sub_le_iff_le_add, div_le_iff₀ hp]
    nlinarith
  · rw [sub_le_iff_le_add, ← sub_le_iff_le_add', le_div_iff₀ hp]
    nlinarith

theorem delayed {p u e b : ℝ} (hp : 0 ≤ p) (hu : u ≤ p*b+e)
    (hb : b ≤ 1) : u ≤ p+e := by
  have h := mul_le_mul_of_nonneg_left hb hp
  linarith

end RecentHistory
