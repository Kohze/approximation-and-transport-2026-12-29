import Covering
import Mathlib.NumberTheory.Padics.PadicVal.Basic
import Mathlib.Data.Nat.Log

/-!
Sharp upper bound on the unit interval. The test parameters describe
ordinary exponent at most t and mixed exponent at least t+δ. The
formulation uses infinitely many positive denominators and numerators
in [0,q]. Only the upper bound is claimed.
-/
open Set MeasureTheory Filter Metric
open scoped ENNReal NNReal Topology
noncomputable section
namespace ExactMixed.Upper
open ExactMixed.Covering

def Often (w : ℕ → ℝ) (x v : ℝ) : Prop :=
  ∀ N : ℕ, ∃ q : ℕ, N ≤ q ∧ 2 ≤ q ∧ ∃ j : ℕ, j ≤ q ∧
    |x-(j:ℝ)/q| ≤ w q * (q:ℝ)^(-(1+v))

def weight (p q : ℕ) : ℝ := ((p^(padicValNat p q):ℕ):ℝ)

def level (p : ℕ) (t δ : ℝ) : Set ℝ :=
  {x | x ∈ Icc 0 1 ∧ (∀ v > t, ¬ Often (fun _ => 1) x v) ∧
                        (∀ v < t+δ, Often (weight p) x v)}

private lemma finite_choice {K : ℕ} (H : Fin (K+1) → ℕ → Prop)
    (h : ∀ N, ∃ i, ∃ q ≥ N, H i q) :
    ∃ i, ∀ N, ∃ q ≥ N, H i q := by
  by_contra! hbad
  choose L hL using hbad
  obtain ⟨i,q,hq,hi⟩ := h (Finset.univ.sup L)
  exact hL i q (le_trans (Finset.le_sup (f:=L) (Finset.mem_univ _)) hq) hi

private lemma bracket {q M K : ℕ} {e : ℝ} (he : 0 < e) (hk : 1 < (K:ℝ)*e)
    (hq : 2 ≤ q) (hm : 1 ≤ M) (hmq : M ≤ q) :
    ∃ i : Fin (K+1), 0 ≤ (i.val:ℝ)*e ∧ (i.val:ℝ)*e ≤ 1 ∧
       (q:ℝ)^((i.val:ℝ)*e) ≤ M ∧ (M:ℝ) ≤ (q:ℝ)^((i.val:ℝ)*e+e) := by
  have hqr : (1:ℝ) < q := by exact_mod_cast hq
  have hu : (M:ℝ) < (q:ℝ)^((K:ℝ)*e) := by
    refine lt_of_le_of_lt (by exact_mod_cast hmq : (M:ℝ) ≤ (q:ℝ)) ?_
    simpa using Real.rpow_lt_rpow_of_exponent_lt hqr hk
  have hex : ∃ n : ℕ, (M:ℝ) < (q:ℝ)^((n:ℝ)*e) := ⟨K,hu⟩
  let n := Nat.find hex
  have hle : n ≤ K := Nat.find_min' hex hu
  have hn : (M:ℝ) < (q:ℝ)^((n:ℝ)*e) := Nat.find_spec hex
  have hp : n ≠ 0 := by
    intro hn0
    rw [hn0] at hn
    simp at hn
    omega
  let i : Fin (K+1) := ⟨n-1,by omega⟩
  have his : i.val+1 = n := by unfold i; simp; omega
  have hi : (q:ℝ)^((i.val:ℝ)*e) ≤ M :=
    le_of_not_gt (Nat.find_min hex (show i.val < n by omega))
  have hb : (i.val:ℝ)*e ≤ 1 := by
    by_contra! h
    have hlt : (q:ℝ) < (q:ℝ)^((i.val:ℝ)*e) := by
      simpa using Real.rpow_lt_rpow_of_exponent_lt hqr h
    exact hlt.not_ge (hi.trans (by exact_mod_cast hmq))
  refine ⟨i,by positivity,hb,hi,?_⟩
  have hcast : (n:ℝ) = i.val+1 := by exact_mod_cast his.symm
  rw [hcast,add_mul,one_mul] at hn
  exact hn.le

private def bin (p : ℕ) (t δ e B x : ℝ) (q : ℕ) : Prop :=
  0 ≤ B ∧ B ≤ 1 ∧ δ-3*e ≤ B ∧ 2 ≤ q ∧
  (q:ℝ)^B ≤ weight p q ∧
  ∃ j : ℕ, j ≤ q ∧ |x-(j:ℝ)/q| ≤ (q:ℝ)^(-(1+(t+δ-B-2*e)))

