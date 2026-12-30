import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Resolution

theorem subtractErrors {x y a b e : ℝ} (ha : x-a ≤ e) (hb : b-y ≤ e) :
    (x-y)-(a-b) ≤ 2*e := by linarith

theorem strict {x y d k e : ℝ} (h : x-y ≥ k*d-e)
    (h' : k*d > e) : y < x := by linarith

theorem quotient {p q r s : ℝ} :
    r*p-s*q = (r-s)*p+s*(p-q) := by ring

theorem chaining {v x e z : ℝ} (h : v ≤ x+e) (g : x ≤ z+e) :
    v ≤ z+2*e := by linarith

theorem doubled {a b k : ℝ} (h : 2*a ≤ b) (hk : 0 ≤ k) :
    k*a + k*a ≤ k*b := by
  have t := mul_le_mul_of_nonneg_left h hk
  linarith

end Resolution
