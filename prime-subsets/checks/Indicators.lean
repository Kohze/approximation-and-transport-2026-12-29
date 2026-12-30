import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

noncomputable section
namespace Indicators

/-- Deleting all entries whose cost falls by over e. -/
theorem reference {e loss mass : ℝ} (he : 0 < e)
    (hu : loss ≤ e*e) (hl : e*mass ≤ loss) :
    mass ≤ e :=
  le_of_mul_le_mul_left (hl.trans hu) he

theorem competitor {loss mass e : ℝ} (he : 0 ≤ e)
    (hm : 0 ≤ mass) (hl : loss ≤ mass + e*(1-mass)) :
    loss ≤ mass + e := by
  linarith [mul_nonneg he hm]

theorem cost_bound {a t d e b h : ℝ}
    (h1 : t+1-d-e ≤ a+b) (h2 : h ≤ 1-b+e) :
    h ≤ a+d-t+2*e := by linarith

theorem compare (a u d t : ℝ) :
    (1+u+d-t)*(1+a)-(1+a+d-t)*(1+u) = (u-a)*(t-d) := by
  ring

theorem realized (t u d l : ℝ) :
    (t+l) - (u+(1-(d+u-t))*l) =
    d - (d+u-t)*(1-l) := by ring

end Indicators
