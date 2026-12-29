import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Error propagation for a finite discretization of the average contraction. -/
namespace DimensionBudget

/-- After multiplication by R, function approximation and rounding
each cost their absolute one-step error. -/
theorem one_step {s t z w r G H e f : ℝ} (hu : r*t ≤ s+G)
    (hg : G-H ≤ e) (hw : z+H-r*w ≤ f) :
    r*(t-w) ≤ s-z+e+f := by
  linarith

/-- At each step the excess above K*h contracts. -/
theorem excess {x y K h r : ℝ} (hh : 0 < h) (hk : 0 ≤ K) (hr : 1+h ≤ r)
    (hs : r*y ≤ x + K*h^2) :
    (1+h)*max (y-K*h) 0 ≤ max (x-K*h) 0 := by
  rcases le_total (K*h) y with hy|hy
  · rw [max_eq_left (sub_nonneg.mpr hy)]
    have ht : 0 ≤ y := le_trans (mul_nonneg hk hh.le) hy
    have hu := mul_le_mul_of_nonneg_right hr ht
    apply le_trans _ (le_max_left _ _)
    linarith
  · rw [max_eq_right (sub_nonpos.mpr hy),mul_zero]
    exact le_max_right _ _

/-- A maximum of the error on a closed walk is bounded by the
steady-state tolerance. -/
theorem periodic {x y K h r : ℝ} (hh : 0 < h) (hk : 0 ≤ K) (hr : 1+h ≤ r)
    (hs : r*y ≤ x + K*h^2) (hm : x ≤ y) : y ≤ K*h := by
  have he := excess hh hk hr hs
  by_contra ht
  have hpos : 0 < y-K*h := sub_pos.mpr (lt_of_not_ge ht)
  have hc : max (x-K*h) 0 ≤ y-K*h := max_le (by linarith) hpos.le
  rw [max_eq_left hpos.le] at he
  nlinarith [mul_pos hh hpos]

#print axioms one_step
#print axioms excess
#print axioms periodic
end DimensionBudget
