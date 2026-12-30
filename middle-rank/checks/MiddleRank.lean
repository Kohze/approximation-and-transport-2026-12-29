import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

noncomputable section
namespace MiddleRank

/-- Both sides of the intersection-sum inequality are strictly
below the middle in their respective normalized ranks. -/
theorem rank_gap (m n j : ℝ) (hm : 0 < m) (hn : 0 < n) (hj : 0 < j) :
    (m-j)*n+(n-j)*m < 2*(m*n) := by
  linarith [mul_pos hj hm,mul_pos hj hn]

/-- If two distinct rational planes with large heights can
compete under bounded transformations, the maximum squared is
bounded by the intersecting and joined heights up to distortion. -/
theorem competing {a b k i s : ℝ}
    (ha : 0 ≤ a) (hk : 0 ≤ k) (hc : a ≤ k*b)
    (hsub : a*b ≤ i*s) :
    a*a ≤ k*(i*s) := by
  calc
    _ ≤ a*(k*b) := mul_le_mul_of_nonneg_left hc ha
    _ = k*(a*b) := by ring
    _ ≤ _ := mul_le_mul_of_nonneg_left hsub hk

/-- The linear contamination of the two vector sums by the
middle height can be absorbed without enlarging the drift by
more than three. The two sublinear error terms have already
been bounded by small multiples and constants. -/
theorem absorb {s m s' m' u c k b : ℝ}
    (hm : 0 ≤ m) (hu : 0 ≤ u) (hk : 0 ≤ k)
    (h1 : s' ≤ u*s+c*m+u*s+b) (h2 : k*m' ≤ k*(u*m)+u*s+b)
    (hw : c ≤ u*k) :
    s'+k*m' ≤ 3*u*(s+k*m)+2*b := by
  linarith [mul_le_mul_of_nonneg_right hw hm,mul_nonneg (mul_nonneg hu hk) hm]

/-- Add a constant to the drift function so the conditional
expectation grows by a fixed factor even on a missed visit. -/
theorem base_step {a b u c : ℝ}
    (ha : 0 ≤ a) (hu : u ≤ 1)
    (h : b ≤ u*a+c) : b+c ≤ 2*(a+c) := by
  linarith [mul_le_mul_of_nonneg_right hu ha]

theorem cusp_step {a b u c : ℝ}
    (hu : 0 ≤ u) (hc : 0 ≤ c)
    (h : b ≤ u*a+c) (hh : 2*c ≤ u*a) :
    b+c ≤ 2*u*(a+c) := by
  linarith [mul_nonneg hu hc]

/-- Ordinary subdivision after the anisotropic volume bound. -/
theorem cover (m n rate M t : ℝ) :
    ((m+n)-rate)*t+(m*n*M-(m+n))*t =
    (m*n*M-rate)*t := by ring

end MiddleRank
