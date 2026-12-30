import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

noncomputable section
namespace FastFibers

/-- The compensating shears consume a full unit of time:
the branch exponent plus the logarithm of the relative
interval length is exactly minus the block length. -/
theorem branch (a b l : ℝ) :
    (b-(1-a))*l+(-a*l-b*l) = -l := by ring

/-- The lower estimate on a transverse wedge has two terms.
At least one must offset the modified row exponent. -/
theorem dichotomy {x y h u t a c : ℝ} (ht : 0 ≤ t)
    (hx : x+(a-h-u)*t < c)
    (hy : y+(1-a+u)*t < c)
    (ha : u ≤ a) (hh : u ≤ 1-a)
    (hmax : 0 ≤ max (x-h*t) (y+2*u*t)) :
    0 < c := by
  rcases le_max_iff.mp hmax with h1|h1
  · linarith [mul_nonneg (sub_nonneg.mpr ha) ht]
  · have H : 0 ≤ 1-a-u := by linarith
    linarith [mul_nonneg H ht]

theorem dual_scale {x y h a b t u : ℝ} (ht : 0 ≤ t)
    (hu : 2*u ≤ b) (ha : h ≤ a) :
    max (x+2*u*t) (y-h*t) ≤ max (x+b*t) (y-a*t)+(a-h)*t := by
  apply max_le
  · linarith [le_max_left (x+b*t) (y-a*t),
      mul_le_mul_of_nonneg_right hu ht, mul_nonneg (sub_nonneg.mpr ha) ht]
  · linarith [le_max_right (x+b*t) (y-a*t)]

theorem cancel (D M s t e : ℝ) :
    (t-D*t)+(D-M)*t-(D-M)*s
      + (M-1+e)*(t-s) =
    -(D-1)*s+e*(t-s) := by
  ring

end FastFibers
