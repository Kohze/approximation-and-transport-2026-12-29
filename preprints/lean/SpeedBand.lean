import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

/- The defect of a fixed speed cutoff in the finite sum version of
   the profile argument. A grid can be split at every speed boundary. -/
namespace SpeedBand
noncomputable section

def loss (mass cap : ℝ) : ℝ := max (mass - cap) 0

def linear (before : Prop) [Decidable before] (mass cap : ℝ) : ℝ :=
  if before then mass - cap else 0

def defect (before : Prop) [Decidable before] (mass cap : ℝ) : ℝ :=
  if before then loss cap mass else loss mass cap

theorem point (b : Prop) [Decidable b] (m c : ℝ) :
    loss m c = linear b m c + defect b m c := by
  by_cases hb : b
  · simp only [linear, defect, loss, hb, ↓reduceIte]
    rcases le_total m c with h|h
    · rw [max_eq_right (sub_nonpos.mpr h), max_eq_left (sub_nonneg.mpr h)]
      linarith
    · rw [max_eq_left (sub_nonneg.mpr h), max_eq_right (sub_nonpos.mpr h)]
      linarith
  · simp [linear, defect,hb]

theorem band (b : Prop) [Decidable b] {m c a z e : ℝ}
    (he : 0 ≤ e) (lo : a - e ≤ m) (hi : m ≤ z + e)
    (left : b → c ≤ a) (right : ¬b → z ≤ c) :
    0 ≤ defect b m c ∧ defect b m c ≤ e := by
  by_cases hb : b
  · rw [defect, show (if b then loss c m else loss m c) = loss c m by simp [hb], loss]
    exact ⟨le_max_right _ _,max_le (by linarith [left hb]) he⟩
  · rw [defect, show (if b then loss c m else loss m c) = loss m c by simp [hb], loss]
    exact ⟨le_max_right _ _,max_le (by linarith [right hb]) he⟩

variable {ι : Type*}

theorem finite_gap (S : Finset ι) (dt m c err : ι → ℝ)
    (B : ι → Prop) [DecidablePred B] (a z : ℝ)
    (hdt : ∀ i ∈ S, 0 ≤ dt i)
    (he : ∀ i ∈ S, 0 ≤ err i)
    (hlo : ∀ i ∈ S, a - err i ≤ m i)
    (hhi : ∀ i ∈ S, m i ≤ z + err i)
    (before : ∀ i ∈ S, B i → c i ≤ a)
    (after : ∀ i ∈ S, ¬B i → z ≤ c i) :
    let cost := ∑ i ∈ S, dt i * loss (m i) (c i)
    let cut := ∑ i ∈ S, dt i * linear (B i) (m i) (c i)
    cut ≤ cost ∧ cost ≤ cut + ∑ i ∈ S, dt i * err i := by
  dsimp only
  constructor
  · refine Finset.sum_le_sum fun i hi => mul_le_mul_of_nonneg_left ?_ (hdt i hi)
    have h := band (B i) (he i hi) (hlo i hi) (hhi i hi) (before i hi) (after i hi)
    rw [point (B i)]
    exact le_add_of_nonneg_right h.1
  · rw [← Finset.sum_add_distrib]
    refine Finset.sum_le_sum fun i hi => ?_
    have h := band (B i) (he i hi) (hlo i hi) (hhi i hi) (before i hi) (after i hi)
    rw [← mul_add, point (B i)]
    exact mul_le_mul_of_nonneg_left (add_le_add_right h.2 _) (hdt i hi)

end
end SpeedBand
