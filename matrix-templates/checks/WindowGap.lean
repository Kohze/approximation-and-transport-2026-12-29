import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

noncomputable section
namespace WindowGap

/-- The arithmetic correction cannot destroy discrete concavity. -/
theorem secondDifference {u x : ℝ} (hu : 0 ≤ u) (hv : u ≤ 1)
    (hx : 0 ≤ x) (hy : x ≤ 1) :
    -2*u^2 + 2*max (u-x) 0 + 2*max (u+x-1) 0 ≤ 2*u*(1-u) := by
  rcases le_total (u-x) 0 with h|h
  · rw [max_eq_right h]
    rcases le_total (u+x-1) 0 with j|j
    · rw [max_eq_right j]; linarith
    · rw [max_eq_left j]; linarith
  · rw [max_eq_left h]
    rcases le_total (u+x-1) 0 with j|j
    · rw [max_eq_right j]; linarith
    · rw [max_eq_left j]; linarith

theorem squareIdentity (a k c : ℝ) :
    a*k+k*c+a*c =
      (a+k+c)^2/3 - 3/4*(k-(a+k+c)/3)^2 - (c-a)^2/4 := by
  ring

theorem parityEven (u : ℝ) :
    (1-u/2)*(u/2)-u*(1-u)/4 = u/4 := by
  ring

theorem parityOdd (u : ℝ) :
    ((1-u)/2)*(1-(1-u)/2)-u*(1-u)/4 = (1-u)/4 := by
  ring

theorem nearestComparison {x h : ℝ} (hh : 0 ≤ h)
    (hx : -h/3 ≤ x) (hy : x ≤ h/3) (z : ℝ) (hz : z ≤ -h ∨ h ≤ z) :
    x^2 + h^2/3 ≤ (x+z)^2 := by
  rcases hz with l|l
  · have H := mul_nonneg (show 0 ≤ -z-h by linarith)
        (show 0 ≤ -z+h-2*x by linarith)
    have J := mul_nonneg hh (show 0 ≤ h/3-x by linarith)
    linarith
  · have H := mul_nonneg (show 0 ≤ z-h by linarith)
        (show 0 ≤ z+h+2*x by linarith)
    have J := mul_nonneg hh (show 0 ≤ h/3+x by linarith)
    linarith

theorem maximal {x y h w u v : ℝ} (hw : 0 ≤ w) (hh : 1 ≤ w*h^2)
    (hg : x^2 + h^2/3 ≤ y^2) (hu : 0 ≤ u) (hv : v ≤ 1/4) :
    -(3/4)*w*y^2+v ≤ -(3/4)*w*x^2+u := by
  have H := mul_le_mul_of_nonneg_left hg hw
  linarith

#print axioms secondDifference
#print axioms squareIdentity
#print axioms parityEven
#print axioms parityOdd
#print axioms nearestComparison
#print axioms maximal
end WindowGap
