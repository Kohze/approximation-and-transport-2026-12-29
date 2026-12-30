import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SecondTerm

theorem twoSigns {k x r : ℝ} (hx : -r < x) (hy : x < r) :
    k-r < k+x ∧ k+x < k+r := by constructor <;> linarith

theorem smallInterval {s r z : ℝ} (hr : 0 < r)
    (hu : s ≤ 2*r) (hz : z ≤ r*s*s) (hs : 0 ≤ s) :
    z ≤ 4*r^3 := by
  have ha := mul_self_le_mul_self hs hu
  have hb := mul_le_mul_of_nonneg_left ha hr.le
  linarith

theorem correction (a b k : ℝ) :
    a + a*(a*b - a*(b-k)) + a^2/2 = a + a^2*(k+1/2) := by ring

theorem triple {n : ℝ} (h : 2 ≤ n) : n-1 ≤ n*(n-1)/2 := by
  nlinarith
end SecondTerm
