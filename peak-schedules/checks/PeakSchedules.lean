import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

noncomputable section
namespace PeakSchedules

theorem history (s past n m : ℝ) :
    s*n-(1-s)*past + (s*m-n) = s*m-(1-s)*(past+n) := by ring

/-- Dual estimate interpolating the short and long cases. -/
theorem inverse_product {W S D N : ℝ} (h : 0 < S) (hn : 0 < N)
    (hw : 0 ≤ W) :
    (1+W*S/N) * min D (N/S) ≤ D+W := by
  have h1 := mul_le_mul_of_nonneg_left (min_le_right D (N/S))
    (div_nonneg (mul_nonneg hw h.le) hn.le)
  have he : W*S/N * (N/S) = W := by
    rw [← mul_div_assoc, div_mul_cancel₀ _ (ne_of_gt hn), mul_div_cancel_right₀ _ (ne_of_gt h)]
  rw [add_mul, one_mul]
  exact add_le_add (min_le_left _ _) (h1.trans he.le)

theorem overlap {t x m h : ℝ} (ht : t < x) (hm : 4*x < m)
    (hl : x ≤ h) (hh : h ≤ 3*m/4) :
    t < h ∧ t < m-h := by
  constructor <;> linarith

theorem long {t m h : ℝ} (ht : 4*t < m) (hh : 3*m/4 < h) :
    m/2 < h-t := by linarith

theorem small {t x y h : ℝ} (ht : t < x) (he : 2*x < y)
    (hh : h ≤ x) : h+t < y := by linarith

theorem group_loss {b h d g f : ℝ} (h1 : b < h) (h2 : b < d)
    (hg : 0 ≤ g) (hf : 0 ≤ f) :
    d-g < h+d-b ∧ h-f < h+d-b := by
  constructor <;> linarith

end PeakSchedules