private lemma split_bins {p K : ℕ} (hp : Nat.Prime p) {t δ e x : ℝ}
    (he : 0 < e) (hk : 1 < (K:ℝ)*e) (hx : x ∈ level p t δ) :
    ∃ i : Fin (K+1), ∀ N, ∃ q ≥ N, bin p t δ e ((i.val:ℝ)*e) x q := by
  apply finite_choice
  intro N
  have h := hx.2.1 (t+e) (by linarith)
  unfold Often at h
  push Not at h
  obtain ⟨L,hL⟩ := h
  obtain ⟨q,hq,hq2,j,hj,hj'⟩ := hx.2.2 (t+δ-e) (by linarith) (max L N)
  have hlo := hL q (le_trans (le_max_left _ _) hq) hq2 j hj
  rw [one_mul] at hlo
  have hpow : p ^ padicValNat p q ∣ q := pow_padicValNat_dvd
  have hm : 1 ≤ p ^ padicValNat p q := Nat.one_le_iff_ne_zero.mpr (pow_ne_zero _ hp.ne_zero)
  obtain ⟨i,h0,h1,hl,hu⟩ := bracket he hk hq2 hm (Nat.le_of_dvd (by omega) hpow)
  let B : ℝ := (i.val:ℝ)*e
  have hqr : (1:ℝ) < q := by exact_mod_cast hq2
  have hbound : |x-(j:ℝ)/q| ≤ (q:ℝ)^(-(1+(t+δ-B-2*e))) := by
    refine hj'.trans ?_
    have hwu : weight p q ≤ (q:ℝ)^(B+e) := hu
    refine (mul_le_mul_of_nonneg_right hwu (by positivity : 0 ≤ (q:ℝ)^(-(1+(t+δ-e))))).trans ?_
    rw [← Real.rpow_add (by linarith : 0 < (q:ℝ)),
      show B+e+ -(1+(t+δ-e)) = -(1+(t+δ-B-2*e)) by ring]
  have hB : δ-3*e ≤ B := by
    by_contra! hsmall
    have hh := Real.rpow_lt_rpow_of_exponent_lt hqr
      (show -(1+(t+δ-B-2*e)) < -(1+(t+e)) by linarith)
    exact (hlo.trans_le hbound).not_ge hh.le
  exact ⟨i,q,le_trans (le_max_right _ _) hq,h0,h1,hB,hq2,hl,j,hj,hbound⟩

private def sector (p : ℕ) (t δ e B : ℝ) : Set ℝ :=
  {x | ∀ N, ∃ q ≥ N, bin p t δ e B x q}

