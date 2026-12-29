import Mathlib.MeasureTheory.Measure.Lebesgue.Basic
import Mathlib.MeasureTheory.OuterMeasure.BorelCantelli
import Mathlib.Data.Nat.ModEq
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.GCongr

/-!
The half-open, off-diagonal version of the determinant estimate.
The modular cancellation step follows Gounder--Schmidt, bhv_direct/lean/Count.lean.
The missing central row and the strict range j < M are essential.
-/
open Set MeasureTheory Filter
open scoped ENNReal
noncomputable section
namespace ExactMixed

private theorem recover {q M j k : ℕ} {z w : ℤ} (hm : 0 < M)
    (hr : (q : ℤ)*j - M*z = (q : ℤ)*k - M*w)
    (hk : j / (M / M.gcd q) = k / (M / M.gcd q)) :
    j = k ∧ z = w := by
  have he : q*j ≡ q*k [MOD M] := by
    rw [Nat.modEq_iff_dvd]
    push_cast
    exact ⟨w - z, by linarith⟩
  have hh : j % (M / M.gcd q) = k % (M / M.gcd q) :=
    he.cancel_left_div_gcd hm
  have hj : j = k := by
    have hu := Nat.mod_add_div j (M / M.gcd q)
    rw [hh, hk, Nat.mod_add_div] at hu
    exact hu.symm
  subst k
  exact ⟨rfl, mul_left_cancel₀ (by exact_mod_cast hm.ne' : (M : ℤ) ≠ 0)
    (by linarith)⟩

private def codes (H : ℝ) (g : ℕ) : Finset (ℤ × ℕ) :=
  let N := ⌊H / (g:ℝ)⌋
  ((Finset.Icc (-N) N).erase 0) ×ˢ Finset.range g

private theorem codes_card {H : ℝ} (hH : 0 ≤ H) {g : ℕ} (hg : 0 < g) :
    ((codes H g).card : ℝ) ≤ 2*H := by
  let N := ⌊H / (g:ℝ)⌋
  have hN : 0 ≤ N := Int.floor_nonneg.mpr (by positivity)
  have hz : (0 : ℤ) ∈ Finset.Icc (-N) N := Finset.mem_Icc.mpr ⟨by omega,hN⟩
  have hj : ((Finset.Icc (-N) N).erase 0).card = 2*N.toNat := by
    rw [Finset.card_erase_of_mem hz, Int.card_Icc]
    omega
  have hN' : (N:ℝ) * g ≤ H := (le_div_iff₀ (by positivity : 0 < (g:ℝ))).mp
    (Int.floor_le _)
  change ((((Finset.Icc (-N) N).erase 0) ×ˢ Finset.range g).card : ℝ) ≤ 2*H
  rw [Finset.card_product, hj, Finset.card_range, Nat.cast_mul, Nat.cast_mul,
      ← Int.cast_natCast N.toNat, Int.toNat_of_nonneg hN]
  push_cast
  linarith

private def encode (M q : ℕ) (u : ℕ × ℤ) : ℤ × ℕ :=
  let g := M.gcd q
  (((q:ℤ)*u.1-M*u.2) / g, u.1 / (M/g))

private theorem encode_spec {q M j : ℕ} {z : ℤ} {H : ℝ}
    (hm : 0 < M) (hj : j < M) (hne : (q:ℤ)*j-M*z ≠ 0)
    (hH : |(q:ℝ)*j-M*z| ≤ H) :
    encode M q (j,z) ∈ codes H (M.gcd q) ∧
    (q:ℤ)*j - M*z = (M.gcd q:ℤ)*(encode M q (j,z)).1 := by
  let g := M.gcd q
  have hg : 0 < g := Nat.gcd_pos_of_pos_left q hm
  have hgq : (g:ℤ) ∣ q := by exact_mod_cast Nat.gcd_dvd_right M q
  have hgm : (g:ℤ) ∣ M := by exact_mod_cast Nat.gcd_dvd_left M q
  let n := (encode M q (j,z)).1
  have hn : (q:ℤ)*j-M*z = (g:ℤ)*n :=
    (Int.mul_ediv_cancel' (dvd_sub (hgq.mul_right (j:ℤ)) (hgm.mul_right z))).symm
  refine ⟨Finset.mem_product.mpr ⟨Finset.mem_erase.mpr ⟨?_,?_⟩,?_⟩,hn⟩
  · intro hn0
    exact hne (hn.trans (by rw [show n = 0 from hn0,mul_zero]))
  · have hn' : (q:ℝ)*j-M*z = (g:ℝ)*n := by exact_mod_cast hn
    rw [hn', abs_mul, abs_of_pos (by positivity : 0 < (g:ℝ)), mul_comm] at hH
    have hx := abs_le.mp ((le_div_iff₀ (by positivity : 0 < (g:ℝ))).mpr hH)
    refine Finset.mem_Icc.mpr ⟨neg_le.mp ?_, Int.le_floor.mpr hx.2⟩
    exact Int.le_floor.mpr (by rw [Int.cast_neg]; change -(n:ℝ) ≤ H / g; linarith [hx.1])
  · apply Finset.mem_range.mpr
    change j / (M / g) < g
    have hd : g ∣ M := Nat.gcd_dvd_left M q
    have hpos : 0 < M / g := Nat.div_pos (Nat.le_of_dvd hm hd) hg
    rw [Nat.div_lt_iff_lt_mul hpos, Nat.mul_div_cancel' hd]
    exact hj

/-- Sharp count, valid for any finite subcollection of the admissible pairs. -/
theorem determinant_count {q M : ℕ} {H : ℝ} (hm : 0 < M) (hH : 0 ≤ H)
    (U : Finset (ℕ × ℤ))
    (h : ∀ u ∈ U, u.1 < M ∧ (q:ℤ)*u.1 - M*u.2 ≠ 0 ∧ |(q:ℝ)*u.1 - M*u.2| ≤ H) :
    (U.card : ℝ) ≤ 2*H := by
  have bound : U.card ≤ (codes H (M.gcd q)).card := by
    apply Finset.card_le_card_of_injOn (encode M q)
    · intro u hu
      obtain ⟨hj,hn,hr⟩ := h u hu
      exact (encode_spec hm hj hn hr).1
    · intro u hu v hv he
      obtain ⟨hj,hn,hr⟩ := h u hu
      obtain ⟨hk,hn',hr'⟩ := h v hv
      have ha := (encode_spec hm hj hn hr).2
      have hb := (encode_spec hm hk hn' hr').2
      have hc : (q:ℤ)*u.1 - M*u.2 = (q:ℤ)*v.1 - M*v.2 := by
        rw [ha,hb]
        exact congrArg (fun c : ℤ × ℕ => (M.gcd q:ℤ)*c.1) he
      exact Prod.ext_iff.mpr (recover hm hc (congrArg Prod.snd he))
  exact le_trans (Nat.cast_le.mpr bound) (codes_card hH (Nat.gcd_pos_of_pos_left q hm))

/-- A measure estimate with no requirement that the cells are measurable. -/
theorem one_grid {q M : ℕ} {H D : ℝ} (hm : 0 < M) (hH : 0 ≤ H) (hd : 0 ≤ D)
    (μ : Measure ℝ) (U : ℕ → ℤ → Set ℝ)
    (hu : ∀ j z, j < M → (q:ℤ)*j-M*z ≠ 0 → μ (U j z) ≤ ENNReal.ofReal D)
    {E : Set ℝ}
    (he : ∀ x ∈ E, ∃ (j : ℕ) (z : ℤ),
      j < M ∧ (q:ℤ)*j-M*z ≠ 0 ∧ |(q:ℝ)*j-M*z| ≤ H ∧ x ∈ U j z) :
    μ E ≤ ENNReal.ofReal (2*H*D) := by
  let g := M.gcd q
  let V : ℤ × ℕ → Set ℝ := fun i =>
    {x | ∃ (j : ℕ) (z : ℤ), j < M ∧ (q:ℤ)*j-M*z ≠ 0 ∧
        (q:ℤ)*j-M*z = (g:ℤ)*i.1 ∧ j/(M/g) = i.2 ∧ x ∈ U j z}
  have cover : E ⊆ ⋃ i ∈ codes H g, V i := by
    intro x hx
    obtain ⟨j,z,hj,hn,hr,hx'⟩ := he x hx
    obtain ⟨hc,heq⟩ := encode_spec hm hj hn hr
    exact mem_iUnion₂.mpr ⟨encode M q (j,z),hc,j,z,hj,hn,heq,rfl,hx'⟩
  have step (i : ℤ × ℕ) : μ (V i) ≤ ENNReal.ofReal D := by
    rcases (V i).eq_empty_or_nonempty with hv | ⟨x,j,z,hj,hn,h₁,h₂,_⟩
    · simp [hv]
    refine (measure_mono ?_).trans (hu j z hj hn)
    rintro y ⟨k,w,_,_,h₃,h₄,hy⟩
    obtain ⟨rfl,rfl⟩ := recover hm (h₁.trans h₃.symm) (h₂.trans h₄.symm)
    exact hy
  refine (measure_mono cover).trans ((measure_biUnion_finset_le _ _).trans ?_)
  refine (Finset.sum_le_sum (s := codes H g) fun i _ => step i).trans ?_
  rw [Finset.sum_const, nsmul_eq_mul, ← ENNReal.ofReal_natCast,
      ← ENNReal.ofReal_mul (Nat.cast_nonneg _)]
  exact ENNReal.ofReal_le_ofReal (mul_le_mul_of_nonneg_right
    (codes_card hH (Nat.gcd_pos_of_pos_left q hm)) hd)

def exception (q M : ℕ) (ρ : ℝ) (J : ℕ → Set ℝ) : Set ℝ :=
  {x | ∃ (j : ℕ) (z : ℤ), j < M ∧ (q:ℤ)*j-M*z ≠ 0 ∧
    x ∈ J j ∧ |x-(z:ℝ)/q| ≤ ρ}

private theorem det_bound {q M : ℕ} {x L ρ : ℝ} {j : ℕ} {z : ℤ}
    (hq : 0 < q) (hm : 0 < M) (hx : |x-(j:ℝ)/M| ≤ 2*L) (hy : |x-(z:ℝ)/q| ≤ ρ) :
    |(q:ℝ)*j - M*z| ≤ (q:ℝ)*M*(2*L+ρ) := by
  have hm' : 0 < (M:ℝ) := by positivity
  have hq' : 0 < (q:ℝ) := by positivity
  calc
    _ = |((q:ℝ)*M)*((x-(z:ℝ)/q)-(x-(j:ℝ)/M))| := by
      congr 1
      field_simp
      ring
    _ ≤ (q:ℝ)*M*(ρ+2*L) := by
      rw [abs_mul, abs_of_pos (mul_pos hq' hm')]
      exact mul_le_mul_of_nonneg_left ((abs_sub _ _).trans (add_le_add hy hx)) (by positivity)
    _ = _ := by ring

/-- Rho can be arbitrarily large or small compared with the child length. -/
private theorem two_ranges {L ρ : ℝ} (hl : 0 < L) (hr : 0 ≤ ρ) :
    (2*L+ρ) * min 1 (ρ/L) ≤ 3*ρ := by
  rcases le_total L ρ with h | h
  · have hi : 1 ≤ ρ/L := (one_le_div hl).mpr h
    rw [min_eq_left hi]
    linarith
  · rw [min_eq_right ((div_le_one hl).mpr h), ← mul_div_assoc]
    apply (div_le_iff₀ hl).mpr
    nlinarith [mul_le_mul_of_nonneg_right h hr]

/-- Summing over the grid denominators. A is the bound for a single child
times its relative density constant. B bounds the sum of denominators. -/
theorem off_diagonal (μ : Measure ℝ) {q : ℕ} {L ρ A B : ℝ}
    (hq : 0 < q) (hl : 0 < L) (hr : 0 ≤ ρ) (ha : 0 ≤ A)
    (F : Finset ℕ) (hp : ∀ M ∈ F, 0 < M)
    (hs : ∑ M ∈ F, (M:ℝ) ≤ B)
    (J : ℕ → ℕ → Set ℝ)
    (loc : ∀ M ∈ F, ∀ j < M, ∀ x ∈ J M j, |x-(j:ℝ)/M| ≤ 2*L)
    (cell : ∀ M ∈ F, ∀ j < M, ∀ z : ℤ, (q:ℤ)*j-M*z ≠ 0 →
       μ {x | x ∈ J M j ∧ |x-(z:ℝ)/q| ≤ ρ} ≤ ENNReal.ofReal (A * min 1 (ρ/L))) :
    μ (⋃ M ∈ F, exception q M ρ (J M)) ≤ ENNReal.ofReal (6*q*ρ*A*B) := by
  let c : ℝ := 6*q*ρ*A
  have hc : 0 ≤ c := by unfold c; positivity
  have step (M : ℕ) (hM : M ∈ F) :
      μ (exception q M ρ (J M)) ≤ ENNReal.ofReal (c*M) := by
    have hm := hp M hM
    apply le_trans (one_grid (q:=q) (M:=M) (H:=(q:ℝ)*M*(2*L+ρ))
      (D:=A * min 1 (ρ/L)) hm (by positivity) (by positivity) μ
      (fun j z => {x | x ∈ J M j ∧ |x-(z:ℝ)/q| ≤ ρ})
      (fun j z hj => cell M hM j hj z) ?_)
    · apply ENNReal.ofReal_le_ofReal
      unfold c
      have hh := mul_le_mul_of_nonneg_left (two_ranges hl hr)
        (by positivity : 0 ≤ 2*(q:ℝ)*M*A)
      linarith
    · rintro x ⟨j,z,hj,hn,hx,hy⟩
      exact ⟨j,z,hj,hn,det_bound hq hm (loc M hM j hj x hx) hy,hx,hy⟩
  refine (measure_biUnion_finset_le _ _).trans ((Finset.sum_le_sum step).trans ?_)
  rw [← ENNReal.ofReal_sum_of_nonneg (fun M _ => mul_nonneg hc (Nat.cast_nonneg M)),
      ← Finset.mul_sum]
  exact ENNReal.ofReal_le_ofReal (mul_le_mul_of_nonneg_left hs hc)

#print axioms determinant_count
#print axioms off_diagonal
end ExactMixed
