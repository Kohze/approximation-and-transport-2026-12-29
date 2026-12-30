import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith

/-! A coordinate changes from d to one of the two ends of [0,L].
The two gains add up to twice the distance to the clipped coordinate. -/
noncomputable section
namespace CriticalDirections

def gain (v d e : ℝ) : ℝ := |e-d| + |v-d| - |v-e|

theorem gain_nonneg (v d e : ℝ) : 0 ≤ gain v d e := by
  have ha := abs_sub_le v d e
  rw [abs_sub_comm d e] at ha
  unfold gain
  linarith

theorem clip {v d L : ℝ} (hv : 0 ≤ v) (hd : 0 ≤ d) (he : d ≤ L) :
    gain v d L + gain v d 0 = 2 * |min v L - d| := by
  unfold gain
  rw [zero_sub, abs_neg, abs_of_nonneg hd, sub_zero, abs_of_nonneg hv,
      abs_of_nonneg (sub_nonneg.mpr he)]
  rcases le_total v L with h|h
  · rw [min_eq_left h, abs_of_nonpos (sub_nonpos.mpr h)]
    linarith
  · rw [min_eq_right h, abs_of_nonneg (sub_nonneg.mpr h),
        abs_of_nonneg (sub_nonneg.mpr he), abs_of_nonneg (sub_nonneg.mpr (he.trans h))]
    linarith

/-- S is a normalized score at the target, err the displacement cost
to a test point, b an upper bound on the two comparison scores. -/
theorem squeeze {v w d L S b err : ℝ} (hv : 0 ≤ v) (hw : 0 ≤ w)
    (hd : 0 ≤ d) (he : d ≤ L)
    (up : S - err + gain v d L + gain w (L-d) L ≤ b)
    (down : S - err + gain v d 0 + gain w (L-d) 0 ≤ b) :
    S + |min v L - d| + |min w L - (L-d)| ≤ b + err := by
  have h₁ := clip hv hd he
  have h₂ := clip hw (sub_nonneg.mpr he) (show L-d ≤ L by linarith)
  linarith

/-- Distance to a one-dimensional fibre at a critical direction. -/
theorem defect (a b x : ℝ) :
    |a-x|+|b-x|-|a-b| =
    2 * max 0 (max (min a b - x) (x - max a b)) := by
  rcases le_total a b with h|h
  · rw [min_eq_left h,max_eq_right h,abs_of_nonpos (sub_nonpos.mpr h)]
    rcases le_total x a with l|l
    · rw [abs_of_nonneg (sub_nonneg.mpr l),abs_of_nonneg (sub_nonneg.mpr (l.trans h)),
          max_eq_left (show x-b ≤ a-x by linarith),max_eq_right (sub_nonneg.mpr l)]
      linarith
    · rcases le_total x b with k|k
      · rw [abs_of_nonpos (sub_nonpos.mpr l),abs_of_nonneg (sub_nonneg.mpr k),
            max_eq_left (max_le (sub_nonpos.mpr l) (sub_nonpos.mpr k))]
        linarith
      · rw [abs_of_nonpos (sub_nonpos.mpr l),abs_of_nonpos (sub_nonpos.mpr k),
            max_eq_right (show a-x ≤ x-b by linarith),max_eq_right (sub_nonneg.mpr k)]
        linarith
  · rw [min_eq_right h,max_eq_left h,abs_of_nonneg (sub_nonneg.mpr h)]
    rcases le_total x b with l|l
    · rw [abs_of_nonneg (sub_nonneg.mpr (l.trans h)),abs_of_nonneg (sub_nonneg.mpr l),
          max_eq_left (show x-a ≤ b-x by linarith),max_eq_right (sub_nonneg.mpr l)]
      linarith
    · rcases le_total x a with k|k
      · rw [abs_of_nonneg (sub_nonneg.mpr k),abs_of_nonpos (sub_nonpos.mpr l),
            max_eq_left (max_le (sub_nonpos.mpr l) (sub_nonpos.mpr k))]
        linarith
      · rw [abs_of_nonpos (sub_nonpos.mpr k),abs_of_nonpos (sub_nonpos.mpr l),
            max_eq_right (show b-x ≤ x-a by linarith),max_eq_right (sub_nonneg.mpr k)]
        linarith
#print axioms clip
#print axioms squeeze
#print axioms defect
end CriticalDirections
