import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-!
Cost of approaching a tight adjacent inequality.
At cut i let s be the lower prefix, y the next coordinate and q the
total. The relation below allows a complete run inside that prefix
as one lower move. During a run outside it y can increase by any
amount e between zero and the total growth h.
-/

noncomputable section
namespace FiniteTail

def gap (i U : ℝ) (q s y : ℝ) := i * (U*s-q) + (i*y-s)
def factor (i U : ℝ) := i*(U-1)

inductive Path (i U : ℝ) : ℕ → ℝ → ℝ → ℝ → ℝ → ℝ → ℝ → Prop where
  | stop (q s y : ℝ) : Path i U 0 q s y q s y
  | lower {n : ℕ} {q s y h Q S Y : ℝ}
      (budget : q ≤ U*s) (order : s+h ≤ i*y)
      (rest : Path i U n (q+h) (s+h) y Q S Y) :
      Path i U (n+1) q s y Q S Y
  | upper {n : ℕ} {q s y h e Q S Y : ℝ}
      (speed : e ≤ h)
      (rest : Path i U n (q+h) s (y+e) Q S Y) :
      Path i U n q s y Q S Y

/-- Prefix growth after n lower runs is bounded by a geometric sum. -/
theorem geometric {i U q s y Q S Y : ℝ} {n : ℕ}
    (hi : 0 < i) (ha : 1 < factor i U) (path : Path i U n q s y Q S Y) :
    (factor i U-1)*(S-s) + gap i U q s y ≤ (factor i U)^n * gap i U q s y := by
  induction path with
  | stop => simp
  | @lower n q s y h Q S Y budget order rest ih =>
    have hb : gap i U (q+h) (s+h) y ≤ factor i U * gap i U q s y := by
      have hh : h ≤ gap i U q s y := by
        unfold gap
        linarith [mul_nonneg hi.le (sub_nonneg.mpr budget)]
      have hm := mul_le_mul_of_nonneg_left hh (sub_nonneg.mpr ha.le)
      unfold gap factor at *
      linarith
    have he : gap i U (q+h) (s+h) y = gap i U q s y + (factor i U-1)*h := by
      unfold gap factor
      ring
    rw [pow_succ, mul_assoc]
    refine le_trans ?_ (mul_le_mul_of_nonneg_left hb (pow_nonneg (by linarith) n))
    rw [he] at ih
    rw [he]
    linarith
  | @upper n q s y h e Q S Y speed rest ih =>
    have hb : gap i U (q+h) s (y+e) ≤ gap i U q s y := by
      unfold gap
      linarith [mul_nonneg hi.le (sub_nonneg.mpr speed)]
    have hp : 1 ≤ (factor i U)^n := one_le_pow₀ ha.le
    linarith [mul_nonneg (sub_nonneg.mpr hp) (sub_nonneg.mpr hb)]

/-- Quantitative lower bound for the number of lower runs in a dilation.
U and V are the maxima of q/S_i and q/S_(i+1), respectively.
The period starts at a maximum of the second ratio. -/
theorem peak_bound {i U V L q s y Q Y : ℝ} {n : ℕ}
    (hi : 0 < i) (hv : 1 ≤ V) (ha : 1 < factor i U)
    (hs : 0 < s) (hord : s ≤ i*y) (peak : q = V*(s+y))
    (path : Path i U n q s y Q (L*s) Y) :
    (L-1)*(factor i U-1) ≤ (i*U-(i+1)*V)*((factor i U)^n-1) := by
  have hb : gap i U q s y ≤ (i*U-(i+1)*V)*s := by
    unfold gap
    rw [peak]
    linarith [mul_nonneg (sub_nonneg.mpr hv) (sub_nonneg.mpr hord)]
  have he := geometric hi ha path
  have hp : 1 ≤ (factor i U)^n := one_le_pow₀ ha.le
  apply le_of_mul_le_mul_right _ hs
  linarith [mul_le_mul_of_nonneg_left hb (sub_nonneg.mpr hp)]

theorem strict_adjacent {i U V L q s y Q Y : ℝ} {n : ℕ}
    (hi : 0 < i) (hv : 1 ≤ V) (ha : 1 < factor i U) (hl : 1 < L)
    (hs : 0 < s) (hord : s ≤ i*y) (peak : q = V*(s+y))
    (path : Path i U n q s y Q (L*s) Y) : (i+1)*V < i*U := by
  have h := peak_bound hi hv ha hs hord peak path
  have hp : 0 < (L-1)*(factor i U-1) := mul_pos (sub_pos.mpr hl) (sub_pos.mpr ha)
  have hn : 0 ≤ (factor i U)^n-1 := sub_nonneg.mpr (one_le_pow₀ ha.le)
  exact sub_pos.mp (pos_of_mul_pos_left (hp.trans_le h) hn)

#print axioms geometric
#print axioms peak_bound
#print axioms strict_adjacent
end FiniteTail
