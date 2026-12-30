import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

noncomputable section
namespace ShortestLine

structure Witness where
  p : ℝ
  q : ℝ
  r : ℝ

def err (x y z : ℝ) (v : Witness) : ℝ :=
  |x*v.p+v.q| + |y*v.p+z*v.q+v.r|

def proper (v : Witness) : Prop := v.p ≠ 0 ∨ v.q ≠ 0 ∨ v.r ≠ 0

/-- A finite family admitting arbitrarily small errors contains
a witness with zero error. -/
theorem finiteExact {α : Type} (f : α → ℝ) (s : List α)
    (test : ∀ ε : ℝ, 0 < ε → ∃ v ∈ s, f v ≤ ε) :
    ∃ v ∈ s, f v ≤ 0 := by
  induction s with
  | nil =>
    obtain ⟨v,h,_⟩ := test 1 (by norm_num)
    simp at h
  | cons a t ih =>
    by_cases h : f a ≤ 0
    · exact ⟨a, by simp, h⟩
    have hpos : 0 < f a := lt_of_not_ge h
    have ht : ∀ ε : ℝ, 0 < ε → ∃ v ∈ t, f v ≤ ε := by
      intro ε hε
      have hh : 0 < min ε (f a/2) := lt_min hε (by linarith)
      obtain ⟨v,hv,he⟩ := test _ hh
      rcases List.mem_cons.mp hv with ha|hb
      · subst v
        linarith [min_le_right ε (f a/2)]
      · exact ⟨v,hb,he.trans (min_le_left _ _)⟩
    obtain ⟨v,hv,hf⟩ := ih ht
    exact ⟨v,List.mem_cons_of_mem a hv,hf⟩

/-- Columns of a lower unitriangular shear when the fastest
contracting direction contains a lattice vector. -/
theorem line {x y z : ℝ} (s : List Witness) (hne : ∀ v ∈ s, proper v)
    (test : ∀ ε : ℝ, 0 < ε → ∃ v ∈ s, err x y z v ≤ ε) :
    ∃ v ∈ s, v.p ≠ 0 ∧ x = -v.q / v.p ∧ y = -(z*v.q+v.r) / v.p := by
  obtain ⟨v,hv,he⟩ := finiteExact (err x y z) s test
  unfold err at he
  have a : x*v.p+v.q = 0 := abs_eq_zero.mp (by
    linarith [abs_nonneg (x*v.p+v.q),abs_nonneg (y*v.p+z*v.q+v.r)])
  have b : y*v.p+z*v.q+v.r = 0 := abs_eq_zero.mp (by
    linarith [abs_nonneg (x*v.p+v.q),abs_nonneg (y*v.p+z*v.q+v.r)])
  have hp : v.p ≠ 0 := by
    intro hz
    rw [hz,mul_zero,zero_add] at a
    rw [hz,a,mul_zero,mul_zero,zero_add,zero_add] at b
    rcases hne v hv with h|h|h
    · exact h hz
    · exact h a
    · exact h b
  exact ⟨v,hv,hp,(eq_div_iff hp).mpr (by linarith),(eq_div_iff hp).mpr (by linarith)⟩

theorem discrepancy : (1:ℝ) < 1+(4-1)/4 ∧ (1:ℝ)+(4-1)/4=7/4 := by
  norm_num

end ShortestLine
