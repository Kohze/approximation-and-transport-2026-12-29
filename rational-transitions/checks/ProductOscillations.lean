import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring

namespace ProductOscillations

theorem singleMinusModel (D H B R t : ℝ) :
   (2*(1/2-D*H)+R+2*B/3+3*(5/4-t^3/3))
   -(-t^3+1/2+2*B/3+15/4)
   = R-2*D*H+1/2 := by ring

theorem hub (D x y : ℝ) :
   (D+x-1/2)*(D+y-1/2)-D^2 =
     D*(x+y-1)+(x-1/2)*(y-1/2) := by ring

theorem pairDerivative (x y r : ℝ) :
    (-2*y*(x-1/2)+r)+(x-1/2) =
     -2*(y-1/2)*(x-1/2)+r := by ring

theorem pressure (D H R : ℝ) :
    -(R-2*D*H+1/2)+(-2*D*H+1/2) = -R := by ring

theorem conditionalMoments (x t : ℝ) :
    ((1+x)^2-t^2)/2 + ((1+x)^2-t^2)/2 =
      (x^2-1/3)+2*(x-1/2)+7/3-t^2 := by ring

theorem squareIncrement (a z : ℝ) :
    (a+z)^2-a^2=2*z*a+z^2 := by ring

theorem triangular (x r : ℝ) :
    ((2*r)^2-(2*r-x)^2)/8=x*r/2-x^2/8 := by ring

end ProductOscillations
