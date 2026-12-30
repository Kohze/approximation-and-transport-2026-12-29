import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith

namespace ClearanceScales

theorem charges {a b k n e d f c : ℝ} (h : k*n ≤ d+e)
    (hd : a*d ≤ c/2*f) (he : a*e ≤ a*(f-b)) (ha : 0 ≤ a) :
    a*(k*n)-c*f ≤ (a-c/2)*f-a*b := by
  have t := mul_le_mul_of_nonneg_left h ha
  linarith

theorem balance {a b k n e d f c : ℝ} (h : k*n ≤ d+e)
    (hd : a*d ≤ c/2*f) (he : e ≤ f-b) (ha : 0 ≤ a)
    (hp : a*(k*n) > c*f) : a*b < (a-c/2)*f := by
  have q := charges h hd (mul_le_mul_of_nonneg_left he ha) ha
  linarith

theorem iterated {q : ℝ} (hq : 0 ≤ q) (x : ℕ → ℝ)
    (h : ∀ i, x (i+1) ≤ q * x i) (i : ℕ) :
    x i ≤ q^i * x 0 := by
  induction i with
  | zero => rw [pow_zero, one_mul]
  | succ i ih =>
    have t := le_trans (h i) (mul_le_mul_of_nonneg_left ih hq)
    rwa [pow_succ', mul_assoc]

theorem coverLoss {r l d s : ℝ} (h : r ≤ 3*l)
    (hd : 0 ≤ d) (hs : s*r ≤ d/12*r) :
    s*r-d*l ≤ -(d/4)*r := by
  have t := mul_le_mul_of_nonneg_left h hd
  linarith

end ClearanceScales
