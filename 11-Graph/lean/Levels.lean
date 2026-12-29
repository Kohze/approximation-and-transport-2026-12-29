import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith

/-! Discrete rules for the finite graph of logarithmic levels.
Coordinates can have temporary labels. At equality they can be exchanged.
A deficit increases when the corresponding physical value decreases. -/
namespace LevelGraph

variable {ι : Type} [DecidableEq ι]

def clip (H : ℕ) (x : ι → ℕ) : ι → ℕ := fun i => min H (x i)

def shift (x : ι → ℕ) (j : ι) : ℕ := if x j = 0 then 1 else 0

def step (x : ι → ℕ) (j : ι) : ι → ℕ :=
  fun i => if i = j then x i - 1 else x i + shift x j

omit [DecidableEq ι] in
theorem clip_shift {H : ℕ} (h : 0 < H) (x : ι → ℕ) (j : ι) :
    shift (clip H x) j = shift x j := by
  unfold shift clip
  split <;> split <;> omega

theorem visible {H : ℕ} (h : 0 < H) {x : ι → ℕ} {j : ι} (hv : x j ≤ H) :
    clip H (step x j) = clip H (step (clip H x) j) := by
  funext i
  by_cases he : i = j
  · subst i
    simp [step, clip, min_eq_right hv]
  · simp only [clip,step,ite_eq_right he]
    rw [clip_shift h]
    omega

theorem invisible {H : ℕ} {x : ι → ℕ} {j : ι} (hi : H < x j) :
    clip H (step x j) = clip H x ∧ H ≤ step x j j := by
  have hh : shift x j = 0 := by unfold shift; split <;> omega
  constructor
  · funext i
    by_cases he : i = j
    · subst i
      simp only [clip, step, ite_true]
      omega
    · simp [clip,step,he,hh]
  · simp only [step, ite_true]
    omega

omit [DecidableEq ι] in
theorem keep_guard {g H : ℕ} (hg : g < H) {x : ι → ℕ} {j : ι}
    (legal : g ≤ x j) : g ≤ clip H x j := by unfold clip; omega

theorem arrive {H : ℕ} (h : 0 < H) {x : ι → ℕ} {j : ι}
    (hv : x j ≤ H) :
    step x j j < H ∧ step x j j = step (clip H x) j j := by
  simp only [step, ite_true, clip]
  omega

/-- A visible departure from the bottom class allows resetting all its
members. Otherwise no value needs to change. -/
def prepare (H : ℕ) (x : ι → ℕ) (j : ι) : ι → ℕ :=
  if clip H x j = H then clip H x else x

theorem lift {H g : ℕ} (h : 0 < H) {x : ι → ℕ} {j : ι}
    (legal : g ≤ clip H x j) :
    let y := prepare H x j
    g ≤ y j ∧ y j ≤ H ∧ clip H y = clip H x ∧
    clip H (step y j) = clip H (step (clip H x) j) ∧
    step y j j = step (clip H x) j j ∧ step y j j < H := by
  have hy : prepare H x j j = clip H x j := by
    unfold prepare
    split
    · rfl
    · simp only [clip] at *
      omega
  have hc : clip H (prepare H x j) = clip H x := by
    funext i
    unfold prepare
    split
    · unfold clip
      omega
    · rfl
  have hv : prepare H x j j ≤ H := by rw [hy]; unfold clip; omega
  have hs := visible h hv
  have ha := arrive h hv
  rw [hc] at hs ha
  exact ⟨hy.symm ▸ legal, hv, hc, hs, ha.2, ha.1⟩

/-- A change at fixed maximum strictly decreases a bounded potential
on the clipped list. A sum of deficits is represented by the sum of
the changed deficit and all unchanged terms. -/
theorem descending {H j rest : ℕ} (hj : 0 < j) (h : j ≤ H) :
    min H (j-1) + rest < min H j + rest := by omega

#print axioms visible
#print axioms invisible
#print axioms lift
#print axioms descending
end LevelGraph
