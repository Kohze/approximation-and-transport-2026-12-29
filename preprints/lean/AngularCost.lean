import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith

namespace AngularCost

theorem upperCharge {z L k c s : ℝ} (hc : 0 ≤ c)
    (h : L ≤ 2*k) (g : s ≤ z + c*L - 4*c*k) : s ≤ z - 2*c*k := by
  have t := mul_le_mul_of_nonneg_left h hc
  linarith

theorem targetSlice {a b d p : ℝ} (h : 2*d ≤ b-a)
    (hp : a+(b-a)/3 ≤ p) (hq : p ≤ b-(b-a)/3) :
    a + d/2 ≤ p ∧ p ≤ b - d/2 := by constructor <;> linarith

theorem massAfterCut {total low high b : ℝ}
    (ht : total ≤ low+high) (hl : low ≤ b/2)
    (hb : b ≤ total) : b/2 ≤ high := by linarith

theorem absorb {x y z p : ℝ} (h : z + p ≤ x)
    (e : y ≤ z + p/2) : p/2 ≤ x-y := by linarith

theorem productCharge {t a b p q : ℝ} (ht : 0 ≤ t) (ha : p ≤ a)
    (hb : q ≤ b) (hp : 0 ≤ p) (hb' : 0 ≤ b) : t*(p*q) ≤ t*(a*b) := by
  exact mul_le_mul_of_nonneg_left (le_trans (mul_le_mul_of_nonneg_left hb hp) (mul_le_mul_of_nonneg_right ha hb')) ht

end AngularCost
