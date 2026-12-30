import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

noncomputable section
namespace EscapeSpectrum

/-- Gain after random assignment when less than one unit
of precision is used. Covers ties and a singleton subset. -/
theorem gain {p x k b : ℝ} (hp : p < 1) (hx : 0 ≤ x)
    (hk : 1 ≤ k) (hb : k ≤ b) :
    0 < b*x+k*(1-x)-p := by
  linarith [mul_nonneg (sub_nonneg.mpr hb) hx]

/-- Divide a window in a region of slowly varying means.
The time-weighted mass error is the error at the right endpoint. -/
theorem window (p x y s t : ℝ) (hx : x = p*s) :
    y-x-p*(t-s) = y-p*t := by rw [hx]; ring

/-- At the threshold speed r both the box count and ordinary
balls give the same cost for a fractional amount p. -/
theorem formula (r k D m q p : ℝ) :
    D-p+((m-k)*r-(D-q)) = m*r-(k*r+(p-q)) := by ring

/-- An occupation excess leaves an exponential gap even after
both covering errors are taken into account. -/
theorem gap {p q a b g : ℝ} (hq : p+3*g ≤ q)
    (ha : a ≤ g) (hb : b ≤ g) :
    -q+p+a+b ≤ -g := by linarith

theorem residual {x y b : ℝ} (h : x ≤ y) :
    max 0 (b-x) - max 0 (b-y) ≤ y-x := by
  rcases le_total b x with ht|ht
  · rw [max_eq_left (sub_nonpos.mpr ht),max_eq_left (sub_nonpos.mpr (ht.trans h))]
    linarith
  · rw [max_eq_right (sub_nonneg.mpr ht)]
    linarith [le_max_right (0:ℝ) (b-y)]

end EscapeSpectrum
