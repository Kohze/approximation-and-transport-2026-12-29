import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring

namespace DimensionIncrements

theorem wordDenominator (A B r t d : ℝ) :
    A*B + r*B + t*A + (r*t+d) = (A+r)*(B+t)+d := by ring

theorem priceDifference (v u D H B R t : ℝ) :
    (2*u*v*(1/2-D*H)+v^2*R + 2*u*v*B/3+u^2*(15/4-t^3)) -
    (u*v*(1/2+2*B/3)+u^2*(15/4-t^3)) =
      v^2*R+u*v*(1/2-2*D*H) := by ring

theorem secondCancellation (u v C R : ℝ) :
    -u*v*(v^2*R+u*v*C)+(u*v)^2*C = -u*v^3*R := by ring

theorem fourthFactor (x : ℝ) :
    (1+2*x)^4-(1+8*x) = x^2*(24+32*x+16*x^2) := by ring

theorem typical (A L : ℝ) :
    4*A^2*(1/2)*(L/2)^2=A^2/2*L^2 := by ring

theorem mass (x y : ℝ) :
    (x+y)^2-x^2=2*x*y+y^2 := by ring

theorem localSeries (x y : ℝ) :
    (1+x*y)*(1-x*y)=1-x^2*y^2 := by ring

end DimensionIncrements
