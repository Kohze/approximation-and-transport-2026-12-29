import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

namespace ExactRay

theorem scalarProduct {a b j c u : ℝ}
    (h0 : 0 ≤ a) (ha : c ≤ j*a) (hb : j ≤ 2*u*b) :
    c/2 ≤ u*a*b := by
  have t := mul_le_mul_of_nonneg_right hb h0
  linarith

theorem clearance {r b e : ℝ} (hr : 0 < r)
    (hb : 0 < b) (he : e ≤ b/2) : r*(1+e) < r*(1+b) := by
  exact mul_lt_mul_of_pos_left (by linarith) hr

theorem shrink {r j : ℝ} (hr : 0 < r) (hj : 0 < j) :
    r*(1+j/2) < r*(1+j) := by
  exact clearance hr hj (le_refl _)

theorem scales {x y t : ℝ} (h : x*y = 1) : (t*x)*y = t := by
  rw [mul_assoc, h, mul_one]

end ExactRay
