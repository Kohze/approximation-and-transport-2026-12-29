import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith

noncomputable section
namespace ForcedIntervals

/-- At x the constraints at every t allow the gap to vanish. -/
def Allowed (b a : ℝ → ℝ) (x : ℝ) : Prop :=
  ∀ t, b t - a t ≤ |t - x|

def Distances (b a : ℝ → ℝ) (x : ℝ) : Set ℝ :=
  {u | ∃ z, Allowed b a z ∧ u = |x-z|}

def gap (b a : ℝ → ℝ) (x : ℝ) : ℝ := sInf (Distances b a x)

variable {a b f : ℝ → ℝ} {x y u v : ℝ}

theorem bounded (a b : ℝ → ℝ) (x : ℝ) : BddBelow (Distances b a x) := by
  refine ⟨0, ?_⟩
  rintro w ⟨z,_,rfl⟩
  exact abs_nonneg _

theorem hasDistance (x : ℝ) (h : ∃ t, Allowed b a t) :
    (Distances b a x).Nonempty := by
  obtain ⟨z,hz⟩ := h
  exact ⟨|x-z|,z,hz,rfl⟩

theorem leDist (x : ℝ) (h : Allowed b a y) :
    gap b a x ≤ |x-y| := by
  exact csInf_le (bounded a b x) ⟨y,h,rfl⟩

theorem lower (h : ∃ t, Allowed b a t) (x : ℝ) :
    max 0 (b x - a x) ≤ gap b a x := by
  apply le_csInf (hasDistance x h)
  rintro w ⟨z,hz,rfl⟩
  exact max_le (abs_nonneg _) (hz x)

theorem oneSided (h : ∃ t, Allowed b a t) (x y : ℝ) :
    gap b a x - |x-y| ≤ gap b a y := by
  apply le_csInf (hasDistance y h)
  rintro w ⟨z,hz,rfl⟩
  have hh : |x-z| ≤ |x-y| + |y-z| := by
    simpa only [sub_add_sub_cancel] using abs_add_le (x-y) (y-z)
  linarith [leDist x hz]

theorem lipschitz (h : ∃ t, Allowed b a t) (x y : ℝ) :
    |gap b a x - gap b a y| ≤ |x-y| := by
  have h1 := oneSided h x y
  have h2 := oneSided h y x
  rw [abs_sub_comm y x] at h2
  exact abs_le.mpr ⟨by linarith,by linarith⟩

theorem zeros (h : ∃ t, Allowed b a t) (x : ℝ) :
    gap b a x = 0 ↔ Allowed b a x := by
  constructor
  · intro hx t
    have hh := (le_max_right 0 (b t-a t)).trans (lower h t)
    linarith [oneSided h t x]
  · intro hx
    have hh := leDist x hx
    rw [sub_self,abs_zero] at hh
    exact le_antisymm hh ((le_max_left _ _).trans (lower h x))

theorem forced (hf : ∀ s t, f s - f t ≤ |s-t|)
    (ha : ∀ t, b t - a t ≤ f t) (hx : f x = 0) : Allowed b a x := by
  intro t
  linarith [ha t,hf t x]

/-- Every gap of the permitted zero set carries a tent. -/
theorem tent (hu : Allowed b a u) (hv : Allowed b a v)
    (hI : ∀ z, Allowed b a z → z ≤ u ∨ v ≤ z) (hu' : u ≤ x) (hv' : x ≤ v) :
    gap b a x = min (x-u) (v-x) := by
  apply le_antisymm
  · have hl := leDist x hu
    have hr := leDist x hv
    rw [abs_of_nonneg (sub_nonneg.mpr hu')] at hl
    rw [abs_sub_comm,abs_of_nonneg (sub_nonneg.mpr hv')] at hr
    exact le_min hl hr
  · apply le_csInf (hasDistance x ⟨u,hu⟩)
    rintro w ⟨z,hz,rfl⟩
    rcases hI z hz with hh | hh
    · exact (min_le_left _ _).trans ((sub_le_sub_left hh x).trans (le_abs_self _))
    · rw [abs_sub_comm]
      exact (min_le_right _ _).trans ((sub_le_sub_right hh x).trans (le_abs_self _))

theorem upper (hu : Allowed b a u) (hv : Allowed b a v)
    (hu' : u ≤ x) (hv' : x ≤ v) (hb : b x = min (x-u) (v-x)) :
    gap b a x ≤ b x := by
  have hl := leDist x hu
  have hr := leDist x hv
  rw [abs_of_nonneg (sub_nonneg.mpr hu')] at hl
  rw [abs_sub_comm,abs_of_nonneg (sub_nonneg.mpr hv')] at hr
  rw [hb]
  exact le_min hl hr

#print axioms forced
#print axioms lipschitz
#print axioms lower
#print axioms zeros
#print axioms tent
#print axioms upper
end ForcedIntervals
