import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

noncomputable section
namespace Occupation

/-- A bad average on a compactly initiated block has small
probability. The height term is controlled separately. -/
theorem weighted_bad {A D r h e p : ℝ} (hd : 0 ≤ D)
    (hh : 0 ≤ h) (he : e ≤ r) (hp : p ≤ r)
    (hA : A ≤ e*h+r*D+p*D) (hr : 0 ≤ r) :
    A ≤ 2*r*(h+D) := by
  linarith [mul_le_mul_of_nonneg_right he hh,
    mul_le_mul_of_nonneg_right hp hd,mul_nonneg hr hh]

/-- Every block starts either at a compact point, or on an
escaping stretch, apart from an exceptional portion. -/
theorem exceptional {p k l a e : ℝ}
    (hk : 1-p-a ≤ k) (hl : p-e ≤ l) :
    (1-k-l ≤ a+e) ∧ (l ≤ p+a → -a ≤ p-l) := by
  constructor
  · linarith
  · intro h
    linarith

/-- Triangle budget for the discrepancy of a bounded test. -/
theorem bad_time {err bad u : ℝ} (h : 16*u ≤ err)
    (budget : err ≤ 2*u+2*bad+4*u+2*u) :
    4*u ≤ bad := by linarith

/-- If the short-block cost dominates the schedule entropy
and both escape errors, a positive gap remains. -/
theorem gap {p l U f r b : ℝ}
    (hl : p-U ≤ l) (he : f ≤ U) (hr : 4*U ≤ r*b) :
    -l+f-r*b ≤ -p-2*U := by linarith

/-- The measured time agrees up to the loss at the ends. -/
theorem central {L a b t c : ℝ}
    (ha : c ≤ a) (hb : c ≤ b) (hc : 0 ≤ c)
    (ht : 0 ≤ t) (hL : t ≤ L) :
    c*min t (L-t) ≤ min (a*t) (b*(L-t)) := by
  apply le_min
  · exact (mul_le_mul_of_nonneg_left (min_le_left _ _) hc).trans
      (mul_le_mul_of_nonneg_right ha ht)
  · exact (mul_le_mul_of_nonneg_left (min_le_right _ _) hc).trans
      (mul_le_mul_of_nonneg_right hb (sub_nonneg.mpr hL))

end Occupation
