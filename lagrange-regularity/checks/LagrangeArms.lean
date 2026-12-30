import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith

namespace LagrangeArms

/-- The transformation (a + b x)/(q + r x). -/
structure Branch where
  a : ℝ
  b : ℝ
  q : ℝ
  r : ℝ

def branch : List ℕ → Branch
  | [] => ⟨0, 1, 1, 0⟩
  | d :: ds =>
    let M := branch ds
    ⟨M.q, M.r, ((d : ℝ)+1)*M.q + M.a, ((d : ℝ)+1)*M.r + M.b⟩

/-- A natural number d encodes the digit d + 1. -/
noncomputable def value : List ℕ → ℝ → ℝ
  | [], x => x
  | d :: ds, x => 1 / (((d : ℝ) + 1) + value ds x)

theorem signs (w : List ℕ) :
    0 ≤ (branch w).a ∧ 0 ≤ (branch w).b ∧
    0 < (branch w).q ∧ 0 ≤ (branch w).r := by
  induction w with
  | nil => simp [branch]
  | cons d w ih =>
    obtain ⟨ha, hb, hq, hr⟩ := ih
    simp only [branch]
    exact ⟨hq.le, hr, by positivity, by positivity⟩

theorem determinant (w : List ℕ) :
    (branch w).b*(branch w).q - (branch w).a*(branch w).r =
      (-1 : ℝ)^w.length := by
  induction w with
  | nil => simp [branch]
  | cons d w ih =>
    simp only [branch, List.length_cons, pow_succ]
    rw [← ih]
    ring

theorem fractional (w : List ℕ) (x : ℝ) (hx : 0 ≤ x) :
    value w x = ((branch w).a + (branch w).b*x) /
      ((branch w).q + (branch w).r*x) := by
  induction w with
  | nil => simp [value, branch]
  | cons d w ih =>
    obtain ⟨ha,hb,hq,hr⟩ := signs w
    have h : 0 < (branch w).q + (branch w).r*x := by positivity
    simp only [value, branch]
    rw [ih]
    field_simp
    ring

def denom (w : List ℕ) (x : ℝ) :=
  2*((branch w).q + (branch w).r*x) + (branch w).a + (branch w).b*x

theorem denom_bound (w : List ℕ) (x : ℝ) (hx : 0 ≤ x) :
    2*(branch w).q ≤ denom w x := by
  obtain ⟨ha,hb,_,hr⟩ := signs w
  unfold denom
  linarith [mul_nonneg hr hx, mul_nonneg hb hx]

theorem complement (x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) :
    1/(2+x) + 1/(1+1/(1+y)) - 1 = (y-x)/((2+x)*(2+y)) := by
  field_simp
  ring

theorem cusp_identity (w : List ℕ) (x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) :
    value (1 :: w) x + value (0 :: 0 :: w) y - 1 =
      ((-1 : ℝ)^w.length * (y-x)) / (denom w x * denom w y) := by
  obtain ⟨ha,hb,hq,hr⟩ := signs w
  have hvx : 0 ≤ value w x := by rw [fractional w x hx]; positivity
  have hvy : 0 ≤ value w y := by rw [fractional w y hy]; positivity
  simp only [value, Nat.cast_one, Nat.cast_zero, zero_add, one_add_one_eq_two]
  rw [complement _ _ hvx hvy, fractional w x hx, fractional w y hy, ← determinant w]
  unfold denom
  field_simp
  ring

theorem post_digits (u v : ℝ) (hu : 0 ≤ u) (hu' : u ≤ 1) (hv : 0 ≤ v) :
    1/(4+v) < 1/(2+u) := by
  apply one_div_lt_one_div_of_lt (by positivity)
  linarith

end LagrangeArms
