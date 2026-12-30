import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-! Algebra of the two-shift inverse. Probability limits enter separately. -/
namespace RareTail
open Finset

theorem ramp (x : ℝ) :
    1 - (max (3-x) 0 - max (2-x) 0) = min 1 (max (x-2) 0) := by
  rcases le_or_gt x 2 with h | h
  · rw [max_eq_left (by linarith : 0 ≤ 3-x), max_eq_left (by linarith : 0 ≤ 2-x),
        max_eq_right (by linarith : x-2 ≤ 0), min_eq_right (by linarith : (0:ℝ) ≤ 1)]
    ring
  · rw [max_eq_right (by linarith : 2-x ≤ 0), max_eq_left (by linarith : 0 ≤ x-2)]
    rcases le_or_gt x 3 with k | k
    · rw [max_eq_left (by linarith : 0 ≤ 3-x), min_eq_right (by linarith : x-2 ≤ 1)]
      ring
    · rw [max_eq_right (by linarith : 3-x ≤ 0), min_eq_left (by linarith : 1 ≤ x-2)]
      ring

theorem scalarGain {a b h d : ℝ} (hh : 0 < h) (hd : 0 < d) :
    1 - ((a / (2*d)) - (b / (2*d))) / h =
    (2*d*h - a + b) / (2*d*h) := by
  field_simp
  ring

theorem invert (G Z w : ℕ → ℝ)
    (step : ∀ i, G i - G (i+1) = w i * Z i) (N : ℕ) :
    G 0 = (∑ i ∈ range N, w i * Z i) + G N := by
  induction N with
  | zero => simp
  | succ N ih =>
    rw [sum_range_succ]
    linarith [step N]

theorem oneLarge {t p e : ℝ} (ht : 0 ≤ t) (hsmall : t ≤ 1/2)
    (he : e ≤ 1/4) (lower : t * (1-e) - t^2/2 ≤ p) : t ≤ 2*p := by
  nlinarith [mul_le_mul_of_nonneg_left he ht, mul_le_mul_of_nonneg_left hsmall ht]

#print axioms ramp
#print axioms scalarGain
#print axioms invert
#print axioms oneLarge
end RareTail
