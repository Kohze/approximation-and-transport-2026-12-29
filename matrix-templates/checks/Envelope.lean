import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

noncomputable section
namespace AccuracyEnvelope

/-- Slope variable a, observation time t, witness time s. -/
def term (b c e : ℝ → ℝ) (a t s : ℝ) : ℝ :=
  a*s - e s + (if s ≤ t then b t - b s else c t - c s)

def Bounds (b c : ℝ → ℝ) : Prop :=
  ∀ x y, x ≤ y → b y - b x ≤ c y - c x

/-- We use an explicit LUB predicate, so no regularity or attainment
assumption on the witness function is implicit. -/
def Envelope (f : ℝ → ℝ) (v : ℝ) : Prop :=
  (∀ s, 0 ≤ s → f s ≤ v) ∧ (∀ w, (∀ s, 0 ≤ s → f s ≤ w) → v ≤ w)

variable {b c e : ℝ → ℝ} {a z t u s r : ℝ}

theorem increment (h : Bounds b c) (htu : t ≤ u) :
    b u - b t ≤ term b c e a u s - term b c e a t s ∧
      term b c e a u s - term b c e a t s ≤ c u - c t := by
  unfold term
  by_cases hs : s ≤ t
  · rw [ite_eq_left hs, ite_eq_left (hs.trans htu)]
    constructor <;> linarith [h _ _ htu]
  · rw [ite_eq_right hs]
    by_cases hsu : s ≤ u
    · rw [ite_eq_left hsu]
      have hts : t ≤ s := le_of_not_ge hs
      constructor <;> linarith [h _ _ hts, h _ _ hsu]
    · rw [ite_eq_right hsu]
      constructor <;> linarith [h _ _ htu]

theorem increasingDifferences (h : Bounds b c) (htu : t ≤ u) (hsr : s ≤ r) :
    term b c e a u s - term b c e a t s ≤
      term b c e z u r - term b c e z t r := by
  by_cases hs : s ≤ t
  · have hl := (increment (a := z) (e := e) (s := r) h htu).1
    have H : term b c e a u s - term b c e a t s = b u - b t := by
      unfold term
      rw [ite_eq_left hs, ite_eq_left (hs.trans htu)]
      ring
    exact H.trans_le hl
  by_cases hr : r ≤ u
  · have hrt : ¬ r ≤ t := fun ha => hs (hsr.trans ha)
    unfold term
    rw [ite_eq_left (hsr.trans hr), ite_eq_right hs, ite_eq_left hr, ite_eq_right hrt]
    linarith [h _ _ hsr]
  · have hl := (increment (a := a) (e := e) (s := s) h htu).2
    have H : term b c e z u r - term b c e z t r = c u - c t := by
      unfold term
      have hrt : ¬ r ≤ t := fun ha => hr (ha.trans htu)
      rw [ite_eq_right hr, ite_eq_right hrt]
      ring
    exact hl.trans_eq H.symm

theorem exchange (h : Bounds b c) (htu : t ≤ u) (haz : a ≤ z)
    {A Z : ℝ} (ha : Envelope (term b c e a t) A)
    (hz : Envelope (term b c e z u) Z) (hs : 0 ≤ s) (hr : 0 ≤ r) :
    term b c e a u s + term b c e z t r ≤ A + Z := by
  rcases le_total s r with hsr | hrs
  · have hh := increasingDifferences (e := e) (a := a) (z := z) h htu hsr
    linarith [ha.1 s hs, hz.1 r hr]
  · have hh := mul_nonneg (sub_nonneg.mpr haz) (sub_nonneg.mpr hrs)
    have h1 := ha.1 r hr
    have h2 := hz.1 s hs
    unfold term at h1 h2 ⊢
    linarith

/-- The order on increments holds even for non-attained suprema. -/
theorem ordered (h : Bounds b c) (htu : t ≤ u) (haz : a ≤ z)
    {At Au Zt Zu : ℝ}
    (hat : Envelope (term b c e a t) At)
    (hau : Envelope (term b c e a u) Au)
    (hzt : Envelope (term b c e z t) Zt)
    (hzu : Envelope (term b c e z u) Zu) : Au - At ≤ Zu - Zt := by
  have H : Au ≤ At + Zu - Zt := by
    apply hau.2
    intro s hs
    have hh : Zt ≤ At + Zu - term b c e a u s := by
      apply hzt.2
      intro r hr
      linarith [exchange h htu haz hat hzu hs hr]
    linarith
  linarith

theorem between (h : Bounds b c) (htu : t ≤ u) {At Au : ℝ}
    (hat : Envelope (term b c e a t) At)
    (hau : Envelope (term b c e a u) Au) :
    b u - b t ≤ Au - At ∧ Au - At ≤ c u - c t := by
  constructor
  · have H : At ≤ Au - (b u - b t) := by
      apply hat.2
      intro s hs
      linarith [(increment (e := e) (a := a) (s := s) h htu).1, hau.1 s hs]
    linarith
  · have H : Au ≤ At + (c u - c t) := by
      apply hau.2
      intro s hs
      linarith [(increment (e := e) (a := a) (s := s) h htu).2, hat.1 s hs]
    linarith

#print axioms ordered
#print axioms between
end AccuracyEnvelope
