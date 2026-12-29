import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith

/-! Eliminating the cutoff exponent in the compact Fourier estimate.
The analytic estimates giving these constraints are separate. -/
namespace FourierPruning

def Possible (t D b : ℝ) : Prop :=
  ∃ x : ℝ, 0 ≤ x ∧ b ≤ 1 - D ∧ b+x ≤ 1 ∧
    2*b + D + x*max (3-t) 0 ≤ 2 ∧ b ≤ x*(t-1)

theorem eliminate {t D b : ℝ} (ht : 1 < t) (hd : 0 ≤ D) (hb : 0 ≤ b) :
    Possible t D b ↔
      b ≤ 1-D ∧ t*b ≤ t-1 ∧ (1+t)*b ≤ (2-D)*(t-1) := by
  have hp : 0 < t-1 := by linarith
  constructor
  · rintro ⟨x,hx,h₁,h₂,h₃,h₄⟩
    refine ⟨h₁,?_,?_⟩
    · linarith [mul_le_mul_of_nonneg_right h₂ hp.le]
    · rcases le_total t 3 with h|h
      · rw [max_eq_left (sub_nonneg.mpr h)] at h₃
        linarith [mul_le_mul_of_nonneg_right h₃ hp.le,
          mul_le_mul_of_nonneg_right h₄ (sub_nonneg.mpr h)]
      · linarith [mul_le_mul_of_nonneg_right h₁ hp.le,
          mul_nonneg (sub_nonneg.mpr h) hb]
  · rintro ⟨h₁,h₂,h₃⟩
    let x := b/(t-1)
    have hx : 0 ≤ x := div_nonneg hb hp.le
    have he : x*(t-1) = b := div_mul_cancel₀ _ hp.ne'
    refine ⟨x,hx,h₁,?_,?_,he.ge⟩
    · apply le_of_mul_le_mul_right _ hp
      linarith
    · rcases le_total t 3 with h|h
      · rw [max_eq_left (sub_nonneg.mpr h)]
        apply le_of_mul_le_mul_right _ hp
        linarith [congrArg (fun z : ℝ => z*(3-t)) he]
      · rw [max_eq_right (sub_nonpos.mpr h),mul_zero]
        linarith

theorem sharp {t D : ℝ} (ht : 1 < t) (hd : 0 ≤ D) (hu : D ≤ 1) :
    Possible t D (1-D) ↔ max (1/t) ((3-t)/2) ≤ D := by
  rw [eliminate ht hd (sub_nonneg.mpr hu),max_le_iff,div_le_iff₀ (show 0<t by linarith)]
  constructor
  · rintro ⟨_,h₂,h₃⟩
    constructor <;> linarith
  · rintro ⟨h₂,h₃⟩
    exact ⟨le_rfl,by linarith,by linarith⟩

#print axioms eliminate
#print axioms sharp
end FourierPruning
