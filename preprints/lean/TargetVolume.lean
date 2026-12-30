import Mathlib.MeasureTheory.Measure.Prod
import Mathlib.MeasureTheory.Integral.Lebesgue.Add

/- The measurable steps in the two opposite volume comparisons of draft
   58. These do not assert any mixing estimate or connection theorem. -/

open MeasureTheory Set
open scoped ENNReal

namespace TargetVolume

variable {X Y ι : Type*} [MeasurableSpace X] [MeasurableSpace Y]

/-- Every measured success parameter is in a level set of its
    measurable majorant. The success set itself can be arbitrary. -/
theorem envelope_bound (μ : Measure X) {S : Set X} {f : X → ℝ≥0∞}
    (hf : Measurable f) (h : ∀ x ∈ S, 1 ≤ f x) :
    μ S ≤ ∫⁻ x, f x ∂μ := by
  let L : Set X := {x | 1 ≤ f x}
  have hl : MeasurableSet L := measurableSet_le measurable_const hf
  have sub : S ⊆ L := fun x hx => h x hx
  calc
    μ S ≤ μ L := measure_mono sub
    _ = ∫⁻ x, L.indicator 1 x ∂μ := (lintegral_indicator_one hl).symm
    _ ≤ _ := by
      apply lintegral_mono
      intro x
      by_cases hx : x ∈ L
      · rw [indicator_of_mem hx]
        exact hx
      · rw [indicator_of_notMem hx]
        exact zero_le

/-- Smoothing over a full fiber. No measurable projection hypothesis
    is imposed on the universally quantified set on the left. -/
theorem fiber_bound (μ : Measure X) (ν : Measure Y) [IsProbabilityMeasure ν]
    {Z : Type*} [MeasurableSpace Z] {a : X × Y → Z} (ha : Measurable a)
    (ρ : Measure Z) (S : Set Z) :
    μ {x | ∀ y, a (x,y) ∈ S} ≤
      (μ.prod ν) (a ⁻¹' toMeasurable ρ S) := by
  let U := a ⁻¹' toMeasurable ρ S
  have hm : MeasurableSet U := ha (measurableSet_toMeasurable ρ S)
  rw [Measure.prod_apply hm]
  apply envelope_bound μ (measurable_measure_prodMk_left hm)
  intro x hx
  have hfull : Prod.mk x ⁻¹' U = univ := by
    apply eq_univ_of_forall
    intro y
    exact subset_toMeasurable ρ S (hx y)
  rw [hfull, measure_univ]

/-- Tube multiplicity is an inequality of indicators. It does not
    require a measurable rule selecting a connection for each point. -/
theorem tube_count (μ : Measure X) (J : Finset ι) (tube : ι → Set X)
    {S : Set X} (hs : MeasurableSet S) (ht : ∀ i ∈ J, MeasurableSet (tube i))
    (M B : ℝ≥0∞)
    (hcover : ∀ x ∈ S, M ≤ ∑ i ∈ J, (tube i).indicator (1 : X → ℝ≥0∞) x)
    (cost : ∀ i ∈ J, μ (tube i) ≤ B) :
    M * μ S ≤ J.card * B := by
  calc
    M * μ S = ∫⁻ x, S.indicator (fun _ => M) x ∂μ :=
      (lintegral_indicator_const hs M).symm
    _ ≤ ∫⁻ x, ∑ i ∈ J, (tube i).indicator (1 : X → ℝ≥0∞) x ∂μ := by
      apply lintegral_mono
      intro x
      by_cases hx : x ∈ S
      · rw [indicator_of_mem hx]
        exact hcover x hx
      · rw [indicator_of_notMem hx]
        exact zero_le
    _ = ∑ i ∈ J, ∫⁻ x, (tube i).indicator (1 : X → ℝ≥0∞) x ∂μ := by
      apply lintegral_finsetSum
      intro i hi
      exact measurable_const.indicator (ht i hi)
    _ ≤ ∑ _i ∈ J, B := by
      apply Finset.sum_le_sum
      intro i hi
      exact (lintegral_indicator_one_le (μ := μ) (tube i)).trans (cost i hi)
    _ = J.card * B := by simp

end TargetVolume
