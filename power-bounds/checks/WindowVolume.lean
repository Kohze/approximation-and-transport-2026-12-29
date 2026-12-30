import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith

namespace WindowVolume

theorem cancelAlignment {m p v a z c : ℝ} (ha : 0 < a)
    (h : m*(a*p) ≤ v*(a*z)*c) : m*p ≤ v*z*c := by
  apply le_of_mul_le_mul_left _ ha
  linarith

theorem interpolate {e x p q k a t : ℝ}
    (h : x ≤ p) (h' : x ≤ q) (he : 0 ≤ e) (hf : e ≤ 1)
    (g : (1-e)*p+e*q ≤ a*k-t) : x ≤ a*k-t := by
  have hp := mul_le_mul_of_nonneg_left h (sub_nonneg.mpr hf)
  have hq := mul_le_mul_of_nonneg_left h' he
  linarith

theorem total {p q l k d a : ℝ} (hd : 0 ≤ d)
    (hp : k*p ≤ l) (hq : l ≤ 3*q)
    (ha : a ≤ d*l/12+d*k*p/12-d*q) : a ≤ -(d*l)/6 := by
  have u := mul_le_mul_of_nonneg_left hp hd
  have v := mul_le_mul_of_nonneg_left hq hd
  linarith

theorem tailBound {h g u a c : ℝ} (hc : 0 < c)
    (h1 : h ≤ g + a - c*u) :
    u ≤ (g - h + a)/c := by
  apply (le_div_iff₀ hc).mpr
  linarith

end WindowVolume
