import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith

namespace BoundaryKernel

/-- D is the signed determinant divided by the squared continuant.
L is the ordinary finite approximation value.
The displacement x - v is D/L and the correction in the reversed
branch is D/(T-x+v). -/
theorem boundary_identity (D L T : ℝ) (hl : 0 < L)
    (ht : 0 < T-D/L) :
    (T - (L + D/(T-D/L))) * (T-D/L) =
      T * (T - (L + D/L)) := by
  rw [sub_mul, add_mul, div_mul_cancel₀ _ ht.ne']
  field_simp
  ring

theorem boundary_cut (D L T : ℝ) (hl : 0 < L) (hp : 0 < T)
    (ht : 0 < T-D/L) :
    (L + D/(T-D/L) ≤ T) ↔ (L + D/L ≤ T) := by
  have e := boundary_identity D L T hl ht
  constructor
  · intro h
    have a := mul_nonneg (sub_nonneg.mpr h) ht.le
    rw [e] at a
    exact sub_nonneg.mp (nonneg_of_mul_nonneg_right a hp)
  · intro h
    have a := mul_nonneg hp.le (sub_nonneg.mpr h)
    rw [← e] at a
    exact sub_nonneg.mp (nonneg_of_mul_nonneg_left a ht)

/-- When L = s + r/q, evaluate the forward branch on 1/s. -/
theorem displacement (a b q r s : ℝ) (hq : 0 < q)
    (hr : 0 ≤ r) (hs : 0 < s) :
    (a + b*(1/s))/(q+r*(1/s)) - a/q =
      ((b*q-a*r)/q^2)/(s+r/q) := by
  field_simp
  ring

/-- The transpose in the reversed arm has the same determinant. -/
theorem incoming (a b q r s : ℝ) (hq : 0 < q)
    (ha : 0 ≤ a) (hs : 0 < s) :
    (r+b*(1/s))/(q+a*(1/s)) - r/q =
      ((b*q-a*r)/q^2)/(s+a/q) := by
  simpa only [mul_comm a r] using displacement r b q a s hq ha hs

/-- Two tests with cross-Lipschitz constant at most one half give
a box of controlled diameter for the two exterior coordinates. -/
theorem two_sites (dx dy h : ℝ)
    (hx : dx ≤ 2*h + dy/2) (hy : dy ≤ 2*h + dx/2) :
    dx ≤ 4*h ∧ dy ≤ 4*h := by
  constructor <;> linarith

end BoundaryKernel
