import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith

/-! Scale minimization, volume cost and separation. All quantities are
real scalars. No measure theorem is asserted by this module. -/
noncomputable section
namespace CriticalGrids

def lift (a b L t G : ℝ) : ℝ := b-a*t-G+max 0 (t-L)

theorem minimum {a b L t D G H : ℝ}
    (hm : t ≤ L → G ≤ H)
    (hl : L ≤ t → G-H ≤ D*(t-L)) :
    lift a b L L H + min a (1-a-D)*|t-L| ≤ lift a b L t G := by
  unfold lift
  rw [sub_self,max_self]
  rcases le_total t L with h|h
  · rw [max_eq_left (sub_nonpos.mpr h),abs_of_nonpos (sub_nonpos.mpr h)]
    have p := mul_le_mul_of_nonneg_right (min_le_left a (1-a-D)) (sub_nonneg.mpr h)
    linarith [hm h]
  · rw [max_eq_right (sub_nonneg.mpr h),abs_of_nonneg (sub_nonneg.mpr h)]
    have p := mul_le_mul_of_nonneg_right (min_le_right a (1-a-D)) (sub_nonneg.mpr h)
    linarith [hl h]

theorem balance (s d b L H : ℝ) :
    2 * lift ((s-d)/2) b L L H = -(s*L-2*b+2*H-d*L) := by
  unfold lift
  rw [sub_self,max_self]
  linarith

/-- Each n-block has log cardinality at most A, up to rounding and
polynomial factors. Two blocks at once force an extra loss at the
earlier scale for a noncoincident pair. -/
theorem pair_cost {A B n m s e c : ℝ}
    (hA : A ≤ s*n) (hB : B ≤ s*m)
    (hs : s+c=1) (he : 2*e*m ≤ c*n) :
    A+B-n - (s-e)*m ≤ -c*n/2 := by
  linarith [congrArg (fun t : ℝ => t*n) hs]

theorem radius {s a L h d : ℝ} (pos : 0 < L)
    (hit : -h ≤ s*L-a-L*d) (cap : (s-h)*L ≤ a) :
    d ≤ h+h/L := by
  apply le_of_mul_le_mul_right _ pos
  rw [add_mul,div_mul_cancel₀ _ pos.ne']
  linarith

#print axioms minimum
#print axioms balance
#print axioms pair_cost
#print axioms radius
end CriticalGrids
