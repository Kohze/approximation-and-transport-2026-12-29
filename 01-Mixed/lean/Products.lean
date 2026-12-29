import Mathlib.MeasureTheory.Measure.Lebesgue.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.GCongr

/-!
Finite-product arithmetic in the exact mixed approximation draft.
The index type may be infinite. A is a finite collection of coordinates.
A witness has ordinary score t minus its deficit h. Only differences of
scores are used. The existence of a number with these limiting data is
the analytic realization problem, separate from the statements below.
-/
open Finset
noncomputable section
namespace ExactMixed.Products

variable {ι : Type*} [DecidableEq ι]

def mass (b : ι → ℝ) (A : Finset ι) := ∑ p ∈ A, b p

def Cover (g : Finset ι → ℝ) (S : Finset ι) (c : ι → ℝ) : Prop :=
  (∀ p, 0 ≤ c p) ∧ mass c S ≤ 1 ∧
  ∀ T ⊆ S, g S - g T ≤ mass c (S \ T)

def Witness (g : Finset ι → ℝ) (S : Finset ι) (b : ι → ℝ) (h : ℝ) : Prop :=
  0 ≤ h ∧ h ≤ 1 ∧ (∀ p, 0 ≤ b p) ∧ (∀ T, mass b T ≤ 1) ∧
  mass b S = g S + h ∧ ∀ T, mass b T ≤ g T + h

variable {g : Finset ι → ℝ} {S : Finset ι} {b c : ι → ℝ} {h : ℝ}

/-- Comparing the active row with every smaller observation. -/
theorem restrict_witness (hw : Witness g S b h) : Cover g S b := by
  obtain ⟨_,_,hb,h1,heq,hcap⟩ := hw
  refine ⟨hb,h1 S,?_⟩
  intro T ht
  have hs : mass b (S \ T) + mass b T = mass b S := Finset.sum_sdiff ht
  linarith [hcap T]

def truncate (S : Finset ι) (c : ι → ℝ) (p : ι) : ℝ :=
  if p ∈ S then c p else 0

lemma truncate_mass (S T : Finset ι) (c : ι → ℝ) :
    mass (truncate S c) T = mass c (T ∩ S) := by
  have hf : T.filter (fun i => i ∈ S) = T ∩ S := by ext; simp
  unfold mass truncate
  rw [← Finset.sum_filter, hf]

/-- Every solution of the subset program gives a support valid on
all other observations, including sets not contained in S. -/
theorem extend_cover (h0 : g ∅ = 0) (hg : Monotone g) (hc : Cover g S c) :
    Witness g S (truncate S c) (mass c S - g S) := by
  obtain ⟨hn,h1,ht⟩ := hc
  have hgs : 0 ≤ g S := h0 ▸ hg (Finset.empty_subset S)
  have hlo := ht ∅ (Finset.empty_subset S)
  rw [h0, Finset.sdiff_empty, sub_zero] at hlo
  refine ⟨by linarith,by linarith,?_,?_,?_,?_⟩
  · intro p
    unfold truncate
    split
    · exact hn p
    · exact le_rfl
  · intro T
    rw [truncate_mass]
    exact (Finset.sum_le_sum_of_subset_of_nonneg Finset.inter_subset_right
      (fun p _ _ => hn p)).trans h1
  · rw [truncate_mass, Finset.inter_self]
    ring
  · intro T
    rw [truncate_mass]
    have hsub : T ∩ S ⊆ S := Finset.inter_subset_right
    have hs : mass c (S \ (T ∩ S)) + mass c (T ∩ S) = mass c S := Finset.sum_sdiff hsub
    have hmono : g (T ∩ S) ≤ g T := hg Finset.inter_subset_left
    linarith [ht (T ∩ S) hsub]

theorem programs_iff (h0 : g ∅ = 0) (hg : Monotone g) :
    (∀ S, ∃ c, Cover g S c) ↔ (∀ S, ∃ b h, Witness g S b h) := by
  constructor
  · intro H A
    obtain ⟨c,hc⟩ := H A
    exact ⟨_,_,extend_cover h0 hg hc⟩
  · intro H A
    obtain ⟨b,h',hw⟩ := H A
    exact ⟨b,restrict_witness hw⟩

/-- A nonzero gain at a set with all proper gains zero needs at least
that much mass separately on each coordinate of the set. -/
theorem hidden_upper (hc : Cover g S c) (hp : ∀ T ⊂ S, g T = 0) :
    (S.card:ℝ) * g S ≤ 1 := by
  have hcoord (i) (hi : i ∈ S) : g S ≤ c i := by
    have he : S \ S.erase i = {i} := by
      ext j
      by_cases hj : j = i
      · subst j
        simp [hi]
      · simp [hj]
    have hle := hc.2.2 (S.erase i) (Finset.erase_subset _ _)
    rw [hp _ (Finset.erase_ssubset hi),he,sub_zero] at hle
    simpa [mass] using hle
  calc
    _ = ∑ _i ∈ S, g S := by simp
    _ ≤ mass c S := Finset.sum_le_sum hcoord
    _ ≤ 1 := hc.2.1

theorem hidden_lower (hg : 0 ≤ g S) (hp : ∀ T ⊂ S, g T = 0)
    (hu : (S.card:ℝ) * g S ≤ 1) : Cover g S (fun _ => g S) := by
  refine ⟨fun _ => hg,by simpa [mass] using hu,?_⟩
  intro T ht
  by_cases he : S ⊆ T
  · have eq := Finset.Subset.antisymm ht he
    subst T
    simp [mass]
  · have hlt : T ⊂ S := ⟨ht,he⟩
    have hpos : 0 < (S \ T).card := Finset.card_pos.mpr
      (Finset.sdiff_nonempty.mpr he)
    have h1 : (1:ℝ) ≤ (S \ T).card := by exact_mod_cast hpos
    rw [hp _ hlt,sub_zero]
    simpa [mass] using mul_le_mul_of_nonneg_right h1 hg

/-- The same minimum-mass solution maximizes every harmonic exponent.
At theta=1 this is the Hausdorff comparison. -/
def score (θ t u C : ℝ) := (2-(2-θ)*C)/(1+t+u-C)

theorem score_decreases {θ t u B C : ℝ} (hθ : θ ≤ 1)
    (ht : 1 < t+u) (hbc : B ≤ C) (hc : C ≤ 1) :
    score θ t u C ≤ score θ t u B := by
  have hcoef : 0 ≤ (2-θ)*(1+t+u)-2 := by
    nlinarith [mul_nonneg (show 0 ≤ 1-θ by linarith) (show 0 ≤ 1+t+u by linarith)]
  unfold score
  rw [div_le_div_iff₀ (by linarith) (by linarith)]
  linarith [mul_nonneg (sub_nonneg.mpr hbc) hcoef]

#print axioms programs_iff
#print axioms hidden_upper
#print axioms hidden_lower
#print axioms score_decreases
end ExactMixed.Products
