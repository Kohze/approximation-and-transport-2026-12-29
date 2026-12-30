import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Max
import Mathlib.Tactic.NormNum

/- The common-time extraction used in the variable-duration
   gluing arguments of 56, 59, and 60. The weights may depend
   on the entire history. The hypotheses do not assume equal
   branching numbers or identical transition distributions. -/

namespace VariableCoding

variable {α : Type*} [DecidableEq α]

theorem total (nodes : ℕ → Finset α) (nexts : α → Finset α) (w : α → ℝ)
    (start : 1 ≤ ∑ v ∈ nodes 0, w v)
    (level : ∀ i, nodes (i+1) = (nodes i).biUnion nexts)
    (uniqueParent : ∀ i, Set.PairwiseDisjoint (↑(nodes i)) nexts)
    (gain : ∀ i, ∀ v ∈ nodes i, 2*w v ≤ ∑ u ∈ nexts v, w u)
    (k : ℕ) :
    (2:ℝ)^k ≤ ∑ v ∈ nodes k, w v := by
  induction k with
  | zero => simpa using start
  | succ k ih =>
    rw [level k, Finset.sum_biUnion (uniqueParent k), pow_succ, mul_comm]
    apply le_trans (mul_le_mul_of_nonneg_left ih (show (0:ℝ) ≤ 2 by norm_num))
    rw [Finset.mul_sum]
    exact Finset.sum_le_sum (gain k)

omit [DecidableEq α] in
theorem duration_bin (S : Finset α) (w : α → ℝ) (time : α → ℕ)
    (M : ℕ) (bounded : ∀ v ∈ S, time v ≤ M) :
    ∃ t ≤ M, (∑ v ∈ S, w v) ≤
      ((M:ℝ)+1) * (∑ v ∈ S with time v = t, w v) := by
  let R := Finset.range (M+1)
  have f : ∀ v ∈ S, time v ∈ R := by
    intro v hv
    exact Finset.mem_range.mpr (Nat.lt_succ_of_le (bounded v hv))
  have ne : R.Nonempty := ⟨0, Finset.mem_range.mpr (Nat.succ_pos _)⟩
  let weight (i : ℕ) := ∑ v ∈ S with time v = i, w v
  obtain ⟨t, ht, max_t⟩ := Finset.exists_max_image R weight ne
  refine ⟨t, Nat.le_of_lt_succ (Finset.mem_range.mp ht), ?_⟩
  calc
    (∑ v ∈ S, w v) = ∑ i ∈ R, weight i :=
      (Finset.sum_fiberwise_of_maps_to f w).symm
    _ ≤ ∑ _i ∈ R, weight t := Finset.sum_le_sum max_t
    _ = _ := by simp [R,weight]

theorem extraction (nodes : ℕ → Finset α) (nexts : α → Finset α)
    (w : α → ℝ) (time : α → ℕ) (B : ℕ)
    (start : 1 ≤ ∑ v ∈ nodes 0, w v)
    (level : ∀ i, nodes (i+1) = (nodes i).biUnion nexts)
    (uniqueParent : ∀ i, Set.PairwiseDisjoint (↑(nodes i)) nexts)
    (gain : ∀ i, ∀ v ∈ nodes i, 2*w v ≤ ∑ u ∈ nexts v, w u)
    (k : ℕ) (bounded : ∀ v ∈ nodes k, time v ≤ k*B) :
    ∃ t ≤ k*B, (2:ℝ)^k ≤
      (((k*B:ℕ):ℝ)+1) * (∑ v ∈ nodes k with time v = t, w v) := by
  obtain ⟨t, ht, h⟩ := duration_bin (nodes k) w time _ bounded
  exact ⟨t,ht,(total nodes nexts w start level uniqueParent gain k).trans h⟩

end VariableCoding
