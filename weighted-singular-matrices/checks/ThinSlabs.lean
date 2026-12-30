import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

noncomputable section
namespace ThinSlabs

/-- Solve for the two end columns, with residuals after
subtracting the effects of the middle columns. -/
theorem prescribe {a b c d v w : ℝ} (hd : a*d-b*c ≠ 0) :
    let x := (v*d-b*w)/(a*d-b*c)
    let y := (a*w-c*v)/(a*d-b*c)
    a*x+b*y=v ∧ c*x+d*y=w := by
  dsimp
  constructor
  · rw [← mul_div_assoc, ← mul_div_assoc, ← add_div]
    exact (div_eq_iff hd).2 (by ring)
  · rw [← mul_div_assoc, ← mul_div_assoc, ← add_div]
    exact (div_eq_iff hd).2 (by ring)

/-- A two-row exterior minor with the slow contracting coordinate
pays for the possible loss of the largest column scale. -/
theorem exterior {b1 bn l : ℝ} (hs : b1+bn ≤ 1) (hl : 0 ≤ l) :
    0 ≤ (1-bn)*l-b1*l := by
  linarith [mul_nonneg (sub_nonneg.mpr hs) hl]

/-- Every pair costs two positive-row constraints plus a
determinant. The count of admissible second vectors offsets one
constraint and the determinant, modulo the endpoint errors. -/
theorem total {l b t i j k count mass overlap : ℝ}
    (hc : (1+b)*l-i*t ≤ count)
    (hm : -(2+b)*l-j*t ≤ mass)
    (ho : overlap ≤ k*t) :
    -l-(i+j+k)*t ≤ count+mass-overlap := by
  linarith

/-- The factor left in a resolved rectangle after cancellation
of all unresolved row widths. -/
theorem rectangle (l r s loss err : ℝ) :
    (-r*l-(1-s)*l+err)-(-l-loss) = -(r-s)*l+err+loss := by ring

/-- Relative to an auxiliary contraction sigma, the new vector
is small from theta*t on. -/
theorem enter {sigma theta b t s : ℝ}
    (hb : 0 ≤ b) (h : theta*t ≤ s) :
    b*(sigma*t-s) ≤ -b*(theta-sigma)*t := by
  linarith [mul_le_mul_of_nonneg_left h hb]

/-- Upper coordinates of the previous vector stay small through
the handoff. -/
theorem leave {a u theta t s : ℝ}
    (ha : 0 ≤ a) (h : s ≤ theta*t) :
    a*s-u*t ≤ -(u-a*theta)*t := by
  linarith [mul_le_mul_of_nonneg_left h ha]

end ThinSlabs
