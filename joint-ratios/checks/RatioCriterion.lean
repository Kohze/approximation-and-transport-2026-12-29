import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace RatioCriterion

variable {I C : Type*} (w : I → C → ℝ) (v : I → ℝ)

/-- The target at every row is an attained maximum. -/
def Realizes (a : C → ℝ) : Prop :=
  (∀ i c, w i c * a c ≤ v i) ∧ (∀ i, ∃ c, w i c * a c = v i)

/-- Any bound given by the coordinate minima is the largest
feasible input, whenever any exact input exists. -/
theorem largest (hw : ∀ i c, 0 < w i c) (a b : C → ℝ)
    (hb : ∀ i c, b c ≤ v i / w i c)
    (hmax : ∀ c t, (∀ i, t ≤ v i / w i c) → t ≤ b c)
    (ha : Realizes w v a) :
    (∀ c, a c ≤ b c) ∧ Realizes w v b := by
  have le : ∀ c, a c ≤ b c := by
    intro c
    apply hmax c (a c)
    intro i
    exact (le_div_iff₀ (hw i c)).mpr (by rw [mul_comm]; exact ha.1 i c)
  have ub : ∀ i c, w i c * b c ≤ v i := by
    intro i c
    rw [mul_comm]
    exact (le_div_iff₀ (hw i c)).mp (hb i c)
  refine ⟨le, ub, ?_⟩
  intro i
  obtain ⟨c, hc⟩ := ha.2 i
  refine ⟨c, le_antisymm (ub i c) ?_⟩
  rw [← hc]
  exact mul_le_mul_of_nonneg_left (le c) (hw i c).le

theorem criterion (hw : ∀ i c, 0 < w i c) (b : C → ℝ)
    (hb : ∀ i c, b c ≤ v i / w i c)
    (hmax : ∀ c t, (∀ i, t ≤ v i / w i c) → t ≤ b c) :
    (∃ a : C → ℝ, Realizes w v a) ↔ Realizes w v b := by
  constructor
  · rintro ⟨a, ha⟩
    exact (largest w v hw a b hb hmax ha).2
  · exact fun h => ⟨b,h⟩

theorem scaling (a : C → ℝ) (T : ℝ) (hT : 0 ≤ T)
    (h : Realizes w v a) :
    Realizes w (fun i => T * v i) (fun c => T * a c) := by
  constructor
  · intro i c
    rw [mul_left_comm]
    exact mul_le_mul_of_nonneg_left (h.1 i c) hT
  · intro i
    obtain ⟨c, hc⟩ := h.2 i
    exact ⟨c, by rw [mul_left_comm, hc]⟩

/-- A single prime-neighbour orbit of weights. -/
theorem prime_box {D : Type*} [DecidableEq D] (p : ℝ)
    (hp : 0 < p) (x : D → ℝ) (lo : ∀ j, 1/p ≤ x j)
    (hi : ∀ j, x j ≤ p) :
    (∃ a : D → ℝ, (∀ j, a j ≤ 1) ∧ (∃ j, a j = 1) ∧
       Realizes (fun j k => if j=k then p else 1/p) x a) ↔
       ∃ j, x j = p := by
  constructor
  · rintro ⟨a, _, ⟨j,hj⟩, h⟩
    have H := h.1 j j
    simp [hj] at H
    exact ⟨j,le_antisymm (hi j) H⟩
  · rintro ⟨j,hj⟩
    have ub (k : D) : x k / p ≤ 1 := by
      exact (div_le_iff₀ hp).mpr (by rw [one_mul]; exact hi k)
    have main (k : D) : p * (x k / p) = x k := by field_simp
    refine ⟨fun k => x k / p, ub, ⟨j, by simp [hj, hp.ne']⟩, ?_, ?_⟩
    · intro i k
      by_cases e : i = k
      · subst k
        simp [main]
      · simp only [e, ↓reduceIte]
        exact (mul_le_of_le_one_right (div_nonneg zero_le_one hp.le) (ub k)).trans (lo i)
    · intro i
      exact ⟨i, by simp [main]⟩

end RatioCriterion
