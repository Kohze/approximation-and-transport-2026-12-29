import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ExactWindows

/-- Charge a detection meeting the shrunken window to intersection length. -/
theorem inside {x a b r t : ℝ} (ht : 0 ≤ t)
    (hu : x ≤ a+r-t) (hl : a-r+t ≤ x)
    (hv : x ≤ b+t) (hw : b-t ≤ x) :
    max (a-r) (b-t) + t ≤ min (a+r) (b+t) := by
  rw [← max_add_add_right]
  apply max_le
  · apply le_min <;> linarith
  · apply le_min <;> linarith

theorem localPrime (p : ℝ) :
    (1-2*p)+p*p = (1-p)^2 := by ring

theorem markov {c L t S : ℝ} (h : c*L ≤ t)
    (hh : t ≤ c*S/4) (hc : 0 < c) : L ≤ S/4 := by
  apply le_of_mul_le_mul_left _ hc
  linarith

theorem threshold {a b : ℝ} (ha : 0 < a) (hb : b ≤ a/8) :
    b+b < a/2 := by linarith

end ExactWindows
