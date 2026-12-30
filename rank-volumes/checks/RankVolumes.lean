import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace RankVolumes

theorem plane (n : ℝ) :
    n*(n-1)/2 - (n-1) = (n-1)*(n-2)/2 := by ring

theorem surplus {x : ℝ} (h : 3 ≤ x) :
    1 ≤ (x-1)*(x-2)/2 := by nlinarith

theorem combine (x y : ℝ) :
    (x+y-1)*(x+y-2)/2 - (x-1)*(x-2)/2 -
      (y-1)*(y-2)/2 = x*y-1 := by ring

theorem planeBound {x y : ℝ} (hx : 1 ≤ x) (hy : 1 ≤ y) :
    (x-1)*(x-2)/2 + (y-1)*(y-2)/2 ≤ (x+y-1)*(x+y-2)/2 := by
  have p := mul_le_mul hx hy (by linarith : (0:ℝ) ≤ 1) (by linarith)
  linarith [combine x y]

theorem suppress (e a b m : ℝ) (he : 0 ≤ e)
    (h : a ≤ b) (hb : e*b ≤ m) : e*a ≤ m :=
  (mul_le_mul_of_nonneg_left h he).trans hb

theorem secondDifference (x y z : ℝ) :
    (x-y)-(y-z)=x-2*y+z := by ring

end RankVolumes
