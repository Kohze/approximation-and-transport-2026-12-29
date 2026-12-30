import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

noncomputable section
namespace MaximalProfile

theorem upper (w l : ℝ) :
    w ≤ l + max (w-l) 0 := by
  linarith [le_max_left (w-l) (0:ℝ)]

theorem residual (a l b x : ℝ) :
    a + x + (1-b)*l = l + (a + (x-b*l)) := by ring

/-- Raising negative differences to zero can be implemented
by deleting those coordinates of a finite minorant. -/
theorem prune {w l b : ℝ} (hb : 0 ≤ b) (hw : w ≤ l) :
    b*w ≤ b*l := mul_le_mul_of_nonneg_left hw hb

theorem gain (t u e : ℝ) :
    1-u - (u*(t-e)) = 1-u*(1+t)+u*e := by ring

theorem determinant {b r : ℝ} (hb : 0 < b) (hr : 0 < r) :
    (b+r)*min 1 (r/b) ≤ 2*r := by
  rcases le_total b r with h|h
  · have hl := mul_le_mul_of_nonneg_left (min_le_left (1:ℝ) (r/b))
      (add_nonneg hb.le hr.le)
    linarith
  · have hl := mul_le_mul_of_nonneg_left (min_le_right (1:ℝ) (r/b))
      (add_nonneg hb.le hr.le)
    have hu := mul_le_mul_of_nonneg_right (show b+r ≤ 2*b by linarith)
      (div_nonneg hr.le hb.le)
    have eq : 2*b*(r/b) = 2*r := by
      rw [mul_assoc, mul_div_cancel₀ _ (ne_of_gt hb)]
    exact hl.trans (hu.trans eq.le)

end MaximalProfile
