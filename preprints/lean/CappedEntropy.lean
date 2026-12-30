import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/- The sharp capped simplex coefficient at p+1 is always strictly
smaller than twice the unrestricted coefficient at p. The proof
is valid for p=2,3,4 and all real p >= 5. -/
namespace CappedEntropy
open Real

noncomputable def cap (p : ℝ) : ℝ :=
  2 * p * (p+1) / (p-1)^2 * log ((p+1)^2/(4*p))
noncomputable def free (p : ℝ) : ℝ :=
  (p-1)/(p-2)*log (p-1)

theorem at_two : cap 2 < 2 := by
  have h := Real.log_le_sub_one_of_pos (show (0:ℝ) < 9/8 by norm_num)
  unfold cap
  norm_num at h ⊢
  linarith

theorem at_three : cap 3 < 2 * free 3 := by
  have h := Real.log_lt_log (show (0:ℝ) < (4/3)^3 by norm_num)
    (show (4/3:ℝ)^3 < 2^2 by norm_num)
  rw [Real.log_pow, Real.log_pow] at h
  unfold cap free
  norm_num at h ⊢
  linarith

theorem at_four : cap 4 < 2 * free 4 := by
  have h := Real.log_lt_log (show (0:ℝ) < (25/16)^2 by norm_num)
    (show (25/16:ℝ)^2 < 3 by norm_num)
  rw [Real.log_pow] at h
  have h' := Real.log_pos (show (1:ℝ) < 3 by norm_num)
  unfold cap free
  norm_num at h ⊢
  linarith

theorem large (p : ℝ) (hp : 5 ≤ p) : cap p < 2 * free p := by
  have hp0 : 0 < p := by linarith
  have hp1 : 0 < p-1 := by linarith
  have hp2 : 0 < p-2 := by linarith
  have ha := Real.log_le_sub_one_of_pos (show (0:ℝ) < 1 / 2 by norm_num)
  rw [Real.log_div one_ne_zero (by norm_num), Real.log_one] at ha
  have hb : (1:ℝ)/2 ≤ log 2 := by linarith
  have hc := Real.log_le_sub_one_of_pos (show 0 < (p-1)/2^2 by positivity)
  rw [Real.log_div hp1.ne' (by norm_num), Real.log_pow] at hc
  norm_num at hc
  have hd : 2 * log (p-1) < p * log 2 := by
    nlinarith [mul_nonneg (show 0 ≤ p-4 by linarith) (sub_nonneg.mpr hb)]
  have he : (p+1)^2/(4*p) < (p-1)/2 := by
    rw [div_lt_div_iff₀ (by positivity) (by norm_num)]
    nlinarith [sq_nonneg (p-5)]
  have hf := Real.log_lt_log (by positivity) he
  rw [Real.log_div hp1.ne' (by norm_num)] at hf
  have hg : p * log ((p+1)^2/(4*p)) < (p-2)*log (p-1) := by
    linarith [mul_lt_mul_of_pos_left hf hp0]
  have hh : (p+1)*(p-2)^2 < (p-1)^3 := by
    nlinarith
  have hi := Real.log_pos (show 1 < p-1 by linarith)
  unfold cap free
  field_simp
  rw [mul_comm (4:ℝ) p] at hg
  linarith [mul_lt_mul_of_pos_right hg (show 0 < (p+1)*(p-2) by positivity),
    mul_lt_mul_of_pos_right hh hi]

/-- At every vertex strictly below a minimizing root, mass at
most one half and the unrestricted bound give a positive surplus
whenever the split has a nonzero squared deviation. -/
theorem child {m v D k c : ℝ} (hm : 0 < m) (hm' : m ≤ 1/2)
    (hv : 0 < v) (hk : 0 < k) (hc : k < 2*c) (hd : c*v ≤ D) :
    k*m^2*v < m*D := by
  have h : k*m < c := by nlinarith
  have g : k*m*v < D := (mul_lt_mul_of_pos_right h hv).trans_le hd
  linarith [mul_lt_mul_of_pos_left g hm]

end CappedEntropy
