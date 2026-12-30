import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Max
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.SplitIfs

/- A discrete version of (10) of draft 34. If a substantial
deficit below a capacity cannot precede a substantial excess
over that capacity, the integral of the positive part is within
epsilon times the length of one signed prefix. -/

namespace FirstDeficit

theorem prefix_bound (S : Finset ℕ) (dt m c : ℕ → ℝ) (ε : ℝ)
    (lengths : ∀ i ∈ S, 0 ≤ dt i)
    (he : 0 ≤ ε)
    (capacity : ∀ i ∈ S, ∀ j ∈ S, i ≤ j → c i ≤ c j)
    (noRise : ∀ i ∈ S, ∀ j ∈ S, i < j →
      m i < c i - ε → m j ≤ c i + ε) :
    ∃ k : ℕ, let cost := ∑ i ∈ S, dt i * max (m i - c i) 0
             let cut := ∑ i ∈ S, dt i * (if i < k then m i - c i else 0)
             cut ≤ cost ∧ cost ≤ cut + (∑ i ∈ S, dt i) * ε := by
  let D := S.filter fun i => m i < c i - ε
  have good : ∃ k, (∀ i ∈ S, i < k → c i - ε ≤ m i) ∧
                   (∀ i ∈ S, k ≤ i → m i ≤ c i + ε) := by
    by_cases h : D.Nonempty
    · let k := D.min' h
      have hk : k ∈ D := Finset.min'_mem D h
      obtain ⟨hks, hkm⟩ := Finset.mem_filter.mp hk
      refine ⟨k,?_,?_⟩
      · intro i hi hik
        by_contra! hbad
        have hdi : i ∈ D := Finset.mem_filter.mpr ⟨hi,hbad⟩
        exact (not_le_of_gt hik) (Finset.min'_le D i hdi)
      · intro i hi hki
        rcases lt_or_eq_of_le hki with hlt | heq
        · exact le_trans (noRise k hks i hi hlt hkm)
            (add_le_add_left (capacity k hks i hi hki) _)
        · rw [← heq]
          linarith
    · refine ⟨S.sup id + 1, ?_, ?_⟩
      · intro i hi _
        by_contra! hbad
        exact h ⟨i,Finset.mem_filter.mpr ⟨hi,hbad⟩⟩
      · intro i hi hge
        have hi' : i ≤ S.sup id := Finset.le_sup (f := id) hi
        exact ((Nat.not_succ_le_self _) (le_trans hge hi')).elim
  obtain ⟨k,h1,h2⟩ := good
  refine ⟨k, ?_⟩
  dsimp only
  constructor
  · refine Finset.sum_le_sum fun i hi => mul_le_mul_of_nonneg_left ?_ (lengths i hi)
    split_ifs
    · exact le_max_left _ _
    · exact le_max_right _ _
  · rw [Finset.sum_mul, ← Finset.sum_add_distrib]
    refine Finset.sum_le_sum fun i hi => ?_
    rw [← mul_add]
    apply mul_le_mul_of_nonneg_left _ (lengths i hi)
    split_ifs with h
    · exact max_le (by linarith) (by linarith [h1 i hi h])
    · exact max_le (by linarith [h2 i hi (le_of_not_gt h)]) (by linarith)

end FirstDeficit
