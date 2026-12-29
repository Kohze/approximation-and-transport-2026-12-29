import Mathlib.Topology.MetricSpace.HausdorffDimension
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.GCongr
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum

/-!
Critical Hausdorff measure from sparse levels. The interval mass input
is stated using diameters, allowing subsets of intervals as well.
Index n labels the parent level. C n includes the next level constant.
-/
open Set MeasureTheory Filter Metric
open scoped ENNReal NNReal Topology
noncomputable section
namespace ExactMixed.Critical

structure Data (μ : Measure ℝ) (s : ℝ) where
  L : ℕ → ℝ
  C : ℕ → ℝ
  d : ℕ → ℝ
  pos : ∀ n, 0 < L n
  one : ∀ n, L n ≤ 1
  down : Antitone L
  small : Tendsto L atTop (𝓝 0)
  cpos : ∀ n, 0 < C n
  dpos : ∀ n, 0 ≤ d n
  scale : ∀ n : ℕ, 0 < n → (n:ℝ) * C n * d n / L n ≤ (L (n+1))^s
  parent : ∀ n : ℕ, 0 < n → ∀ U : Set ℝ, ∀ r : ℝ, L (n+1) ≤ r → r ≤ L n →
    ediam U ≤ ENNReal.ofReal r →
    ∃ m : ℝ, 0 ≤ m ∧ m ≤ 1 ∧ (n:ℝ)*m*C n ≤ (L n)^s ∧
       μ U ≤ ENNReal.ofReal (m*C n*(r+d n)/L n)

variable {μ : Measure ℝ} {s : ℝ}

