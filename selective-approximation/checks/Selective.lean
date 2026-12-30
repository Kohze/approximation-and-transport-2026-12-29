import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Selective

theorem cap {x y H : ℝ} (hx : x ≤ H / 2)
    (hy : H ≤ y + x) : H/2 ≤ y := by linarith

theorem band {a b k : ℝ} (h : k < (a-b)/2) (hb : b < a) :
    0 < a-b-k := by linarith

theorem recover {x y : ℝ} {M q j z : ℤ} (e : q*j-M*z=1)
    (h : (M:ℝ)*q*x ≤ 1) (hh : (M:ℝ)*q*y ≤ (M:ℝ)*q*x+((q*j-M*z:ℤ):ℝ)) :
    (M:ℝ)*q*y ≤ 2 := by
  rw [e] at hh
  simp at hh
  linarith

theorem selection {p b d : ℝ} (hp : 0 ≤ p) (h : b ≤ d) :
    p*b ≤ p*d := mul_le_mul_of_nonneg_left h hp

end Selective
