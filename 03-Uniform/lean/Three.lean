import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-! Elimination of the common ordered list for k = 3, m = 0.
The inequalities use the prefix variables x and y, so the list is
(x, y-x, 1-y). Uniform inequalities have been cross-multiplied. -/

namespace FiniteTail
noncomputable section

def Common (p q s a b : ℝ) : Prop :=
  ∃ x y : ℝ, 0 ≤ x ∧ x ≤ y-x ∧ y-x ≤ 1-y ∧ a ≤ x ∧ b ≤ y ∧
    (1-p)*x ≤ p ∧ q*x+(1-q)*y ≤ q ∧ 1 ≤ s*(2-y)

theorem eliminate {p q s a b : ℝ} (hp : p ≤ 1) (hq : 0 ≤ q)
    (hq' : q ≤ 1) (hs : 0 ≤ s)
    (ha : 0 ≤ a) (hadj : 2*a ≤ b) (hcap : 3*b ≤ 2) :
    Common p q s a b ↔
      (1-p)*max a (2*b-1) ≤ p ∧
      q*max a (2*b-1)+(1-q)*b ≤ q ∧ 1 ≤ s*(2-b) := by
  constructor
  · rintro ⟨x,y,_,_,hxy,hax,hby,h1,h2,h3⟩
    have hc : max a (2*b-1) ≤ x := max_le hax (by linarith)
    exact ⟨(mul_le_mul_of_nonneg_left hc (sub_nonneg.mpr hp)).trans h1,
      (add_le_add (mul_le_mul_of_nonneg_left hc hq)
        (mul_le_mul_of_nonneg_left hby (sub_nonneg.mpr hq'))).trans h2,
      h3.trans (mul_le_mul_of_nonneg_left (by linarith) hs)⟩
  · rintro ⟨h1,h2,h3⟩
    have left := le_max_left a (2*b-1)
    have right := le_max_right a (2*b-1)
    refine ⟨max a (2*b-1), b, ha.trans left, ?_, ?_, left, le_rfl, h1,h2,h3⟩
    · rcases max_choice a (2*b-1) with h|h <;> linarith
    · linarith

theorem example_region {a b : ℝ} (ha : 0 ≤ a) (hadj : 2*a ≤ b)
    (hcap : 3*b ≤ 2) :
    Common (1/5) (2/5) (20/29) a b ↔
      a ≤ 1/4 ∧ b ≤ 11/20 ∧ 2*a+3*b ≤ 2 := by
  rw [eliminate (by norm_num) (by norm_num) (by norm_num) (by norm_num) ha hadj hcap]
  rcases max_choice a (2*b-1) with h|h <;>
    constructor <;> rintro ⟨h1,h2,h3⟩ <;>
    have h' := le_max_left a (2*b-1) <;>
    have h'' := le_max_right a (2*b-1) <;>
    exact ⟨by linarith, by linarith, by linarith⟩

#print axioms eliminate
#print axioms example_region
end
end FiniteTail
