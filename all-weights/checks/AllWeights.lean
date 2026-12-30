import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

noncomputable section
namespace AllWeights

/-- Average gain on summing over injections, multiplied by
the size B of the target set. -/
theorem injection {x k B : ℝ} (hx : 0 ≤ x)
    (hk : 1 < k) (hb : k ≤ B) :
    0 < B*x+k*(1-x)-1 := by
  linarith [mul_nonneg (sub_nonneg.mpr hb) hx]

theorem single {x B : ℝ} (hx : 0 < x) (hb : 1 < B) :
    0 < B*x+(1-x)-1 := by
  linarith [mul_pos (sub_pos.mpr hb) hx]

/-- A replacement by a precision cost can lower the
zonotope exponent only if the previous partial sum was larger. -/
theorem volume_step {v w c k l : ℝ} (hw : w ≤ c) :
    v+w+(l-(k+1))*c ≤ v+(l-k)*c := by
  linarith

theorem volume_end (v w c : ℝ) :
    min (v+w) (v+c)-v = min w c := by
  rcases le_total w c with h|h
  · rw [min_eq_left h,min_eq_left (add_le_add_right h v)]
    ring
  · rw [min_eq_right h,min_eq_right (add_le_add_right h v)]
    ring

/-- Cost allocation to the largest speeds in a single row. -/
theorem portion {s p c : ℝ} (h : p ≤ c)
    (hk : c ≤ p+s) : (p+s-c) = s-(c-p) ∧ 0 ≤ c-p ∧ c-p ≤ s := by
  exact ⟨by ring,by linarith,by linarith⟩

/-- The area under the positive part is additive when consuming
the first speed entirely. -/
theorem greedy {x y c : ℝ} (hy : 0 ≤ y) :
    max 0 (x+y-c) = max 0 (y-max 0 (c-x)) + max 0 (x-c) := by
  rcases le_total x c with h|h
  · rw [max_eq_left (sub_nonpos.mpr h),max_eq_right (sub_nonneg.mpr h)]
    rw [add_zero,show x+y-c = y-(c-x) by ring]
  · rw [max_eq_right (sub_nonneg.mpr h),max_eq_left (sub_nonpos.mpr h),
        sub_zero,max_eq_right hy,max_eq_right (by linarith : 0 ≤ x+y-c)]
    ring

end AllWeights
