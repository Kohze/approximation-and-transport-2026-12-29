import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith

/-! Pairwise contraction bonus for ordered height intervals. -/
namespace JointRise

def gain (rightUpper leftLower : ℝ) : ℝ := max (leftLower - rightUpper) 0

/-- Subdivision can only lose bonus, and its loss is controlled by
the intermediate separation. -/
theorem subdivision {a₂ m₁ m₂ b₁ : ℝ}
    (h₁ : m₁ ≤ b₁) (h₂ : a₂ ≤ m₂) (ho : m₁ ≤ m₂) :
    0 ≤ gain a₂ b₁ - gain a₂ m₁ - gain m₂ b₁ ∧
    gain a₂ b₁ - gain a₂ m₁ - gain m₂ b₁ ≤ m₂-m₁ := by
  unfold gain
  rcases le_total 0 (b₁-a₂) with hb|hb
  · rw [max_eq_left hb]
    have t : m₁-a₂ ≤ max (m₁-a₂) 0 := le_max_left _ _
    have s : b₁-m₂ ≤ max (b₁-m₂) 0 := le_max_left _ _
    constructor
    · rcases le_total 0 (m₁-a₂) with ha|ha
      · rw [max_eq_left ha]
        rcases le_total 0 (b₁-m₂) with hc|hc
        · rw [max_eq_left hc]; linarith
        · rw [max_eq_right hc]; linarith
      · rw [max_eq_right ha]
        rcases le_total 0 (b₁-m₂) with hc|hc
        · rw [max_eq_left hc]; linarith
        · rw [max_eq_right hc]; linarith
    · linarith
  · have u : m₁-a₂ ≤ 0 := by linarith
    have v : b₁-m₂ ≤ 0 := by linarith
    rw [max_eq_right hb, max_eq_right u, max_eq_right v]
    constructor <;> linarith

theorem stability {u v x y e : ℝ}
    (hu : |u-x| ≤ e) (hv : |v-y| ≤ e) :
    |gain u v - gain x y| ≤ 2*e := by
  obtain ⟨hl,hr⟩ := abs_le.mp hu
  obtain ⟨jl,jr⟩ := abs_le.mp hv
  unfold gain
  have t := le_max_left (v-u) 0
  have s := le_max_left (y-x) 0
  have t' := le_max_right (v-u) 0
  have s' := le_max_right (y-x) 0
  apply abs_le.mpr
  constructor
  · rcases le_total 0 (y-x) with h|h
    · rw [max_eq_left h]; linarith
    · rw [max_eq_right h]; linarith
  · rcases le_total 0 (v-u) with h|h
    · rw [max_eq_left h]; linarith
    · rw [max_eq_right h]; linarith

/-- The clamped sweep spends exactly the intersection of the height
intervals in a joint rise. -/
theorem overlap {a₁ a₂ b₁ b₂ : ℝ} (ha : a₁ ≤ a₂) (hb : b₁ ≤ b₂) :
    max (min b₁ b₂ - max a₁ a₂) 0 = gain a₂ b₁ := by
  rw [min_eq_left hb, max_eq_right ha]
  rfl

theorem cap {a₁ a₂ b₁ b₂ : ℝ} (h : a₁ ≤ b₁) (k : a₂ ≤ b₂)
    (ha : a₁ ≤ a₂) (hb : b₁ ≤ b₂) :
    gain a₂ b₁ ≤ min (b₁-a₁) (b₂-a₂) := by
  unfold gain
  exact max_le (le_min (by linarith) (by linarith))
    (le_min (by linarith) (by linarith))

#print axioms subdivision
#print axioms stability
#print axioms overlap
#print axioms cap
end JointRise
