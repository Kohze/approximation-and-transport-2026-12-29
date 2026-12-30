import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Scalar arithmetic in the return and sparse digit tests.
The determinant hypotheses enter after choosing a unimodular basis. -/
namespace FieldReturn

theorem goldenDet (x y z a b : ℝ) (hz : z = a + b) :
    x * (-b * y) - y * (a * x) = -z * x * y := by
  rw [hz]
  ring

theorem digitObstruction {r t z : ℝ} (hr : 0 < r) (ht : 2 ≤ t)
    (hz : z ^ 2 = 5) (pos : 0 < z)
    (m n : ℤ) (h₁ : z = (m : ℝ) * (t + r))
    (h₂ : z * r * t = (n : ℝ) * (t + r)) : False := by
  have tr : 0 < t + r := by linarith
  have lz : z < 5 / 2 := by nlinarith
  have mp : (0 : ℝ) < m := pos_of_mul_pos_left (h₁ ▸ pos : 0 < (m : ℝ) * (t+r)) tr.le
  have ml : (m : ℝ) < 2 := by
    apply lt_of_mul_lt_mul_right _ tr.le
    linarith
  have mpos : 0 < m := by exact_mod_cast mp
  have mlt : m < 2 := by exact_mod_cast ml
  have mo : m = 1 := by omega
  rw [mo, Int.cast_one, one_mul] at h₁
  have hn : r*t = (n : ℝ) := by
    apply mul_left_cancel₀ pos.ne'
    nth_rw 2 [h₁]
    linarith
  have tp : 0 < t := by linarith
  have np : (0 : ℝ) < n := hn ▸ mul_pos hr tp
  have small : r*t < 1 := by
    have rr : 0 < 2-r := by linarith
    have f := mul_nonneg (sub_nonneg.mpr ht) rr.le
    nlinarith
  have nl : (n : ℝ) < 1 := by linarith
  have npos : 0 < n := by exact_mod_cast np
  have nlt : n < 1 := by exact_mod_cast nl
  omega

theorem expandingBlock {x b : ℝ} (hb : 0 ≤ b)
    (h : ∀ t : ℝ, 1 ≤ t → -b ≤ t * x ∧ t * x ≤ b) : x = 0 := by
  by_contra he
  rcases lt_or_gt_of_ne he with neg | pos
  · have hx : 0 < -x := by linarith
    obtain ⟨hl, _⟩ := h (1 + b / (-x)) (le_add_of_nonneg_right (div_nonneg hb hx.le))
    have hc := div_mul_cancel₀ b hx.ne'
    nlinarith
  · obtain ⟨_, hu⟩ := h (1 + b / x) (le_add_of_nonneg_right (div_nonneg hb pos.le))
    have hc := div_mul_cancel₀ b pos.ne'
    nlinarith

#print axioms goldenDet
#print axioms digitObstruction
#print axioms expandingBlock
end FieldReturn
