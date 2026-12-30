import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Survival

/-- Charging the error from the last block and earlier exclusions. -/
theorem step {a b c d t u v : ℝ} (hh : c = a-b)
    (hl : b ≤ d) (hu : d ≤ b+v)
    (h1 : t*a-u ≤ d) (h2 : d ≤ t*a+u) :
    (1-t)*a-u ≤ c ∧ c ≤ (1-t)*a+u+v := by
  constructor <;> linarith

theorem normStep {p t a b u : ℝ} (hp : 0 ≤ p)
    (ht : b ≤ (1-t)*a+u) :
    p*b ≤ p*(1-t)*a+p*u := by
  have h := mul_le_mul_of_nonneg_left ht hp
  linarith

theorem excess {x y d : ℝ} (hx : x ≤ y+d) (hy : 2*y ≤ x) :
    x ≤ 2*d := by linarith

theorem equalityGap {V e S : ℝ} (he : e*V ≤ S) : S - (e/2)*V ≥ (e/2)*V := by linarith

end Survival
