import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith

namespace CompactPressure

theorem blockDeficit {g n w u : ℝ} (hn : 0 ≤ n) (hu : 0 ≤ u)
    (hg : n ≤ 2*g)
    (hw : w ≤ -15*u*g + 10*u*(n-g) + u*n) :
    w ≤ -(u*n) := by
  have t := mul_le_mul_of_nonneg_left hg hu
  have v := mul_nonneg hu hn
  linarith

theorem layerCharge {z D a u : ℝ} (hd : 4*a ≤ D)
    (ha : 1000*u ≤ a) (hu : 0 ≤ u)
    (h : z ≤ -D + a + 22*u) : z ≤ -40*u := by linarith

theorem prefixSuffix {v w s t d u : ℝ} (hd : 4*u < t-s)
    (h1 : v ≤ s+u) (h2 : t-u ≤ w)
    (h3 : w-v ≤ d+2*u) : 0 < d := by linarith

theorem arityGain {a u v w z : ℝ} (hu : 0 < u)
    (h : 1000*u ≤ a) (hv : -21*u ≤ v)
    (hw : -21*u ≤ w) (hz : a/2+v+w ≤ z) : 0 < z := by linarith

theorem overlap {l r T n j : ℕ} (h : l+T+j ≤ r)
    (hb : r ≤ l+n) : j ≤ r-(l+T) ∧ r-(l+T) ≤ n := by omega

end CompactPressure
