import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

namespace BoundaryResponse

/-- Selection counts: for a negative tilt one must use the lower
    bound on the number of visits, rather than the upper bound. -/
theorem signedCharge {z q m k margin : ℝ} (hq : q ≤ m)
    (hq0 : 0 ≤ q) (hm : m ≤ k*q + margin) (hm0 : 0 ≤ margin) :
    z*m ≤ max z (k*z)*q + |z| * margin := by
  rcases le_total z 0 with hz | hz
  · have h1 := mul_le_mul_of_nonpos_left hq hz
    have h2 := mul_le_mul_of_nonneg_right (le_max_left z (k*z)) hq0
    exact h1.trans (h2.trans (le_add_of_nonneg_right (mul_nonneg (abs_nonneg z) hm0)))
  · have h1 := mul_le_mul_of_nonneg_left hm hz
    have h2 := mul_le_mul_of_nonneg_right (le_max_right z (k*z)) hq0
    rw [abs_of_nonneg hz]
    linarith

/-- Two gluing steps, a free family, and a marker family for paper 56.
The gap is the surplus coefficient in units of log(1/Delta). -/
theorem markerGain {d N A c x y eps : ℝ}
    (he : A = 2*N + 2*d + eps)
    (h : 2*x + 2*y < c*eps) :
    0 < c*A - 2*c*N - 2*c*d - 2*x - 2*y := by
  rw [he]
  linarith

/-- In 59 the marker requires a deficit strip and small perturbations. -/
theorem strip {a b p w e : ℝ} (h : 0 < w)
    (hs : w ≤ b-a) (lower : a + (b-a)/3 ≤ p)
    (upper : p ≤ b - (b-a)/3) (err : |e| ≤ w/6) :
    a < p+e ∧ p+e < b := by
  have he := abs_le.mp err
  constructor <;> linarith [he.1,he.2]

/-- Crossing a finite-time threshold continuously requires a scale margin. -/
theorem radiusGuard {r u : ℝ} (hr : 0 < r) (hu : 0 < u) :
    r*(1-2*u)*(1+u) < r := by
  have h := mul_pos hr hu
  have f := mul_pos h hu
  linarith

/-- This bound uses a common normalization on both survivors.
    The second term is the error from the weakened comparison. -/
theorem pressureToMass {a b weaker loss penalty residual gain : ℝ}
    (h1 : a - penalty ≤ weaker + loss)
    (h2 : weaker ≤ b + residual)
    (h3 : gain ≤ a - b)
    (h4 : 2*(loss+residual) ≤ gain) :
    gain/2 ≤ penalty := by linarith

/-- Positive logarithmic weight after paying all per-marker losses. -/
theorem weightedBranch {logL H epsK e1 e2 : ℝ}
    (hl : H + epsK/2 ≤ logL)
    (he : 0 < epsK)
    (h1 : e1 ≤ 21*(epsK/400))
    (h2 : e2 ≤ 5*(epsK/400)) :
    epsK/3 < logL - H - e1 - e2 := by linarith

/-- The selected interval and its skipped suffix contain at most
    k+T actual violations. Includes the terminal boundary. -/
theorem disjointSkip {i k T L j : ℕ} (hitFits : i+k ≤ L)
    (next : i+k+T ≤ j) :
    i+k ≤ j-T ∧ i+k ≤ L := by omega

/-- At the first disagreement the common interval is a prefix
    of the earlier second piece and a suffix of the later first. -/
theorem switchWindow {l l' T L J : ℕ} (hs : l+T+J ≤ l')
    (hlo : L ≤ l) (hhi : l' ≤ 2*L) :
    2*T+l+J ≤ T+l' ∧ T+l' ≤ 2*T+l+2*L ∧
    T+l'-(2*T+l) = l'-l-T ∧ T+l'-(2*T+l) ≤ L := by omega

end BoundaryResponse
