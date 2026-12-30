import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith

noncomputable section
namespace CumulativeTracking

/-- At each step select one of two primitive increments. Only one-step
bounds in the adverse direction and interval bounds in the chosen
direction are needed. -/
theorem follow {A S L H : ℕ → ℝ} {M K : ℝ} (hM : 0 ≤ M) (h0 : S 0 = A 0)
    (step : ∀ i, S (i+1)-S i =
      if S i ≤ A i then H (i+1)-H i else L (i+1)-L i)
    (up : ∀ i, H (i+1)-H i ≤ A (i+1)-A i+M)
    (down : ∀ i, A (i+1)-A i-M ≤ L (i+1)-L i)
    (lo : ∀ i j, i ≤ j → A j-A i-K ≤ H j-H i)
    (hi : ∀ i j, i ≤ j → L j-L i ≤ A j-A i+K)
    (n : ℕ) : |S n-A n| ≤ M+K := by
  have inv : ∀ r : ℕ,
      (∃ i ≤ r, -M ≤ S i-A i ∧ S r-S i = H r-H i) ∧
      (∃ j ≤ r, S j-A j ≤ M ∧ S r-S j = L r-L j) := by
    intro r
    induction r with
    | zero =>
      constructor
      · exact ⟨0,le_rfl,by linarith,by linarith⟩
      · exact ⟨0,le_rfl,by linarith,by linarith⟩
    | succ r ih =>
      have hs := step r
      obtain ⟨⟨i,hir,hlo,he⟩,⟨j,hjr,hhi,hf⟩⟩ := ih
      by_cases h : S r ≤ A r
      · rw [ite_eq_left h] at hs
        exact ⟨⟨i,hir.trans (Nat.le_succ r),hlo,by linarith⟩,
               ⟨r+1,le_rfl,by linarith [up r],by linarith⟩⟩
      · rw [ite_eq_right h] at hs
        have h' := lt_of_not_ge h
        exact ⟨⟨r+1,le_rfl,by linarith [down r],by linarith⟩,
               ⟨j,hjr.trans (Nat.le_succ r),hhi,by linarith⟩⟩
  obtain ⟨⟨i,hin,hlo,he⟩,⟨j,hjn,hhi,hf⟩⟩ := inv n
  exact abs_le.mpr ⟨by linarith [lo i n hin],by linarith [hi j n hjn]⟩

/-- Scalar form of comparing two separated convex prefixes by using
one common time lag. Slopes are represented as reals with the stated
unit quantization implication. -/
theorem lag {p t x y X Y E h : ℝ} (hd : 2*E < h) (he : 0 ≤ E)
    (hp : X-Y ≤ h*p) (ht : h*t ≤ x-y)
    (quant : p < t → p+1 ≤ t) (hx : x ≤ X+E) (hy : Y-E ≤ y) : t ≤ p := by
  by_contra ht'
  have hu : p < t := lt_of_not_ge ht'
  have hpos : 0 ≤ h := by linarith
  linarith [mul_le_mul_of_nonneg_left (quant hu) hpos]

#print axioms follow
#print axioms lag
end CumulativeTracking