private theorem sector_bound {p : ℕ} (hp : Nat.Prime p) {t δ e : ℝ}
    (ht : 1 ≤ t) (hd : δ ≤ 1) (he : 0 < e) (hsmall : 4*e < δ) (B : ℝ) :
    dimH (sector p t δ e B) ≤ ENNReal.ofReal ((2-δ+3*e)/(1+t)) := by
  rcases (sector p t δ e B).eq_empty_or_nonempty with h | ⟨x,hx⟩
  · simp [h]
  obtain ⟨_,_,h0,h1,hlo,_⟩ := hx 0
  let a := t+δ-B-2*e
  have ha : 0 ≤ a := by unfold a; linarith
  have hex (n : ℕ) : ∃ k : ℕ, ((2:ℝ)^n)^B ≤ ((p^k:ℕ):ℝ) := by
    refine ⟨n,?_⟩
    have hu := Real.rpow_le_rpow_of_exponent_le
      (show (1:ℝ) ≤ 2^n from one_le_pow₀ (by norm_num)) h1
    rw [Real.rpow_one] at hu
    exact hu.trans (by exact_mod_cast Nat.pow_le_pow_left hp.two_le n)
  let P (n : ℕ) := p^Nat.find (hex n)
  have hp0 (n) : 0 < P n := pow_pos hp.pos _
  have hpB (n) : ((2:ℝ)^n)^B ≤ P n := Nat.find_spec (hex n)
  have hfrac : (2-B)/(1+a) ≤ (2-δ+3*e)/(1+t) := by
    rw [div_le_div_iff₀ (by linarith : 0 < 1+a) (by linarith : 0 < 1+t)]
    unfold a
    nlinarith [mul_nonneg (show 0 ≤ B-δ+3*e by linarith)
      (show 0 ≤ t-1+δ-3*e by linarith),
      mul_nonneg he.le (show 0 ≤ 2-δ+3*e by linarith)]
  refine le_trans (dyadic_bound _ ha P hp0 hpB ?_) (ENNReal.ofReal_le_ofReal hfrac)
  intro y hy N
  obtain ⟨q,hq,_,_,_,hq2,hl,j,hj,herr⟩ := hy (2^N)
  let n := Nat.log 2 q
  have hn : N ≤ n := Nat.le_log_of_pow_le (by decide : 1 < 2) hq
  have hu : q ≤ block n := (Nat.lt_pow_succ_log_self (by decide : 1 < 2) q).le
  have hlq : (2:ℝ)^n ≤ q := by
    exact_mod_cast Nat.pow_log_le_self 2 (show q ≠ 0 by omega)
  have hw : ((2:ℝ)^n)^B ≤ weight p q :=
    (Real.rpow_le_rpow (by positivity) hlq h0).trans hl
  have hdiv : P n ∣ q :=
    dvd_trans (pow_dvd_pow p (Nat.find_min' (hex n) hw)) pow_padicValNat_dvd
  refine ⟨n,hn,q,j,by omega,hu,hdiv,hj,herr.trans ?_⟩
  exact Real.rpow_le_rpow_of_nonpos (by positivity) hlq (by linarith : -(1+a) ≤ 0)

private theorem mesh_bound {p : ℕ} (hp : Nat.Prime p) {t δ e : ℝ}
    (ht : 1 ≤ t) (hd : δ ≤ 1) (he : 0 < e) (hsmall : 4*e < δ) :
    dimH (level p t δ) ≤ ENNReal.ofReal ((2-δ+3*e)/(1+t)) := by
  obtain ⟨K,hK⟩ := exists_nat_gt (1/e)
  have hk := (div_lt_iff₀ he).mp hK
  have hsub : level p t δ ⊆ ⋃ i : Fin (K+1), sector p t δ e ((i.val:ℝ)*e) :=
    fun _ hx => mem_iUnion.mpr (split_bins hp he hk hx)
  refine (dimH_mono hsub).trans ?_
  rw [dimH_iUnion]
  exact iSup_le (fun _ => sector_bound hp ht hd he hsmall _)

/-- The sharp upper estimate, including the endpoint δ = 1. -/
theorem exact_upper {p : ℕ} (hp : Nat.Prime p) {t δ : ℝ}
    (ht : 1 ≤ t) (hd0 : 0 < δ) (hd : δ ≤ 1) :
    dimH (level p t δ) ≤ ENNReal.ofReal ((2-δ)/(1+t)) := by
  apply dimH_le
  intro s htop
  by_contra! hlt
  have hreal : (2-δ)/(1+t) < (s:ℝ) := by
    by_contra! h
    exact hlt.not_ge (by simpa using ENNReal.ofReal_le_ofReal h)
  have ht1 : 0 < 1+t := by linarith
  have hs := (div_lt_iff₀ ht1).mp hreal
  let e := min (δ/8) (((s:ℝ)*(1+t)-(2-δ))/6)
  have he : 0 < e := lt_min (by linarith) (by linarith)
  have hsmall : 4*e < δ := by
    have : e ≤ δ/8 := min_le_left _ _
    linarith
  have hu := mesh_bound hp ht hd he hsmall
  have hh : (2-δ+3*e)/(1+t) < (s:ℝ) := by
    apply (div_lt_iff₀ ht1).mpr
    have : e ≤ ((s:ℝ)*(1+t)-(2-δ))/6 := min_le_right _ _
    linarith
  have hdim := le_dimH_of_hausdorffMeasure_ne_zero (show μH[(s:ℝ)] (level p t δ) ≠ 0 by
    rw [htop]; exact ENNReal.top_ne_zero)
  have hlt' : ENNReal.ofReal ((2-δ+3*e)/(1+t)) < (s:ℝ≥0∞) := by
    have hpos : 0 < (s:ℝ) := by
      exact lt_trans (div_pos (by linarith) ht1) hreal
    simpa using (ENNReal.ofReal_lt_ofReal_iff hpos).mpr hh
  exact hlt'.not_ge (hdim.trans hu)

def Exact (w : ℕ → ℝ) (x v : ℝ) : Prop :=
  (∀ a < v, Often w x a) ∧ (∀ a > v, ¬ Often w x a)

/-- Prescribe the ordinary exponent and all the mixed exponents at once. -/
def joint (t : ℝ) (δ : ℕ → ℝ) : Set ℝ :=
  {x | x ∈ Icc 0 1 ∧ Exact (fun _ => 1) x t ∧
       ∀ p : ℕ, Nat.Prime p → Exact (weight p) x (t+δ p)}

private theorem ordinary_bound {t a : ℝ} (δ : ℕ → ℝ) (ha : 0 ≤ a) (hat : a < t) :
    dimH (joint t δ) ≤ ENNReal.ofReal (2/(1+a)) := by
  have hb (n : ℕ) : ((2:ℝ)^n)^(0:ℝ) ≤ ((1:ℕ):ℝ) := by simp
  rw [← sub_zero (2:ℝ)]
  apply dyadic_bound _ ha (fun _ => 1) (fun _ => by decide) hb
  intro x hx N
  obtain ⟨q,hq,hq2,j,hj,herr⟩ := hx.2.1.1 a hat (2^N)
  rw [one_mul] at herr
  let n := Nat.log 2 q
  have hn : N ≤ n := Nat.le_log_of_pow_le (by decide : 1 < 2) hq
  have hu : q ≤ block n := (Nat.lt_pow_succ_log_self (by decide : 1 < 2) q).le
  have hlq : (2:ℝ)^n ≤ q := by
    exact_mod_cast Nat.pow_log_le_self 2 (show q ≠ 0 by omega)
  refine ⟨n,hn,q,j,by omega,hu,one_dvd _,hj,herr.trans ?_⟩
  exact Real.rpow_le_rpow_of_nonpos (by positivity) hlq (by linarith : -(1+a) ≤ 0)

private lemma below {E : Set ℝ} {s : ℝ≥0} {z : ℝ} (hz : 0 ≤ z)
    (htop : μH[(s:ℝ)] E = ∞) (h : dimH E ≤ ENNReal.ofReal z) : (s:ℝ) ≤ z := by
  have hu := ENNReal.toReal_mono ENNReal.ofReal_ne_top
    ((le_dimH_of_hausdorffMeasure_eq_top htop).trans h)
  simpa [ENNReal.toReal_ofReal hz] using hu

/-- All primes, including zero gaps and a supremum that is not attained. -/
theorem joint_upper {t Δ : ℝ} {δ : ℕ → ℝ} (ht : 1 ≤ t)
    (hd : ∀ p, Nat.Prime p → δ p ∈ Icc (0:ℝ) 1)
    (hΔ : IsLUB {d | ∃ p, Nat.Prime p ∧ δ p = d} Δ) :
    dimH (joint t δ) ≤ ENNReal.ofReal ((2-Δ)/(1+t)) := by
  apply dimH_le
  intro s htop
  have ht1 : 0 < 1+t := by linarith
  have ho : (s:ℝ)*(1+t) ≤ 2 := by
    by_contra! hbig
    have hs : 0 < (s:ℝ) := pos_of_mul_pos_left (by linarith : 0 < (s:ℝ)*(1+t)) ht1.le
    let a := 2/(s:ℝ)-1
    have hat : a < t := by
      unfold a
      linarith [(div_lt_iff₀ hs).mpr (show 2 < (1+t)*(s:ℝ) by nlinarith)]
    let b := (max a 0 + t)/2
    have hmax : max a 0 < t := max_lt hat (by linarith)
    have hba : a < b := by unfold b; linarith [le_max_left a (0:ℝ)]
    have hb : 0 ≤ b := by unfold b; linarith [le_max_right a (0:ℝ)]
    have hbt : b < t := by unfold b; linarith
    have hh := below (by positivity) htop (ordinary_bound δ hb hbt)
    have hlow : 2/(s:ℝ) < 1+b := by unfold a at hba; linarith
    nlinarith [(div_lt_iff₀ hs).mp hlow,(le_div_iff₀ (by linarith : 0 < 1+b)).mp hh]
  have hsup : Δ ≤ 2-(s:ℝ)*(1+t) := by
    apply hΔ.2
    rintro _ ⟨p,hp,rfl⟩
    rcases (hd p hp).1.eq_or_lt with hz | hpos
    · linarith
    have sub : joint t δ ⊆ level p t (δ p) :=
      fun _ hx => ⟨hx.1,hx.2.1.2,(hx.2.2 p hp).1⟩
    have hu := (dimH_mono sub).trans (exact_upper hp ht hpos (hd p hp).2)
    have hh := below (div_nonneg (by linarith [(hd p hp).2]) ht1.le) htop hu
    linarith [(le_div_iff₀ ht1).mp hh]
  have hs : (s:ℝ) ≤ (2-Δ)/(1+t) := (le_div_iff₀ ht1).mpr (by linarith)
  simpa using ENNReal.ofReal_le_ofReal hs

#print axioms exact_upper
#print axioms joint_upper
end ExactMixed.Upper
