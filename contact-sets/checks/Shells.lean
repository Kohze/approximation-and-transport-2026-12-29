import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

noncomputable section
namespace Shells

/-- After replacing the height by the minimum distance on a closed set. -/
theorem contact {T h d s a b : ℝ} 
    (h1 : T*(h-s) ≤ a) (h2 : -b ≤ T*(h-d)) :
    T*(d-s) ≤ a+b := by
  linarith

theorem pair_left {x l r : ℝ} (hl : x ≤ l) (hr : l ≤ r) :
    |x - (l+r)/2| - (r-l)/2 = l-x := by
  rw [abs_of_nonpos (show x - (l+r)/2 ≤ 0 by linarith)]
  ring

theorem pair_right {x l r : ℝ} (hl : l ≤ r) (hr : r ≤ x) :
    |x - (l+r)/2| - (r-l)/2 = x-r := by
  rw [abs_of_nonneg (show 0 ≤ x - (l+r)/2 by linarith)]
  ring

theorem avoidance {p q M n A E : ℝ}
    (h2 : E < (p-q)*n)
    (h3 : A ≤ q*n) (h4 : p*n ≤ M) :
    A+E < M := by linarith

theorem frequency {p i : ℝ} (hp : 1/2 ≤ p) :
    p*i+1 ≤ p*(i+2) := by linarith

end Shells
