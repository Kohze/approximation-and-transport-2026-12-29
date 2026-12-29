import Mathlib.Topology.MetricSpace.HausdorffDimension
import Mathlib.MeasureTheory.Measure.Lebesgue.Basic
import Mathlib.Analysis.PSeries
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.GCongr
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum

/-!
Hausdorff upper bounds for dyadic rational approximations whose denominators
are divisible by a specified integer at each scale. Limsup membership can
hold along different sequences of scales for different points.
-/
open Set MeasureTheory Filter Metric
open scoped ENNReal NNReal Topology
noncomputable section
namespace ExactMixed.Covering

private theorem finite_cost {E : Set ℝ} (I : ℕ → Type) [∀ n, Fintype (I n)]
    (U : ∀ n, I n → Set ℝ) (s : ℝ≥0) (r : ℕ → ℝ)
    (hr : ∀ n, 0 < r n) (ha : Antitone r) (ht : Tendsto r atTop (𝓝 0))
    (hd : ∀ n i, ediam (U n i) ≤ ENNReal.ofReal (r n))
    (hc : ∀ x ∈ E, ∀ n, ∃ m ≥ n, ∃ i, x ∈ U m i)
    (hs : Summable (fun n => (Fintype.card (I n):ℝ)*(r n)^(s:ℝ))) :
    μH[(s:ℝ)] E ≠ ∞ := by
  let V (n : ℕ) (p : Σ j, I (n+j)) := U (n+p.1) p.2
  have ht' : Tendsto (fun n => ENNReal.ofReal (r n)) atTop (𝓝 0) := by
    simpa using ENNReal.tendsto_ofReal ht
  have hcov (n) : E ⊆ ⋃ p, V n p := by
    intro x hx
    obtain ⟨m,hm,i,hi⟩ := hc x hx n
    obtain ⟨j,rfl⟩ := Nat.exists_eq_add_of_le hm
    exact mem_iUnion.mpr ⟨⟨j,i⟩,hi⟩
  have hdiam (n) (p : Σ j, I (n+j)) : ediam (V n p) ≤ ENNReal.ofReal (r n) :=
    (hd _ _).trans (ENNReal.ofReal_le_ofReal (ha (Nat.le_add_right n p.1)))
  have hb := Measure.hausdorffMeasure_le_liminf_tsum (s:ℝ) E _ ht' V
    (Eventually.of_forall hdiam) (Eventually.of_forall hcov)
  apply ne_of_lt
  refine lt_of_le_of_lt hb ?_
  let f (n : ℕ) := ENNReal.ofReal ((Fintype.card (I n):ℝ)*(r n)^(s:ℝ))
  have hfin : ∑' n, f n ≠ ∞ := hs.tsum_ofReal_ne_top
  refine lt_of_le_of_lt (b := ∑' n, f n) ?_ (lt_top_iff_ne_top.mpr hfin)
  refine Filter.liminf_le_of_frequently_le (Eventually.frequently (Eventually.of_forall ?_))
  intro n
  change (∑' (p : Σ j, I (n+j)), ediam (U (n+p.1) p.2) ^ (s:ℝ)) ≤ _
  rw [ENNReal.tsum_sigma (fun j (i : I (n+j)) => ediam (U (n+j) i) ^ (s:ℝ))]
  refine le_trans (b := ∑' j, f (n+j)) (ENNReal.tsum_le_tsum ?_)
    (ENNReal.tsum_comp_le_tsum_of_injective (fun a b h => Nat.add_left_cancel h) f)
  intro j
  refine (ENNReal.tsum_le_tsum (fun i => ENNReal.rpow_le_rpow (hd (n+j) i) s.coe_nonneg)).trans ?_
  rw [tsum_fintype, Finset.sum_const, nsmul_eq_mul, Finset.card_univ,
      ENNReal.ofReal_rpow_of_pos (hr (n+j))]
  unfold f
  rw [ENNReal.ofReal_mul (Nat.cast_nonneg _),ENNReal.ofReal_natCast]

def block (n : ℕ) := 2^(n+1)

def Index (P : ℕ → ℕ) (n : ℕ) :=
  Fin (block n / P n) × Fin (block n + 1)

instance (P : ℕ → ℕ) (n : ℕ) : Fintype (Index P n) := by
  unfold Index
  infer_instance

private theorem size {P : ℕ → ℕ} (h : ∀ n, 0 < P n) {B : ℝ}
    (hB : ∀ n : ℕ, ((2:ℝ)^n)^B ≤ P n) (n : ℕ) :
    (Fintype.card (Index P n):ℝ) ≤ 8*((2:ℝ)^(2-B))^n := by
  have hp := h n
  have h1 : block n + 1 ≤ 2*block n := by
    have hh : 0 < block n := by unfold block; positivity
    omega
  have hb : (block n:ℝ) = 2*(2:ℝ)^n := by unfold block; push_cast; ring
  have hcount : Fintype.card (Index P n) = block n / P n * (block n + 1) := by
    simp [Index]
  have hc : ((block n / P n:ℕ):ℝ) * ((2:ℝ)^n)^B ≤ block n := by
    refine le_trans (mul_le_mul_of_nonneg_left (hB n) (by positivity)) ?_
    exact_mod_cast Nat.div_mul_le_self (block n) (P n)
  rw [hcount,Nat.cast_mul]
  have ha : ((block n + 1:ℕ):ℝ) ≤ 2*(block n:ℝ) := by exact_mod_cast h1
  have he : ((2:ℝ)^(2-B))^n = ((2:ℝ)^n)^2/((2:ℝ)^n)^B := by
    rw [← Real.rpow_mul_natCast (by norm_num),mul_comm (2-B),
        Real.rpow_natCast_mul (by norm_num),Real.rpow_sub (by positivity)]
    norm_num
  rw [he, ← mul_div_assoc]
  apply (le_div_iff₀ (by positivity)).mpr
  calc
    _ = ((block n / P n:ℕ):ℝ) * ((2:ℝ)^n)^B * ((block n+1:ℕ):ℝ) := by ring
    _ ≤ (block n:ℝ) * (2*(block n:ℝ)) := by gcongr
    _ = _ := by rw [hb]; ring

/-- At scale n use q at most 2^(n+1) divisible by P n, and any numerator
from 0 to q. A standard dyadic block is a special case. -/
theorem dyadic_bound (E : Set ℝ) {a B : ℝ} (ha : 0 ≤ a)
    (P : ℕ → ℕ) (hp : ∀ n, 0 < P n) (hB : ∀ n : ℕ, ((2:ℝ)^n)^B ≤ P n)
    (hit : ∀ x ∈ E, ∀ N : ℕ, ∃ n ≥ N, ∃ q j : ℕ, 0 < q ∧ q ≤ block n ∧
      P n ∣ q ∧ j ≤ q ∧ |x-(j:ℝ)/q| ≤ ((2:ℝ)^n)^(-(1+a))) :
    dimH E ≤ ENNReal.ofReal ((2-B)/(1+a)) := by
  let b : ℝ := (2:ℝ)^(-(1+a))
  have bp : 0 < b := by unfold b; positivity
  have bl : b < 1 := Real.rpow_lt_one_of_one_lt_of_neg (by norm_num) (by linarith)
  let center (n : ℕ) (i : Index P n) := ((i.2.val:ℕ):ℝ) / ((P n * (i.1.val+1):ℕ):ℝ)
  let U (n : ℕ) (i : Index P n) := Icc (center n i-b^n) (center n i+b^n)
  have hc : ∀ x ∈ E, ∀ N : ℕ, ∃ n ≥ N, ∃ i, x ∈ U n i := by
    intro x hx N
    obtain ⟨n,hn,q,j,hq,hq',hd,hj,he⟩ := hit x hx N
    have huv : P n * (q/P n) = q := Nat.mul_div_cancel' hd
    have hpos : 0 < q/P n := Nat.div_pos (Nat.le_of_dvd hq hd) (hp _)
    have hle : q/P n ≤ block n / P n := Nat.div_le_div_right hq'
    let i : Index P n := (⟨q/P n-1,by omega⟩,⟨j,by omega⟩)
    have hi : center n i = (j:ℝ)/q := by
      change (j:ℝ)/((P n * (q/P n-1+1):ℕ):ℝ) = _
      rw [Nat.sub_add_cancel hpos,huv]
    have hr : ((2:ℝ)^n)^(-(1+a)) = b^n := by
      rw [← Real.rpow_natCast_mul (by norm_num),mul_comm (n:ℝ),
        Real.rpow_mul_natCast (by norm_num)]
    rw [hr] at he
    refine ⟨n,hn,i,?_⟩
    unfold U
    rw [hi]
    exact ⟨by linarith [(abs_le.mp he).1], by linarith [(abs_le.mp he).2]⟩
  let r (n : ℕ) := 2*b^n
  have ht : Tendsto r atTop (𝓝 0) := by
    simpa [r] using (tendsto_pow_atTop_nhds_zero_of_lt_one bp.le bl).const_mul (2:ℝ)
  have hdiam (n) (i : Index P n) : ediam (U n i) ≤ ENNReal.ofReal (r n) := by
    unfold U r
    rw [Real.ediam_Icc,show center n i+b^n-(center n i-b^n) = 2*b^n by ring]
  apply dimH_le
  intro s htop
  by_contra! hlt
  have ht' : (2-B)/(1+a) < (s:ℝ) := by
    by_contra! h
    exact hlt.not_ge (by simpa using ENNReal.ofReal_le_ofReal h)
  have hratio : (2:ℝ)^(2-B)*b^(s:ℝ) < 1 := by
    unfold b
    rw [← Real.rpow_mul (by norm_num : (0:ℝ) ≤ 2), ← Real.rpow_add (by norm_num)]
    apply Real.rpow_lt_one_of_one_lt_of_neg (by norm_num)
    linarith [(div_lt_iff₀ (by linarith : 0 < 1+a)).mp ht']
  have hs : Summable (fun n => (Fintype.card (Index P n):ℝ)*(r n)^(s:ℝ)) := by
    have hg := summable_geometric_of_lt_one (by positivity) hratio
    refine Summable.of_nonneg_of_le (fun n => by unfold r; positivity) ?_
      (hg.mul_left (8*(2:ℝ)^(s:ℝ)))
    intro n
    refine le_trans (mul_le_mul_of_nonneg_right (size hp hB n) (by unfold r; positivity)) ?_
    unfold r
    rw [mul_pow,Real.mul_rpow (by norm_num) (by positivity),
      ← Real.rpow_natCast_mul bp.le, mul_comm (n:ℝ), Real.rpow_mul_natCast bp.le]
    exact le_of_eq (by ring)
  apply finite_cost (Index P) U s r (fun _ => by unfold r; positivity) ?_ ht hdiam hc hs htop
  intro m n hmn
  exact mul_le_mul_of_nonneg_left (pow_le_pow_of_le_one bp.le bl.le hmn) (by norm_num)

#print axioms dyadic_bound
end ExactMixed.Covering
