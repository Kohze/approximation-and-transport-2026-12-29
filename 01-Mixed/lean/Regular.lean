import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Order.ConditionallyCompleteLattice.Basic

/-! Regularization of a nonnegative gauge at the smaller scales.
No continuity, power law or doubling assumption is made. -/
noncomputable section
namespace ExactMixed.Regularization

def ratios (h : ℝ → ℝ) (u : ℝ) : Set ℝ :=
  {z | ∃ v, 0 < v ∧ v ≤ u ∧ z = h v / v}

def slope (h : ℝ → ℝ) (u : ℝ) : ℝ := sInf (ratios h u)

def minor (h : ℝ → ℝ) (u : ℝ) : ℝ := slope h u * u

variable {h : ℝ → ℝ} {a u v w : ℝ}

theorem mem (hu : 0 < u) : h u / u ∈ ratios h u :=
  ⟨u,hu,le_rfl,rfl⟩

theorem bounded (hp : ∀ t, 0 < t → 0 ≤ h t) : BddBelow (ratios h u) := by
  refine ⟨0, ?_⟩
  rintro z ⟨v,hv,_,rfl⟩
  exact div_nonneg (hp v hv) hv.le

theorem dominates (hu : 0 < u) (ha : ∀ v, 0 < v → v ≤ u → a*v ≤ h v) :
    a ≤ slope h u := by
  refine le_csInf ⟨h u/u,mem hu⟩ ?_
  rintro z ⟨v,hv,hvu,rfl⟩
  exact (le_div_iff₀ hv).mpr (ha v hv hvu)

theorem nonnegative (hp : ∀ t, 0 < t → 0 ≤ h t) (hu : 0 < u) :
    0 ≤ slope h u := by
  apply dominates hu
  intro t ht _
  rw [zero_mul]
  exact hp t ht

theorem below (hp : ∀ t, 0 < t → 0 ≤ h t) (hu : 0 < u) :
    minor h u ≤ h u := by
  exact (le_div_iff₀ hu).mp (csInf_le (bounded (u:=u) hp) (mem (h:=h) hu))

theorem decreasing (hp : ∀ t, 0 < t → 0 ≤ h t)
    (hu : 0 < u) (hw : u ≤ w) :
    slope h w ≤ slope h u := by
  apply dominates hu
  intro v hv hvu
  exact (le_div_iff₀ hv).mp (csInf_le (bounded (u:=w) hp) (show h v / v ∈ ratios h w from ⟨v,hv,hvu.trans hw,rfl⟩))

theorem increasing (hp : ∀ t, 0 < t → 0 ≤ h t)
    (hm : ∀ t r, 0 < t → t ≤ r → h t ≤ h r)
    (hu : 0 < u) (hw : u ≤ w) :
    minor h u ≤ minor h w := by
  have hw' := hu.trans_le hw
  change minor h u ≤ slope h w * w
  apply (div_le_iff₀ hw').mp
  apply dominates hw'
  intro v hv hvw
  have hn := nonnegative hp hu
  rcases le_total v u with hvu|huv
  · have t : minor h u / w ≤ slope h u := by
      apply (div_le_iff₀ hw').mpr
      exact mul_le_mul_of_nonneg_left hw hn
    have r := decreasing hp hv hvu
    exact (mul_le_mul_of_nonneg_right (t.trans r) hv.le).trans (below hp hv)
  · have hpos : 0 ≤ minor h u := mul_nonneg hn hu.le
    have t : minor h u / w * v ≤ minor h u := by
      calc
        _ ≤ minor h u / w * w := mul_le_mul_of_nonneg_left hvw (div_nonneg hpos hw'.le)
        _ = minor h u := div_mul_cancel₀ _ hw'.ne'
    exact t.trans ((below hp hu).trans (hm u v hu huv))

theorem preserve (hu : 0 < u)
    (ha : ∀ v, 0 < v → v ≤ u → a*v ≤ h v) : a*u ≤ minor h u :=
  mul_le_mul_of_nonneg_right (dominates hu ha) hu.le

#print axioms below
#print axioms decreasing
#print axioms increasing
#print axioms preserve
end ExactMixed.Regularization
