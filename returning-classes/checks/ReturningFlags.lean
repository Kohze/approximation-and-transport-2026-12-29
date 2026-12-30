import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

noncomputable section
namespace ReturningFlags

/-- A compactness argument for directions reduced to scalars.
The extreme loss set includes a root of speed c-b. Replacing
that root by c-a improves the sum by b-a. Here L is the sum
of the k largest speeds and Q the original loss. -/
theorem gain {a b c L Q D N k Y : ℝ} (hab : a < b) (hbc : b < c)
    (subset : Q-(c-b)+(c-a) ≤ L)
    (slope : (D-Q)-(D-L) ≤ (c-a)*(Y-(N-k))) :
    N-k+(b-a)/(c-a) ≤ Y := by
  have H := sub_pos.mpr (hab.trans hbc)
  have he : (b-a)/(c-a) ≤ Y-(N-k) := by
    rw [div_le_iff₀ H]
    linarith
  linarith

/-- Explicit scale choice for the ordinary covering estimate. -/
theorem scale {a b c d n R : ℝ} (ha : a < 0) (hn : 0 < n)
    (hab : a < b) (hbc : b < c) (hd : 0 < d)
    (hr : ((-n*a)*(c-a)/(b-a)-a)/d < R) :
    0 < d*R+a ∧ (-n*a)/(d*R+a) < (b-a)/(c-a) := by
  have hx := (div_lt_iff₀ hd).mp hr
  have h1 := sub_pos.mpr hab
  have h2 := sub_pos.mpr (hab.trans hbc)
  have h3 : 0 < -n*a := mul_pos_of_neg_of_neg (neg_neg_of_pos hn) ha
  have h4 := div_pos (mul_pos h3 h2) h1
  have h5 : 0 < d*R+a := by linarith
  refine ⟨h5,?_⟩
  rw [div_lt_div_iff₀ h5 h2]
  have h6 : (-n*a)*(c-a)/(b-a) < d*R+a := by linarith
  linarith [(div_lt_iff₀ h1).mp h6]

/-- At the end of the middle phase, the excess over the limiting
initial-loss ratio is controlled by one term. -/
theorem fraction {r q l : ℝ} (hr : 0 < r) (hq : 0 < q)
    (hl : 2*(1+r) ≤ l) :
    (r*q/(l-1)+r*q)/(1+r) < q := by
  have h1 : 0 < 1+r := by linarith
  have h2 : 0 < l-1 := by linarith
  have h3 : r*q/(l-1) < q := by
    rw [div_lt_iff₀ h2]
    linarith [mul_pos (show 0 < l-1-r by linarith) hq]
  rw [div_lt_iff₀ h1]
  linarith

/-- A single low coordinate suffices to solve one of the high-row
equations with a controlled correction in the associated column. -/
theorem repair {p x v e m : ℝ} (hm : 0 < m) (hp : m ≤ |p|)
    (h : |p*x+v| ≤ e) : ∃ y, p*y+v=0 ∧ |y-x| ≤ e/m := by
  have pos := hm.trans_le hp
  have hn : p ≠ 0 := abs_pos.mp pos
  refine ⟨x-(p*x+v)/p,?_,?_⟩
  · rw [mul_sub,mul_div_cancel₀ _ hn]
    ring
  · rw [sub_right_comm,sub_self,zero_sub,abs_neg,abs_div]
    exact div_le_div₀ (le_trans (abs_nonneg _) h) h hm hp

end ReturningFlags
