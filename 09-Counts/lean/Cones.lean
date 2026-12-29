import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

/-!
Numerical core of the prime-grid transform. The input G is the overlap
of a scaled vector of valuations with the requested divisibilities.
It is nondecreasing and has Lipschitz constant one. The second part
records the exact envelope characterization on an abstract simplex.
-/

noncomputable section
namespace MixedRecurrence

def score (h b : ℝ) (G : ℝ → ℝ) (t : ℝ) : ℝ :=
  min (1-b-2*t+2*G t) (-1-b+2*h*t+2*G t)

/-- The penalty for moving the denominator away from the balancing scale.
There is no loss assumption on the support of the valuation vector. -/
theorem balanced {h b t r : ℝ} {G : ℝ → ℝ}
    (hg : ∀ u v, 0 ≤ u → u ≤ v → 0 ≤ G v-G u ∧ G v-G u ≤ v-u)
    (hh : 0 ≤ h) (ht : 0 ≤ t) (hr : 0 < r) (he : (1+h)*r = 1) :
    score h b G t ≤ 1 - b - 2*r + 2*G r ∧
    score h b G r = 1 - b - 2*r + 2*G r ∧
    1 - b - 2*r + 2*G r - score h b G t ≤ 2*(1+h)*|t-r| := by
  have heq : -1-b+2*h*r+2*G r = 1-b-2*r+2*G r := by linarith
  have hbal : score h b G r = 1-b-2*r+2*G r := by
    unfold score
    rw [heq, min_self]
  rcases le_total t r with htr | hrt
  · have hs : score h b G t = -1-b+2*h*t+2*G t := by
      unfold score
      apply min_eq_right
      nlinarith
    obtain ⟨hl,hu⟩ := hg t r ht htr
    refine ⟨?_, hbal, ?_⟩
    · rw [hs]
      nlinarith
    · rw [hs, abs_of_nonpos (sub_nonpos.mpr htr)]
      nlinarith
  · have hs : score h b G t = 1-b-2*t+2*G t := by
      unfold score
      apply min_eq_left
      nlinarith
    obtain ⟨hl,hu⟩ := hg r t hr.le hrt
    refine ⟨?_, hbal, ?_⟩
    · rw [hs]
      linarith
    · rw [hs, abs_of_nonneg (sub_nonneg.mpr hrt)]
      nlinarith

/-- At the balancing scale the value is a cone in the distance to the mark.
Here C is the sum of the limiting valuations and U = r*C. -/
theorem cone_identity {r C U b G : ℝ} (hu : U = r*C) :
    1-b-2*r+2*G = (1-(2-C)*r) - (U+b-2*G) := by
  rw [hu]
  ring

/-- The projective change of variables from an exceptional mark (h,C)
to its horizontal size U and its positive cone height l. -/
theorem parameters (U l : ℝ) :
    (0 ≤ U ∧ 0 < l ∧ l ≤ 1-U ∧ l < 1+U) ↔
    ∃ h C r : ℝ, 0 ≤ h ∧ 0 ≤ C ∧ C ≤ 1 ∧ 1 < h+C ∧
      0 < r ∧ (1+h)*r = 1 ∧ U = r*C ∧ l = 1-(2-C)*r := by
  constructor
  · rintro ⟨hu,hl,hb,hs⟩
    let r := (1+U-l)/2
    have hr : 0 < r := by dsimp [r]; linarith
    have hur : U ≤ r := by dsimp [r]; linarith
    have hr1 : r < 1 := by dsimp [r]; linarith
    refine ⟨(1-r)/r,U/r,r,div_nonneg (by linarith) hr.le,
      div_nonneg hu hr.le,(div_le_one hr).mpr hur,?_,hr,?_,?_,?_⟩
    · rw [← add_div, lt_div_iff₀ hr]
      dsimp [r]
      linarith
    · field_simp
      ring
    · field_simp
    · field_simp
      dsimp [r]
      ring
  · rintro ⟨h,C,r,hh,hc,hc1,hg,hr,he,rfl,rfl⟩
    refine ⟨mul_nonneg hr.le hc, ?_, ?_, ?_⟩
    · nlinarith [mul_lt_mul_of_pos_right hg hr]
    · nlinarith
    · linarith

variable {X : Type*}

/-- Envelope described without choosing a convention for an empty supremum.
The set P contains allowed centers and heights. -/
def Envelope (d : X → X → ℝ) (P : X → ℝ → Prop) (H : X → ℝ) : Prop :=
  ∀ x, 0 ≤ H x ∧ (∀ y l, P y l → l-d x y ≤ H x) ∧
    ∀ a : ℝ, 0 ≤ a → (∀ y l, P y l → l-d x y ≤ a) → H x ≤ a

/-- Intrinsic characterization of the nonnegative envelopes with an upper
bound on the value at the origin. The change of variables to actual orders
and valuations is separate. -/
theorem characterize (d : X → X → ℝ) (o : X) (H : X → ℝ) (A : ℝ)
    (ha : 0 ≤ A) (ha1 : A < 1)
    (hd : ∀ x y, 0 ≤ d x y) (hs : ∀ x y, d x y = d y x)
    (hz : ∀ x, d x x = 0)
    (ht : ∀ x y z, d x z ≤ d x y + d y z)
    (hb : ∀ x, d o x ≤ 1) :
    (H o ≤ A ∧ (∀ x, 0 ≤ H x ∧ H x ≤ 1-d o x) ∧
      (∀ x y, H y-H x ≤ d x y)) ↔
    ∃ P : X → ℝ → Prop, Envelope d P H ∧
      ∀ y l, P y l → 0 < l ∧ l ≤ 1-d o y ∧ l ≤ A+d o y ∧ l < 1+d o y := by
  constructor
  · rintro ⟨h0,h1,h2⟩
    refine ⟨fun y l => 0 < l ∧ l ≤ H y, ?_, ?_⟩
    · intro x
      refine ⟨(h1 x).1, ?_, ?_⟩
      · rintro y l ⟨_,hl⟩
        linarith [h2 x y]
      · intro a hna hmax
        by_cases hx : 0 < H x
        · have hh := hmax x (H x) ⟨hx, le_rfl⟩
          simpa only [hz x,sub_zero] using hh
        · linarith
    · rintro y l ⟨hl,hu⟩
      exact ⟨hl,hu.trans (h1 y).2,by linarith [h2 o y],by linarith [h2 o y]⟩
  · rintro ⟨P,hP,hq⟩
    refine ⟨(hP o).2.2 A ha ?_, ?_, ?_⟩
    · intro y l hy
      linarith [(hq y l hy).2.2.1]
    · intro x
      refine ⟨(hP x).1, (hP x).2.2 (1-d o x) (by linarith [hb x]) ?_⟩
      intro y l hy
      linarith [(hq y l hy).2.1,ht o y x,hs x y]
    · intro x y
      have hh := (hP y).2.2 (H x + d x y) (add_nonneg (hP x).1 (hd x y))
      have hu : H y ≤ H x + d x y := by
        apply hh
        intro z l hzl
        linarith [(hP x).2.1 z l hzl,ht x y z]
      linarith

#print axioms balanced
#print axioms cone_identity
#print axioms parameters
#print axioms characterize
end MixedRecurrence
