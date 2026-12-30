import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

namespace ContinuityWindow

theorem deficit {n d h k x : ℝ} (hd : 0 < d) (hk : k ≥ x/2)
    (hx : x > 0) (hh : h > n*d-d/4) :
    n*d*x-k*d < h*x := by
  nlinarith [mul_pos (sub_pos.mpr hh) hx,
    mul_nonneg (sub_nonneg.mpr hk) hd.le]

theorem budget {k n b e : ℝ} (hb : b ≥ n/10)
    (hk : b ≤ 6*k) (he : e ≤ k/4) : n/80 ≤ k-e := by
  linarith

theorem joined {x a b c l : ℝ}
    (h : x ≥ 1 + l) (h1 : a ≤ l/4) (h2 : b ≤ l/4)
    (h3 : c ≤ l/4) : x - (a+b+c) ≥ 1+l/4 := by linarith

theorem timeCost {h c e : ℝ} (he : 0 < e) (hc : 0 ≤ c)
    (hh : 0 ≤ h) :
    h - (1+h*c)*e ≤ (h-e)/(1+c*e) := by
  apply (le_div_iff₀ (by positivity : 0 < 1+c*e)).mpr
  have t : 0 ≤ (1+h*c)*c*e^2 := by positivity
  linarith

end ContinuityWindow
