import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith

/-! Algebraic checks for the prime factors and change of root.
The finite-level variables s and t are sums of squared masses
at two successive levels, not the spectral parameter. -/
namespace PrimeEnergy

theorem level_one (p x : ℝ) (hp : 1 < p) (hx : x < 1) :
    (1-1/p)*x/(1-x) - 1/p = (x - 1/p)/(1-x) := by
  have h : p ≠ 0 := by linarith
  have h' : 1-x ≠ 0 := by linarith
  field_simp
  ring

theorem deeper (p x z : ℝ) (hp : 1 < p) (hx : x < 1) :
    (1-1/p)*z*(x/(1-x) - 1/(p-1)) =
      z*(x-1/p)/(1-x) := by
  have h : p ≠ 0 := by linarith
  have h' : 1-x ≠ 0 := by linarith
  have h'' : p-1 ≠ 0 := by linarith
  field_simp
  ring

theorem mass_factor (p x : ℝ) (hp : 1 < p) (hx : x < 1) :
    1 + (1-1/p)*x/(1-x) = (1-x/p)/(1-x) := by
  have h : p ≠ 0 := by linarith
  have h' : 1-x ≠ 0 := by linarith
  field_simp
  ring

theorem energy_step (p s t : ℝ) (hp : 1 < p) :
    ((1+p)*(t-s/p)/p)/(1-1/p^2) = t + (t-s)/(p-1) := by
  have h : p ≠ 0 := by linarith
  have h' : p-1 ≠ 0 := by linarith
  have h'' : p^2-1 ≠ 0 := by
    rw [show p^2-1=(p-1)*(p+1) by ring]
    exact mul_ne_zero h' (by linarith)
  have hn : 1-1/p^2 ≠ 0 := by
    field_simp
    exact div_ne_zero h'' (pow_ne_zero _ h)
  field_simp
  ring

theorem energy_first (p s : ℝ) (hp : 1 < p) :
    ((1+p)*s-1)/p/(1-1/p^2) = s + s/(p-1) - p/(p^2-1) := by
  have h : p ≠ 0 := by linarith
  have h' : p-1 ≠ 0 := by linarith
  have h'' : p^2-1 ≠ 0 := by
    rw [show p^2-1=(p-1)*(p+1) by ring]
    exact mul_ne_zero h' (by linarith)
  have hn : 1-1/p^2 ≠ 0 := by
    field_simp
    exact div_ne_zero h'' (pow_ne_zero _ h)
  field_simp
  ring

theorem move_root (a b L : ℝ) (h : a+b=1) :
    (b^2-a^2)*L = (-a)*L + b*L := by
  have e : b^2-a^2=b-a := by
    calc
      _ = (b-a)*(a+b) := by ring
      _ = b-a := by rw [h, mul_one]
  rw [e]
  ring

end PrimeEnergy
