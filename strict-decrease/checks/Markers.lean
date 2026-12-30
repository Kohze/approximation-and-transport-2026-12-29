import Mathlib.Algebra.Order.Field.Basic
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith

namespace Markers

theorem weightedCount {a b c d g : ℝ} (h : a ≤ b * c * (1 + g))
    (h' : (1 + d) * (b*c) < a) (hp : 0 < b*c) : d < g := by
  apply lt_of_mul_lt_mul_left _ hp.le
  linarith

theorem separate {x y s t : ℝ} (h : x ≤ s + t/6)
    (k : y ≥ s + 5*t/6) : y - x ≥ 2*t/3 := by linarith

theorem aligned {x y z w : ℝ} (h : x + z = y + w) (k : x < y) : w < z := by
  linarith

theorem countDeficit {n b k u : ℝ} (hb : b ≥ n/2)
    (hk : b ≤ 6*k) (hu : u ≤ n/48) :
    n/16 ≤ k-u := by linarith

theorem extraEntropy {a b c M : ℝ} (ha : a ≤ b + c)
    (hm : 0 < M) (hc : 1 ≤ M * (a-b)) : 1/M ≤ c := by
  apply (div_le_iff₀ hm).mpr
  have t := mul_le_mul_of_nonneg_left ha hm.le
  linarith

end Markers
