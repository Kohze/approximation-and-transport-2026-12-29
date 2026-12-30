import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace DigitArithmetic

theorem twoBranches (x y r s : ℝ) :
    (s*(2*s+1)*y^2*x^2+2*(2*s+1)*x*y*r+r^2) +
    (s*(2*s+1)*(1-y)^2*x^2-2*(2*s+1)*x*(1-y)*r+r^2)
      = s*(2*s+1)*(y^2+(1-y)^2)*x^2-2*(2*s+1)*x*(1-2*y)*r+2*r^2 := by
  ring

theorem pairedDerivative (s x y r : ℝ) :
    (-2*s*y*x-r)+(-2*s*(1-y)*x+r) = -2*s*x := by ring

theorem minors (p q x y a b c d t : ℝ) :
    (p*x*t+a)*(q*y*t+d)-(p*y*t+b)*(q*x*t+c)
    = a*d-b*c + (p*x*d+q*y*a-p*y*c-q*x*b)*t := by ring

theorem constantCoefficient (A g b l : ℝ) :
    A*(2*A*(l+1)-3/2 - 2*A*(g-b)) =
    2*A^2*l + 2*A^2*(1-g+b) - 3*A/2 := by ring

theorem sixthCorrection (m u v : ℝ) :
    -2*m*v^2*u^4+(1*2-1*(1/3))*m*v^2*u^4 = -(m/3)*v^2*u^4 := by ring

theorem branchPoint (z w : ℝ) (hw : 2*w*z=1) :
    2*w*z^2=z := by
  calc
    _ = (2*w*z)*z := by ring
    _ = z := by rw [hw, one_mul]

theorem triangle (i j k l : ℕ) (h : i < k) (g : j < l) :
    i+j+2 ≤ i+k+j+l := by omega

end DigitArithmetic
