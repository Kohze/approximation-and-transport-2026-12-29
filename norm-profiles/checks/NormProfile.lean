import Mathlib.Algebra.Order.Field.Basic

namespace NormProfile

variable {α β K : Type} [Field K] [LinearOrder K] [IsStrictOrderedRing K]

def Compatible (v : α → K) (w : β → K) (p : α → β → K) : Prop :=
  ∀ i j, v i ≤ w j * p i j

theorem residual (v : α → K) (w : β → K) (p : α → β → K)
    (hp : ∀ i j, 0 < p i j) :
    Compatible v w p ↔ ∀ i j, v i / p i j ≤ w j := by
  constructor
  · intro h i j
    exact (div_le_iff₀ (hp i j)).mpr (h i j)
  · intro h i j
    exact (div_le_iff₀ (hp i j)).mp (h i j)

theorem recovery (v : α → K) (a w : β → K) (p : α → β → K)
    (hp : ∀ i j, 0 < p i j)
    (hw : Compatible v w p) (hmin : ∀ j, w j ≤ a j)
    (touch : ∀ i, ∃ j, v i = a j * p i j) :
    ∀ i, ∃ j, v i = w j * p i j := by
  intro i
  obtain ⟨j, h⟩ := touch i
  refine ⟨j, le_antisymm (hw i j) ?_⟩
  rw [h]
  exact mul_le_mul_of_nonneg_right (hmin j) (hp i j).le

theorem least (v : α → K) (w a : β → K) (p : α → β → K)
    (hp : ∀ i j, 0 < p i j)
    (ha : Compatible v a p) (touch : ∀ j, ∃ i, w j = v i / p i j) :
    ∀ j, w j ≤ a j := by
  intro j
  obtain ⟨i, h⟩ := touch j
  rw [h]
  exact (residual v a p hp).mp ha i j

end NormProfile
