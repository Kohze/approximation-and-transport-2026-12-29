import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

noncomputable section
namespace UniformExcess

/-- After taking successive slope differences, the mass functional
is a weighted sum of ordinate increments with decreasing weights.
The entries in this list are the ordinate differences between the
comparison function and the lower obstacle, with their weights. -/
def charge (a : ℝ) : List (ℝ × ℝ) → ℝ
  | [] => 0
  | (x,w)::xs => w*(x-a) + charge x xs

def valid (v : ℝ) : List (ℝ × ℝ) → Prop
  | [] => True
  | (x,w)::xs => 0 ≤ x ∧ 0 ≤ w ∧ w ≤ v ∧ valid w xs

theorem weighted (l : List (ℝ × ℝ)) (a v : ℝ) (ha : 0 ≤ a)
    (hv : 0 ≤ v) (h : valid v l) : 0 ≤ v*a + charge a l := by
  induction l generalizing a v with
  | nil =>
    simp only [charge, add_zero]
    exact mul_nonneg hv ha
  | cons p l ih =>
    rcases p with ⟨x,w⟩
    simp only [valid] at h
    obtain ⟨hx,hw,hv',ht⟩ := h
    simp only [charge]
    linarith [ih x w hx hw ht, mul_nonneg (sub_nonneg.mpr hv') ha]

theorem leastMass (l : List (ℝ × ℝ)) (v : ℝ)
    (hv : 0 ≤ v) (h : valid v l) : 0 ≤ charge 0 l := by
  simpa using weighted l 0 v (le_refl 0) hv h

/-- Dual pointwise majorization once the tail integral has been computed. -/
theorem dual {s a H : ℝ} (tail : H = 2*a-s ∨ s*H = a^2) :
    s*H ≤ a^2 := by
  rcases tail with h|h
  · rw [h]
    linarith [sq_nonneg (s-a)]
  · exact h.le

/-- Comparison with an integer-valued strategy. The two adjacent
indices are n and n+1, the mean is n+p. -/
theorem roundLoss {p n x : ℝ} (hp : 0 ≤ p) (hp' : p ≤ 1) :
    max 0 ((n+p)*(x-(n+p))) - 1/4 ≤
      (1-p)*max 0 (n*(x-n)) + p*max 0 ((n+1)*(x-(n+1))) := by
  have hp0 : 0 ≤ 1-p := sub_nonneg.mpr hp'
  have ha := mul_le_mul_of_nonneg_left (le_max_right (0:ℝ) (n*(x-n))) hp0
  have hb := mul_le_mul_of_nonneg_left
    (le_max_right (0:ℝ) ((n+1)*(x-(n+1)))) hp
  rcases le_total 0 ((n+p)*(x-(n+p))) with h|h
  · rw [max_eq_right h]
    linarith [sq_nonneg (p-1/2)]
  · rw [max_eq_left h]
    linarith [mul_nonneg hp0 (le_max_left (0:ℝ) (n*(x-n))),
      mul_nonneg hp (le_max_left (0:ℝ) ((n+1)*(x-(n+1))))]

/-- Sharp one-dimensional minimization giving the cube-root constant,
written with a positive critical point h satisfying 2h³=1. -/
theorem minimum {u h : ℝ} (hu : 0 < u) (hh : 0 < h) (he : 2*h^3=1) :
    3*h/2 ≤ u+1/(4*u^2) := by
  have hpos : 0 < 4*u^2 := mul_pos (by norm_num) (pow_pos hu _)
  rw [← sub_le_iff_le_add', le_div_iff₀ hpos]
  have k : 0 ≤ 2*u+h := by linarith
  linarith [mul_nonneg (sq_nonneg (u-h)) k]

end UniformExcess
