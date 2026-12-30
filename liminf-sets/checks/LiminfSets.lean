import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

noncomputable section
namespace LiminfSets

/-- When at least one determinant is nonzero, its common divisor
is absorbed even in the coordinates with determinant zero. -/
theorem coordinate {H g k : ℝ} (hs : g ≤ H)
    (hk : k*g ≤ H) : (2*k+1)*g ≤ 3*H := by linarith

theorem annulus {a r s t : ℝ} (h : 2*a < r)  
    (hs : s ≤ r/2) (ht : t ≤ a) : s < r-t := by linarith

theorem scale (n a : ℝ) :
    n+1-n*(1+1/n+a) = 1-n*(1/n)-n*a := by ring

theorem ratio {D b : ℝ} (hd : 0 < D) (hb : 0 < b) :
    (D+b) * min 1 (D/b) ≤ 2*D := by
  rcases le_total b D with h|h
  · have hl := mul_le_mul_of_nonneg_left (min_le_left (1:ℝ) (D/b))
      (add_nonneg hd.le hb.le)
    linarith
  · have hl := mul_le_mul_of_nonneg_left (min_le_right (1:ℝ) (D/b))
      (add_nonneg hd.le hb.le)
    have hu := mul_le_mul_of_nonneg_right (show D+b ≤ 2*b by linarith)
      (div_nonneg hd.le hb.le)
    have eq : 2*b*(D/b) = 2*D := by
      rw [mul_assoc, mul_div_cancel₀ _ (ne_of_gt hb)]
    exact hl.trans (hu.trans eq.le)

end LiminfSets
