import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

noncomputable section
namespace TwoEntries

/-- Two strip normals control the free coordinate. -/
theorem transverse {x y u v s t : ℝ} (h1 : |x+u*y| ≤ s)
    (h2 : |x+v*y| ≤ t) : |u-v| * |y| ≤ s+t := by
  rw [← abs_mul,show (u-v)*y=x+u*y-(x+v*y) by ring]
  exact (abs_sub _ _).trans (add_le_add h1 h2)

theorem spread {b c l k : ℝ} (h : k=(b-c)*l) :
    b*l-k=c*l := by rw [h]; ring

/-- When the first two free entries are in one row. -/
theorem horizontal (A b c l : ℝ) :
   ((A+b)-(1-A))*l+c*l = ((A+b)+(A+c)-1)*l := by ring

/-- When the first two free entries are in a column. -/
theorem vertical (A b l : ℝ) :
   2*b*l = ((A+b)+(1-A+b)-1)*l := by ring

theorem scales {M N r s u : ℝ} (hs : M*s=r) (hu : N*u=r)
    (D m t : ℝ) :
    -(D-1)*t + (D-M-N)*t - (m-2)*r + (M+N-1)*(t-u) =
    -m*r+s+(1-M)*(u-s) := by
  linarith

theorem coarse {M N : ℝ} (a : ℝ) :
    (M-1)*a-(M+N-1)*a = -N*a := by ring

theorem upper (M N D m : ℝ) :
    D-1+((m-1)*N-(D-M)) = (m-1)*N-(1-M) := by ring

end TwoEntries
