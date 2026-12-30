import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith

/-! Local cost at a wide coordinate in draft 16.
The singleton fibre at an endpoint may extend past the cube. -/
noncomputable section
namespace FlatCoordinate

theorem plateau {a b t : ℝ} (hab : a ≤ b) :
    |t-a| + |t-b| = (b-a) + 2 * max 0 (max (a-t) (t-b)) := by
  rcases le_total t a with h|h
  · rw [abs_of_nonpos (sub_nonpos.mpr h), abs_of_nonpos (sub_nonpos.mpr (h.trans hab)),
        max_eq_left (show t-b ≤ a-t by linarith), max_eq_right (sub_nonneg.mpr h)]
    linarith
  · rcases le_total t b with k|k
    · rw [abs_of_nonneg (sub_nonneg.mpr h),abs_of_nonpos (sub_nonpos.mpr k),
          max_eq_left (max_le (sub_nonpos.mpr h) (sub_nonpos.mpr k))]
      linarith
    · rw [abs_of_nonneg (sub_nonneg.mpr h),abs_of_nonneg (sub_nonneg.mpr k),
          max_eq_right (show a-t ≤ t-b by linarith),max_eq_right (sub_nonneg.mpr k)]
      linarith

theorem singleton {a b x y r L : ℝ} (ha : 0 ≤ a) (hab : a ≤ b) (hb : b ≤ L)
    (hf : (x = r ∧ y = L-r) ∨ (r = 0 ∧ x = 0 ∧ L ≤ y) ∨ (r = L ∧ L ≤ x ∧ y = 0)) :
    |x-a| + |y-(L-b)| - |x+y-L| = (b-a) + 2 * max 0 (max (a-r) (r-b)) := by
  rw [← plateau hab]
  rcases hf with ⟨hx,hy⟩|⟨hr,hx,hy⟩|⟨hr,hx,hy⟩
  · rw [hx,hy,show L-r-(L-b) = -(r-b) by linarith,abs_neg,
        show r+(L-r)-L = 0 by linarith,abs_zero,sub_zero]
  · rw [hr,hx,abs_of_nonneg (show 0 ≤ y-(L-b) by linarith),
        abs_of_nonneg (show 0 ≤ 0+y-L by linarith),
        abs_of_nonpos (show 0-b ≤ 0 by linarith)]
    linarith
  · rw [hr,hy,abs_of_nonneg (show 0 ≤ x-a by linarith),
        abs_of_nonpos (show 0-(L-b) ≤ 0 by linarith),
        abs_of_nonneg (show 0 ≤ x+0-L by linarith),
        abs_of_nonneg (show 0 ≤ L-a by linarith),
        abs_of_nonneg (sub_nonneg.mpr hb)]
    linarith

#print axioms plateau
#print axioms singleton
end FlatCoordinate
