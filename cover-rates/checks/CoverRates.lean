import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

noncomputable section
namespace CoverRates

/-- History cost after appending a level m to a line ending at n. -/
theorem telescope (s n m : ℝ) :
    (n-s)/2 + (m/2-n) = (m-(s+n))/2 := by ring

/-- Few preceding scales force exponential growth of the total. -/
theorem fast {s n r : ℝ} (h : s*(r-1) < n) :
    r*s < s+n := by linarith

theorem small_tail {a : ℝ} (h : a < 1/64) :
    11/64 - 3/16 + a < 0 := by linarith

theorem inverse {a : ℝ} (h : a < 1/64) :
    5/32 < 11/64 - a := by linarith

theorem count_balance {d v : ℝ} (hd : 0 ≤ d)
    (hv : 0 < v) :
    (d+v) * min 1 (d/v) ≤ 2*d := by
  rcases le_total d v with h | h
  · have h1 := mul_le_mul_of_nonneg_left (min_le_right (1:ℝ) (d/v))
        (add_nonneg hd hv.le)
    have h2 := mul_le_mul_of_nonneg_right (show d+v ≤ 2*v by linarith)
        (div_nonneg hd hv.le)
    have h3 : 2*v*(d/v) = 2*d := by
      rw [mul_assoc, mul_div_cancel₀ _ (ne_of_gt hv)]
    exact h1.trans (h2.trans h3.le)
  · have h1 := mul_le_mul_of_nonneg_left (min_le_left (1:ℝ) (d/v))
        (add_nonneg hd hv.le)
    linarith

end CoverRates
