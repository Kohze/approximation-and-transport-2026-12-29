import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination

/-! Algebraic checks for the projective and local arguments.
All signs of the determinant are permitted. Descent, measure
limits and the passage to the Schwarzian are separate arguments. -/
namespace CuspAlgebra

noncomputable def mob (a b c d x : ℝ) : ℝ := (a*x + b)/(c*x+d)

theorem mobius_difference (a b c d x y : ℝ)
    (hx : c*x + d ≠ 0) (hy : c*y + d ≠ 0) :
    mob a b c d x - mob a b c d y =
      (a*d-b*c)*(x-y)/((c*x+d)*(c*y+d)) := by
  unfold mob
  rw [div_sub_div _ _ hx hy]
  congr 1
  ring

/-- p,q and the transformed denominator are signed.
The square is independent of the sign choice for a reduced pair. -/
theorem reduced_error (a b c d p q x k : ℝ)
    (hq : q ≠ 0) (hk : k ≠ 0)
    (hx : c*x+d ≠ 0) (hr : c*p+d*q ≠ 0) :
    ((c*p+d*q)/k)^2 * (mob a b c d x - (a*p+b*q)/(c*p+d*q)) =
      (a*d-b*c)/k^2 * (q*(q*x-p)) * ((c*(p/q)+d)/(c*x+d)) := by
  unfold mob
  field_simp
  ring

theorem divisor_first (a b c d p q : ℤ) :
    d*(a*p+b*q)-b*(c*p+d*q) = (a*d-b*c)*p := by ring

theorem divisor_second (a b c d p q : ℤ) :
    a*(c*p+d*q)-c*(a*p+b*q) = (a*d-b*c)*q := by ring

/-- Multiplication of an ordinary cubic Taylor jet by a linear
denominator gives the displayed coefficients of orders two and three. -/
theorem jet (f u v w m t : ℝ) :
    (1+m*t)*(f + u*t + v*t^2/2 + w*t^3/6) =
      f + (u+m*f)*t + (v/2+m*u)*t^2 +
      (w/6+m*v/2)*t^3 + m*w*t^4/6 := by ring

theorem obstruction (u v w m : ℝ) :
    12*u*(w/6+m*v/2) - 6*v*(v/2+m*u) = 2*u*w - 3*v^2 := by ring

theorem zero_schwarzian_numerator (u v w m : ℝ)
    (h2 : v/2+m*u = 0) (h3 : w/6+m*v/2 = 0) :
    2*u*w-3*v^2 = 0 := by
  rw [← obstruction u v w m, h2, h3]
  ring

/-- Scalar commutant when the two matrices have independent
off-diagonal pairs. The general centralizer argument is in the text. -/
theorem centralizer (a b c d x y z u v w : ℝ)
    (h₁ : b*z=c*y) (h₂ : b*w=c*v)
    (h₃ : (a-d)*y=b*x) (h₄ : (a-d)*v=b*u)
    (hind : y*w-z*v ≠ 0) :
    b = 0 ∧ c = 0 ∧ a = d := by
  have hb : b = 0 := by
    apply (mul_eq_zero.mp (show b*(y*w-z*v)=0 by
      linear_combination y*h₂ - v*h₁)).resolve_right hind
  have hc : c = 0 := by
    apply (mul_eq_zero.mp (show c*(y*w-z*v)=0 by
      linear_combination z*h₂ - w*h₁)).resolve_right hind
  have ha : a-d = 0 := by
    rw [hb, zero_mul] at h₃ h₄
    apply (mul_eq_zero.mp (show (a-d)*(y*w-z*v)=0 by
      linear_combination w*h₃ - z*h₄)).resolve_right hind
  exact ⟨hb,hc,sub_eq_zero.mp ha⟩

end CuspAlgebra
