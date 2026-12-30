import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

noncomputable section
namespace Fibers

theorem weighted_log (c u T : ℝ) :
    max (c*u-T) 0 = c*u-min (c*u) T := by
  rcases le_total (c*u) T with h|h
  · rw [min_eq_left h, max_eq_right (sub_nonpos.mpr h)]
    ring
  · rw [min_eq_right h, max_eq_left (sub_nonneg.mpr h)]

theorem cost_update (a b x y : ℝ) :
    a*(1-min x y)+b = a*(1-x)+b+a*(x-min x y) := by ring

theorem near_max {v m e r H g h : ℝ} (hb : m-e ≤ v)
    (hs : g ≤ m) (ha : v-r ≤ h)
    (hc : h+H ≤ g+r) : H ≤ e+2*r := by linarith

theorem summable {t a r u s : ℝ} (he : 1+u < s*(1+t-a-r)) :
    1+u-s*(1+t-a-r) < 0 := by linarith

theorem price_round {x y z h : ℝ} (hz : z ≤ x)
    (ha : z ≤ y+h) (hh : 0 ≤ h) :
    x-min x y ≤ x-z+h := by
  rcases le_total x y with q|q
  · rw [min_eq_left q]
    linarith
  · rw [min_eq_right q]
    linarith

end Fibers