/-- The two contributions use different bounds for the same parent mass. -/
theorem estimate (D : Data μ s) (hs : 0 ≤ s) (hs1 : s ≤ 1)
    {n : ℕ} (hn : 0 < n) (U : Set ℝ) {r : ℝ} (hl : D.L (n+1) ≤ r)
    (hu : r ≤ D.L n) (hd : ediam U ≤ ENNReal.ofReal r) :
    (n:ℝ≥0∞) * μ U ≤ ENNReal.ofReal (2*r^s) := by
  obtain ⟨m,hm,hm1,hmass,hval⟩ := D.parent n hn U r hl hu hd
  have hr : 0 < r := (D.pos _).trans_le hl
  have hc := D.cpos n
  have hp := D.pos n
  have ht := D.dpos n
  have ht₁ : (n:ℝ)*m*D.C n*r/D.L n ≤ r^s := by
    calc
      _ ≤ (D.L n)^s*r/D.L n := by gcongr
      _ = (D.L n)^(s-1)*r := by rw [Real.rpow_sub_one hp.ne']; ring
      _ ≤ r^(s-1)*r := by
        exact mul_le_mul_of_nonneg_right
          (Real.rpow_le_rpow_of_nonpos hr hu (by linarith)) hr.le
      _ = r^s := by rw [Real.rpow_sub_one hr.ne']; field_simp
  have ht₂ : (n:ℝ)*m*D.C n*D.d n/D.L n ≤ r^s := by
    calc
      _ ≤ (n:ℝ)*1*D.C n*D.d n/D.L n := by gcongr
      _ = (n:ℝ)*D.C n*D.d n/D.L n := by ring
      _ ≤ (D.L (n+1))^s := D.scale n hn
      _ ≤ r^s := Real.rpow_le_rpow (D.pos _).le hl hs
  refine (mul_le_mul_right hval (n:ℝ≥0∞)).trans ?_
  rw [← ENNReal.ofReal_natCast, ← ENNReal.ofReal_mul (Nat.cast_nonneg _)]
  apply ENNReal.ofReal_le_ofReal
  calc
    _ = (n:ℝ)*m*D.C n*r/D.L n + (n:ℝ)*m*D.C n*D.d n/D.L n := by ring
    _ ≤ _ := by linarith

theorem null_diameter (D : Data μ s) (hs : 0 ≤ s) (hs1 : s ≤ 1)
    {U : Set ℝ} (he : ediam U = 0) : μ U = 0 := by
  have hb (n : ℕ) (hn : 0 < n) : (n:ℝ≥0∞)*μ U ≤ 2 := by
    have h := estimate D hs hs1 hn U (r := D.L (n+1)) le_rfl
      (D.down (Nat.le_succ n)) (by rw [he]; exact bot_le)
    have hl := Real.rpow_le_one (D.pos (n+1)).le (D.one (n+1)) hs
    exact h.trans ((ENNReal.ofReal_le_ofReal (show 2*D.L (n+1)^s ≤ (2:ℝ)
      by linarith)).trans (by norm_num))
  have hf : μ U ≠ ∞ := by
    have h := hb 1 (by decide)
    simp only [Nat.cast_one,one_mul] at h
    exact (h.trans_lt (by norm_num)).ne
  by_contra hn
  have hp := ENNReal.toReal_pos hn hf
  obtain ⟨n,hn'⟩ := exists_nat_gt (2/(μ U).toReal)
  have hn0 : 0 < n := by exact_mod_cast (show (0:ℝ) < n from lt_trans (by positivity) hn')
  have hu := ENNReal.toReal_mono (by norm_num : (2:ℝ≥0∞) ≠ ∞) (hb n hn0)
  rw [ENNReal.toReal_mul, ENNReal.toReal_natCast] at hu
  norm_num at hu
  exact (not_lt.mpr hu) ((div_lt_iff₀ hp).mp hn')

private theorem at_scale (D : Data μ s) (hs : 0 ≤ s) (hs1 : s ≤ 1)
    (N : ℕ) (hN : 0 < N) (U : Set ℝ)
    (hd : ediam U ≤ ENNReal.ofReal (D.L (2*N))) :
    (N:ℝ≥0∞)*μ U ≤ ediam U ^ s := by
  by_cases hu : ediam U = 0
  · rw [null_diameter D hs hs1 hu,mul_zero]
    exact bot_le
  have hf := (hd.trans_lt ENNReal.ofReal_lt_top).ne
  let r := (ediam U).toReal
  have hr : 0 < r := ENNReal.toReal_pos hu hf
  have hr' : r ≤ D.L (2*N) := by
    simpa [r,ENNReal.toReal_ofReal (D.pos _).le] using
      ENNReal.toReal_mono ENNReal.ofReal_ne_top hd
  have hex : ∃ j, D.L j < r := (D.small.eventually (gt_mem_nhds hr)).exists
  let j := Nat.find hex
  have hj : D.L j < r := Nat.find_spec hex
  have hnj : 2*N < j := lt_of_not_ge (fun h => hj.not_ge (hr'.trans (D.down h)))
  let n := j - 1
  have hnj' : n + 1 = j := by unfold n; omega
  have hn : 2*N ≤ n := by unfold n; omega
  have hl : D.L (n+1) ≤ r := by rw [hnj']; exact hj.le
  have ha : r ≤ D.L n := le_of_not_gt (Nat.find_min hex (show n < Nat.find hex from
    show n < j by omega))
  have hc : ENNReal.ofReal r = ediam U := ENNReal.ofReal_toReal hf
  have hb := estimate D hs hs1 (n:=n) (by omega) U hl ha hc.ge
  rw [ENNReal.ofReal_mul (by norm_num : (0:ℝ) ≤ 2), ← ENNReal.ofReal_rpow_of_pos hr,
    hc] at hb
  norm_num at hb
  have h' : (2:ℝ≥0∞)*((N:ℝ≥0∞)*μ U) ≤ 2*ediam U^s := by
    rw [← mul_assoc]
    exact le_trans (mul_le_mul_left (by exact_mod_cast hn) _) hb
  exact (ENNReal.mul_le_mul_iff_right (by norm_num : (2:ℝ≥0∞) ≠ 0) (by norm_num)).mp h'

theorem critical_mass {s : ℝ≥0} (D : Data μ (s:ℝ)) (hs : (s:ℝ) ≤ 1)
    (E : Set ℝ) (hE : μ E = 1) : μH[(s:ℝ)] E = ∞ ∧ (s:ℝ≥0∞) ≤ dimH E := by
  have h (N : ℕ) (hN : 0 < N) : (N:ℝ≥0∞) ≤ μH[(s:ℝ)] E := by
    have hle : (N:ℝ≥0∞) • μ ≤ μH[(s:ℝ)] := by
      refine Measure.le_hausdorffMeasure _ _ (ENNReal.ofReal (D.L (2*N)))
        (ENNReal.ofReal_pos.mpr (D.pos _)) ?_
      intro U hu
      rw [Measure.smul_apply, smul_eq_mul]
      exact at_scale D s.coe_nonneg hs N hN U hu
    have hh := hle E
    simpa [Measure.smul_apply, smul_eq_mul, hE] using hh
  have ht : μH[(s:ℝ)] E = ∞ := by
    by_contra hn
    obtain ⟨n,hn'⟩ := exists_nat_gt (μH[(s:ℝ)] E).toReal
    have hpos : 0 < n := by exact_mod_cast lt_of_le_of_lt ENNReal.toReal_nonneg hn'
    have hcontra := ENNReal.toReal_mono hn (h n hpos)
    rw [ENNReal.toReal_natCast] at hcontra
    exact hn'.not_ge hcontra
  exact ⟨ht,le_dimH_of_hausdorffMeasure_eq_top ht⟩

#print axioms estimate
#print axioms critical_mass
end ExactMixed.Critical
