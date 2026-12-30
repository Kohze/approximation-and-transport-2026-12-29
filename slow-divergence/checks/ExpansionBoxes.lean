import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

noncomputable section
namespace ExpansionBoxes

/-- Root speeds add along the matrix multiplication chain.
The logarithmic widths use the larger of the ordinary and
current expansion exponents before enlargement at the child. -/
theorem chain {l r u t s : ℝ} (hr : 0 ≤ r) (hs : 0 ≤ s) (ht : s ≤ t)
    {A B : ℝ} (hA : r*t ≤ A) (hB : max l (u*s) ≤ B) :
    max l ((r+u)*s) ≤ A+B := by
  obtain ⟨hb,hbs⟩ := max_le_iff.mp hB
  exact max_le (by linarith [mul_nonneg hr (hs.trans ht)])
    (by linarith [mul_le_mul_of_nonneg_left ht hr])

theorem clip {l z s t : ℝ} (hz : 0 ≤ z) (ht : s ≤ t) :
    z*t - min (max l (z*s)) (z*t) = max 0 (z*t-l)-max 0 (z*s-l) := by
  have h := mul_le_mul_of_nonneg_left ht hz
  rcases le_total (z*t) l with h1|h1
  · rw [max_eq_left (h.trans h1), min_eq_right h1,
        max_eq_left (sub_nonpos.mpr h1),max_eq_left (sub_nonpos.mpr (h.trans h1))]
    ring
  · rcases le_total (z*s) l with h2|h2
    · rw [max_eq_left h2,min_eq_left h1,max_eq_right (sub_nonneg.mpr h1),
        max_eq_left (sub_nonpos.mpr h2)]
      ring
    · rw [max_eq_right h2,min_eq_left h,max_eq_right (sub_nonneg.mpr h1),
        max_eq_right (sub_nonneg.mpr h2)]
      ring

/-- The extra high-row constraint improves the exponent of the
ordinary width by at least the speed times the length of the step
once that root is resolved. -/
theorem saving {z a t s L h : ℝ} (ht : s ≤ t) (hz : 0 ≤ z)
    (resolved : L ≤ z*s) :
    h*t-a*s-min (max L (z*s)) (z*t) =
      h*(t-s)+(h-a-z)*s := by
  rw [max_eq_right resolved,min_eq_left (mul_le_mul_of_nonneg_left ht hz)]
  ring

theorem bridge {p a c x y r : ℝ}
    (h : p = -r+c*x) (hx : x*(c-a)=r+y)
    (ha : a*r+c*y < 0) (hac : a<c) :
    p < 0 := by
  have ht : p*(c-a)<0 := by
    rw [h]
    have he : c*(x*(c-a))=c*(r+y) := congrArg (fun z : ℝ => c*z) hx
    linarith
  by_contra hn
  exact (not_lt.mpr (mul_nonneg (le_of_not_gt hn) (sub_nonneg.mpr hac.le))) ht

end ExpansionBoxes
