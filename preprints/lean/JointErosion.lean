import Mathlib.MeasureTheory.Measure.Prod
import Mathlib.MeasureTheory.Integral.Lebesgue.Basic

/- A compact-target product estimate for Lemma 3(1) of draft 60.
   The measures on the left can be pushforwards of the parameter
   measures after flowing. This covers arbitrary joint compact sets.
   No independence of target coordinates is assumed. -/

open MeasureTheory Set
open scoped ENNReal

namespace JointErosion

variable {X Y I J : Type*}

def trim (a : I → X → X) (s : Set X) : Set X :=
  s ∩ ⋂ i, (a i) ⁻¹' s

theorem mem_trim {a : I → X → X} {s : Set X} {x : X} :
    x ∈ trim a s ↔ x ∈ s ∧ ∀ i, a i x ∈ s := by
  simp [trim]

def first (a : I → X → X) (i : I) (z : X × Y) := (a i z.1, z.2)
def second (b : J → Y → Y) (j : J) (z : X × Y) := (z.1, b j z.2)

theorem slice_first (s : Set (X × Y)) (y : Y) (a : I → X → X) :
    (fun x => (x,y)) ⁻¹' trim (first a) s =
    trim a ((fun x => (x,y)) ⁻¹' s) := by
  ext x
  simp [mem_trim, first]

theorem slice_second (s : Set (X × Y)) (x : X) (b : J → Y → Y) :
    Prod.mk x ⁻¹' trim (second b) s =
    trim b (Prod.mk x ⁻¹' s) := by
  ext y
  simp [mem_trim, second]

def paired (a : I → X → X) (b : J → Y → Y) (ij : I × J) (z : X × Y) :=
  (a ij.1 z.1, b ij.2 z.2)

/-- With identity available in both actions, iterating the single
    operations is exactly the joint operation on the full product. -/
theorem paired_trim (a : I → X → X) (b : J → Y → Y) (s : Set (X × Y))
    (i : I) (j : J) (ia : ∀ x, a i x = x) (jb : ∀ y, b j y = y) :
    trim (paired a b) s = trim (first a) (trim (second b) s) := by
  ext z
  simp only [mem_trim, paired, first, second]
  constructor
  · rintro ⟨h, p⟩
    refine ⟨⟨h, ?_⟩, ?_⟩
    · intro t
      simpa only [ia] using p (i,t)
    · intro r
      exact ⟨by simpa only [jb] using p (r,j), fun t => p (r,t)⟩
  · rintro ⟨⟨h,_⟩, p⟩
    exact ⟨h, fun q => (p q.1).2 q.2⟩

variable [TopologicalSpace X] [T2Space X] [TopologicalSpace Y] [T2Space Y]

theorem compact_trim (a : I → X → X) (ha : ∀ i, Continuous (a i))
    {s : Set X} (hs : IsCompact s) : IsCompact (trim a s) := by
  exact hs.inter_right (isClosed_iInter fun i => hs.isClosed.preimage (ha i))

theorem compact_x {s : Set (X × Y)} (hs : IsCompact s) (y : Y) :
    IsCompact ((fun x => (x,y)) ⁻¹' s) := by
  apply (hs.image continuous_fst).of_isClosed_subset
  · exact hs.isClosed.preimage (continuous_id.prodMk continuous_const)
  · intro x hx
    exact ⟨(x,y),hx,rfl⟩

theorem compact_y {s : Set (X × Y)} (hs : IsCompact s) (x : X) :
    IsCompact (Prod.mk x ⁻¹' s) := by
  apply (hs.image continuous_snd).of_isClosed_subset
  · exact hs.isClosed.preimage (continuous_const.prodMk continuous_id)
  · intro y hy
    exact ⟨(x,y),hy,rfl⟩

variable [MeasurableSpace X] [BorelSpace X]
    [MeasurableSpace Y] [BorelSpace Y]
    [SecondCountableTopology Y]

theorem tensor_bound
    (a : I → X → X) (b : J → Y → Y)
    (ha : ∀ i, Continuous (a i)) (hb : ∀ j, Continuous (b j))
    (p μ : Measure X) (q ν : Measure Y)
    [SFinite p] [SFinite μ] [SFinite q] [SFinite ν]
    (c d : ℝ≥0∞) (hc : c ≠ ∞) (hd : d ≠ ∞)
    (left : ∀ s, IsCompact s → p (trim a s) ≤ c * μ s)
    (right : ∀ s, IsCompact s → q (trim b s) ≤ d * ν s)
    {s : Set (X × Y)} (hs : IsCompact s) :
    (p.prod q) (trim (first a) (trim (second b) s)) ≤ (c*d) * (μ.prod ν) s := by
  let t : Set (X × Y) := trim (second b) s
  have ht : IsCompact t :=
    compact_trim (second b) (fun j => continuous_fst.prodMk ((hb j).comp continuous_snd)) hs
  have ht' : IsCompact (trim (first a) t) :=
    compact_trim (first a) (fun i => ((ha i).comp continuous_fst).prodMk continuous_snd) ht
  have h1 : (p.prod q) (trim (first a) t) ≤ c * (μ.prod q) t := by
    rw [Measure.prod_apply_symm ht'.measurableSet, Measure.prod_apply_symm ht.measurableSet,
        ← lintegral_const_mul' c _ hc]
    apply lintegral_mono
    intro y
    dsimp only
    rw [slice_first]
    exact left _ (compact_x ht y)
  have h2 : (μ.prod q) t ≤ d * (μ.prod ν) s := by
    rw [Measure.prod_apply ht.measurableSet, Measure.prod_apply hs.measurableSet,
        ← lintegral_const_mul' d _ hd]
    apply lintegral_mono
    intro x
    dsimp [t]
    rw [slice_second]
    exact right _ (compact_y hs x)
  rw [mul_assoc]
  exact h1.trans (mul_le_mul_right h2 c)

end JointErosion
