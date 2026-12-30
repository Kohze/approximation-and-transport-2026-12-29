import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

/-! Levelling inside a block. All bounds are independent of its size.
This file certifies the discrete order and sum assertions only. -/
namespace TemplateRepair
noncomputable section

def fill (a t z : ℝ) : ℝ := min (a + t) (max a z)

theorem fill_bounds {a t z : ℝ} (ht : 0 ≤ t) :
    a ≤ fill a t z ∧ fill a t z ≤ a+t :=
  ⟨le_min (by linarith) (le_max_left _ _), min_le_left _ _⟩

theorem ordered {a b t z : ℝ} (h : a ≤ b) :
    fill a t z ≤ fill b t z :=
  min_le_min (add_le_add_left h _) (max_le_max h le_rfl)

theorem below_level {a t z : ℝ} (h : fill a t z < z) :
    fill a t z = a+t := by
  unfold fill at *
  rcases le_total (a+t) (max a z) with hab|hab
  · exact min_eq_left hab
  · rw [min_eq_right hab] at h
    exact absurd (le_max_right a z) (not_le_of_gt h)

theorem above_level {a t z : ℝ} (ht : 0 ≤ t) (h : z < fill a t z) :
    fill a t z = a := by
  have hh : z < max a z := lt_of_lt_of_le h (min_le_right _ _)
  have ha : z ≤ a := by
    rcases le_total z a with ha|ha
    · exact ha
    · rw [max_eq_right ha] at hh
      exact False.elim (lt_irrefl _ hh)
  unfold fill
  rw [max_eq_left ha, min_eq_right (by linarith : a ≤ a+t)]

/-- A strict cut has all sites below it saturated or all above it stationary. -/
theorem strict_cut {k : ℕ} (a : Fin k → ℝ) (ha : Monotone a)
    {t z : ℝ} (ht : 0 ≤ t) (i j : Fin k)
    (h : fill (a i) t z < fill (a j) t z) :
    (∀ r ≤ i, fill (a r) t z = a r + t) ∨
    (∀ r ≥ j, fill (a r) t z = a r) := by
  rcases lt_or_ge (fill (a i) t z) z with hi|hi
  · left
    intro r hr
    exact below_level (lt_of_le_of_lt (ordered (ha hr)) hi)
  · right
    intro r hr
    exact above_level ht (lt_of_lt_of_le (lt_of_le_of_lt hi h) (ordered (ha hr)))

/-- The clamped row is inside the range of every feasible comparison row
of the same sum, so simultaneous repairs in adjacent blocks cannot cross. -/
theorem inward {k : ℕ} (a u : Fin k → ℝ) {t z lo hi : ℝ} (_ht : 0 ≤ t)
    (hu : ∀ i, a i ≤ u i ∧ u i ≤ a i+t)
    (hb : ∀ i, lo ≤ u i ∧ u i ≤ hi)
    (hs : ∑ i, fill (a i) t z = ∑ i, u i) :
    ∀ i, lo ≤ fill (a i) t z ∧ fill (a i) t z ≤ hi := by
  intro i
  constructor
  · by_contra! h
    have hz : z < lo := by
      by_contra! h'
      apply (not_le_of_gt h)
      exact le_min ((hb i).1.trans (hu i).2) (h'.trans (le_max_right _ _))
    have less : ∑ j, fill (a j) t z < ∑ j, u j := by
      apply Finset.sum_lt_sum
      · intro j _
        exact (min_le_right _ _).trans (max_le (hu j).1 (hz.le.trans (hb j).1))
      · exact ⟨i, Finset.mem_univ _, h.trans_le (hb i).1⟩
    exact (ne_of_lt less) hs
  · by_contra! h
    have hz : hi < z := by
      by_contra! h'
      apply (not_le_of_gt h)
      exact (min_le_right _ _).trans (max_le ((hu i).1.trans (hb i).2) h')
    have less : ∑ j, u j < ∑ j, fill (a j) t z := by
      apply Finset.sum_lt_sum
      · intro j _
        exact le_min (hu j).2 (((hb j).2.trans hz.le).trans (le_max_right _ _))
      · exact ⟨i, Finset.mem_univ _, (hb i).2.trans_lt h⟩
    exact (ne_of_lt less) hs.symm

#print axioms strict_cut
#print axioms inward
end
end TemplateRepair
