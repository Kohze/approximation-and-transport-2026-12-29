import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

noncomputable section
namespace SparsePrime

/-- Exponent available after the Frostman loss and the cofactor tail. -/
theorem metric :
    (39:ℝ)/1000 - 3/10000 + (35/1000)*(38/1000) > 4002/100000 := by
  norm_num

theorem tail :
    (38:ℝ)/1000 < 39/1000-3/10000 := by norm_num

theorem prime_savings :
    (35:ℝ)/1000 + max (1-16/200) (1-4/100-39/1000) < 1-4/100 := by
  rw [max_eq_right (by norm_num : (1:ℝ)-16/200 ≤ 1-4/100-39/1000)]
  norm_num

theorem stability :
    (84:ℝ)/100 - (16/100+5/100+35/1000) >
    (11/10)*2*(16/100+5/100+35/1000) := by norm_num

theorem eliminate (x y u v w a b c : ℝ) :
    b*(u*x + v*y - w) - v*(a*x + b*y - c) =
    (b*u-v*a)*x - (b*w-v*c) := by ring

theorem proportional {u v w a b c x y : ℝ}
    (hu : b*u-v*a = 0) (hw : b*w-v*c = 0) :
    b*(u*x+v*y-w) = v*(a*x+b*y-c) := by
  have h := eliminate x y u v w a b c
  rw [hu, hw] at h
  linarith

end SparsePrime
