import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace FixedConstant

theorem conditional {p q r s e : ℝ} (he : 0 ≤ e)
    (hp : 1/2 ≤ p) (hq : 1/2 ≤ q) 
    (hs : s*q ≤ p*r + e) : s / p ≤ r/q + 4*e := by
  have hp0 : 0 < p := by linarith
  have hq0 : 0 < q := by linarith
  have heq : 1/4 ≤ p*q := by nlinarith
  have hh := mul_le_mul_of_nonneg_left heq he
  rw [div_le_iff₀ hp0]
  apply le_of_mul_le_mul_right _ hq0
  have h : (r/q + 4*e)*p*q = p*r+4*e*(p*q) := by
    have hr' := div_mul_cancel₀ r (ne_of_gt hq0)
    calc
      _ = p*(r/q*q)+4*e*(p*q) := by ring
      _ = _ := by rw [hr']
  rw [h]
  linarith

theorem concatenate {p u a : ℝ} (hp : 0 ≤ p) (hu : u ≤ 1) (ha : p ≤ a) :
    p*u ≤ a := by
  have h := mul_le_mul_of_nonneg_left hu hp
  linarith

theorem gap {b N s P : ℝ} (h : b*s < b*N-P) :
    P < b*(N-s) := by linarith

theorem margin {x y d a : ℝ} (h : x+d < y) (ha : a ≤ x) :
    a + d < y := by linarith

end FixedConstant
