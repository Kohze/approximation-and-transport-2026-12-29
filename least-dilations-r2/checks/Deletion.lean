import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-!
Quantitative vertex deletion in the cost test. H is the length and A
the endpoint slack of a pair, evaluated on vertices. For each pair
rescale both by the same positive constant so that positive H values
are at least one. C bounds the sums of A over vertices and is at least
one. M bounds the ratios at the chosen convex combination.

The proof is independent of the construction of the word polytope.
Use only the neutral pairs for the power bound or all pairs with an
exponential ratio bound for the logarithmic obstruction.
-/

namespace Dilation
noncomputable section
open Finset
variable {ι π : Type*}

inductive Gone (outside : ι → Prop) (H A : ι → π → ℝ) : ℕ → ι → Prop where
  | start {v} (h : outside v) : Gone outside H A 0 v
  | keep {n v} (h : Gone outside H A n v) : Gone outside H A (n+1) v
  | remove {n v p} (h : 0 < H v p)
      (gone : ∀ u, 0 < A u p → Gone outside H A n u) :
      Gone outside H A (n+1) v

variable [Fintype ι] {outside : ι → Prop} {H A : ι → π → ℝ}
    {w : ι → ℝ} {M C E : ℝ}

theorem round_mass
    (hw : ∀ v, 0 ≤ w v)
    (hh : ∀ v p, 0 ≤ H v p)
    (ha : ∀ v p, 0 ≤ A v p)
    (unit : ∀ v p, 0 < H v p → 1 ≤ H v p)
    (hs : ∀ p, ∑ u, A u p ≤ C)
    (hm : 1 ≤ M) (hc : 1 ≤ C) (he : 0 ≤ E)
    (budget : ∀ p, ∑ u, w u * H u p ≤ M * ∑ u, w u * A u p)
    (ext : ∀ v, outside v → w v ≤ E)
    {n : ℕ} {v : ι} (dead : Gone outside H A n v) :
    w v ≤ E * (C*M)^n := by
  have pm : 0 ≤ M := by linarith
  have pc : 0 ≤ C := by linarith
  induction dead with
  | start h => simpa using ext _ h
  | @keep n v h ih =>
      have hcm : 1 ≤ C*M := one_le_mul_of_one_le_of_one_le hc hm
      calc
        w v ≤ E * (C*M)^n := ih
        _ ≤ E * (C*M)^n * (C*M) := le_mul_of_one_le_right (by positivity) hcm
        _ = E * (C*M)^(n+1) := by rw [pow_succ, mul_assoc]
  | @remove n v p h gone ih =>
      let B := E * (C*M)^n
      have hb : 0 ≤ B := by unfold B; positivity
      have hs' : ∑ u, w u * A u p ≤ B*C := by
        calc
          _ ≤ ∑ u, B * A u p := by
            apply sum_le_sum
            intro u _
            rcases (ha u p).eq_or_lt with hz | hp
            · simp [← hz]
            · exact mul_le_mul_of_nonneg_right (ih u hp) hp.le
          _ = B * ∑ u, A u p := (mul_sum _ _ _).symm
          _ ≤ _ := mul_le_mul_of_nonneg_left (hs p) hb
      calc
        w v ≤ w v * H v p := le_mul_of_one_le_right (hw v) (unit v p h)
        _ ≤ ∑ u, w u * H u p :=
          single_le_sum (f := fun u => w u * H u p)
            (fun u _ => mul_nonneg (hw u) (hh u p)) (mem_univ v)
        _ ≤ M * ∑ u, w u * A u p := budget p
        _ ≤ M * (B*C) := mul_le_mul_of_nonneg_left hs' pm
        _ = E * (C*M)^(n+1) := by unfold B; ring

theorem deletion_bound
    (hw : ∀ v, 0 ≤ w v) (mass : ∑ u, w u = 1)
    (hh : ∀ v p, 0 ≤ H v p) (ha : ∀ v p, 0 ≤ A v p)
    (unit : ∀ v p, 0 < H v p → 1 ≤ H v p)
    (hs : ∀ p, ∑ u, A u p ≤ C)
    (hm : 1 ≤ M) (hc : 1 ≤ C) (he : 0 ≤ E)
    (budget : ∀ p, ∑ u, w u * H u p ≤ M * ∑ u, w u * A u p)
    (ext : ∀ v, outside v → w v ≤ E)
    {n : ℕ} (allGone : ∀ v, Gone outside H A n v) :
    1 ≤ (Fintype.card ι : ℝ) * (E * (C*M)^n) := by
  calc
    1 = ∑ u, w u := mass.symm
    _ ≤ ∑ _u : ι, E * (C*M)^n := by
      exact sum_le_sum fun u _ => round_mass hw hh ha unit hs hm hc he budget ext (allGone u)
    _ = _ := by simp

#print axioms round_mass
#print axioms deletion_bound
end
end Dilation
