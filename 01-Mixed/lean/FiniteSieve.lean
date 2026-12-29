import GridCount
import Mathlib.Analysis.PSeries
import Mathlib.Analysis.Normed.Ring.InfiniteSum
import Mathlib.NumberTheory.Padics.PadicVal.Basic

/-!
Summability for any finite list of primes, followed by the off-diagonal sieve.
Prime removal iterates the splitting argument in bhv_direct/lean/Sum.lean.
-/
open Set MeasureTheory Filter
open scoped ENNReal
noncomputable section
namespace ExactMixed

def primePart (S : Finset ℕ) (q : ℕ) : ℝ :=
  ∏ p ∈ S, (p:ℝ) ^ padicValNat p q

lemma part_nonneg (S : Finset ℕ) (q : ℕ) : 0 ≤ primePart S q := by
  unfold primePart
  exact Finset.prod_nonneg (fun _ _ => by positivity)

private lemma strip {p : ℕ} (hp : p.Prime) {S : Finset ℕ} (h : ∀ l ∈ S, Nat.Prime l)
    (hnot : p ∉ S) (q : ℕ) :
    primePart S (q / p ^ padicValNat p q) = primePart S q := by
  refine Finset.prod_congr rfl ?_
  intro l hl
  have : Fact l.Prime := ⟨h l hl⟩
  have ne : l ≠ p := by
    rintro rfl
    exact hnot hl
  have co : Nat.Coprime l p := (Nat.coprime_primes (h l hl) hp).mpr ne
  rw [padicValNat.div' (co.pow_right _) pow_padicValNat_dvd]

theorem finite_prime_sum {s : ℝ} (hs : s < -1)
    (S : Finset ℕ) (h : ∀ l ∈ S, Nat.Prime l) :
    Summable (fun q : ℕ => primePart S q * (q:ℝ)^s) := by
  induction S using Finset.induction_on with
  | empty => simpa [primePart] using Real.summable_nat_rpow.mpr hs
  | @insert p S hnot ih =>
    have hp : p.Prime := h p (Finset.mem_insert_self _ _)
    have hS (l) (hl : l ∈ S) := h l (Finset.mem_insert_of_mem hl)
    have hp' : (1:ℝ) < p := by exact_mod_cast hp.one_lt
    let split (q : ℕ) := (padicValNat p q, q / p ^ padicValNat p q)
    have hrec : Function.LeftInverse (fun z : ℕ × ℕ => p ^ z.1 * z.2) split :=
      fun _ => Nat.mul_div_cancel' pow_padicValNat_dvd
    have hgeo := summable_geometric_of_lt_one (r := (p:ℝ) ^ (1+s)) (by positivity)
      (Real.rpow_lt_one_of_one_lt_of_neg hp' (by linarith))
    have hprod := hgeo.mul_of_nonneg (ih hS)
      (fun _ => by simp only [Pi.zero_apply]; positivity)
      (fun n => mul_nonneg (part_nonneg _ n) (by positivity))
    refine (hprod.comp_injective hrec.injective).congr fun q => ?_
    have hq : (p:ℝ) ^ (split q).1 * ((split q).2:ℝ) = q := by exact_mod_cast hrec q
    have hn : primePart (insert p S) q = (p:ℝ)^(split q).1 * primePart S q :=
      Finset.prod_insert hnot
    have he : primePart S (split q).2 = primePart S q := strip hp hS hnot q
    have hp0 : 0 < (p:ℝ) := by linarith
    change ((p:ℝ) ^ (1+s)) ^ (split q).1 * (primePart S (split q).2 * ((split q).2:ℝ)^s) =
      primePart (insert p S) q * (q:ℝ)^s
    rw [hn,he,Real.rpow_add hp0, Real.rpow_one, mul_pow, ← Real.rpow_mul_natCast hp0.le,
      mul_comm s, Real.rpow_natCast_mul hp0.le]
    conv_rhs => rhs; rw [← hq, Real.mul_rpow (by positivity) (by positivity)]
    ring

/-- Abstract data of the one level used for denominator q. U is the set
of grid denominators. A bounds the mass of one child times the next local
density constant. B bounds the sum of grid denominators. -/
structure Level where
  U : Finset ℕ
  J : ℕ → ℕ → Set ℝ
  L : ℝ
  A : ℝ
  B : ℝ
  pos : 0 < L
  nonneg : 0 ≤ A
  den : ∀ M ∈ U, 0 < M
  total : ∑ M ∈ U, (M:ℝ) ≤ B
  loc : ∀ M ∈ U, ∀ j < M, ∀ x ∈ J M j, |x-(j:ℝ)/M| ≤ 2*L

def radius (S : Finset ℕ) (ε : ℝ) (q : ℕ) :=
  primePart S q * (q:ℝ)^(-2-ε)

def Level.localBound (G : Level) (μ : Measure ℝ) (q : ℕ) (ρ : ℝ) :=
  ∀ M ∈ G.U, ∀ j < M, ∀ z : ℤ, (q:ℤ)*j-M*z ≠ 0 →
    μ {x | x ∈ G.J M j ∧ |x-(z:ℝ)/q| ≤ ρ} ≤ ENNReal.ofReal (G.A * min 1 (ρ/G.L))

theorem eventual_exclusion (μ : Measure ℝ) (S : Finset ℕ) (h : ∀ l ∈ S, Nat.Prime l)
    {ε : ℝ} (he : 0 < ε) (G : ℕ → Level)
    (size : ∀ᶠ q : ℕ in atTop, (G q).A * (G q).B ≤ (q:ℝ)^(ε/2))
    (localBound : ∀ᶠ q : ℕ in atTop, (G q).localBound μ q (radius S ε q)) :
    ∀ᵐ x ∂μ, ∀ᶠ q : ℕ in atTop, ∀ M ∈ (G q).U, ∀ j < M, x ∈ (G q).J M j →
      ∀ z : ℤ, |x-(z:ℝ)/q| ≤ radius S ε q → (q:ℤ)*j = M*z := by
  let E (q : ℕ) := ⋃ M ∈ (G q).U, exception q M (radius S ε q) ((G q).J M)
  let f (q : ℕ) := 6 * (primePart S q * (q:ℝ)^(-1-ε/2))
  have hs : Summable f := (finite_prime_sum (s := -1-ε/2) (by linarith) S h).mul_left 6
  have hbound : ∀ᶠ q : ℕ in atTop, μ (E q) ≤ ENNReal.ofReal (f q) := by
    filter_upwards [size, localBound, eventually_gt_atTop 0] with q hq hloc hpos
    have hr : 0 ≤ radius S ε q := mul_nonneg (part_nonneg _ _) (by positivity)
    have hq' : 0 < (q:ℝ) := by positivity
    refine (off_diagonal μ hpos (G q).pos hr (G q).nonneg (G q).U
      (G q).den (G q).total (G q).J (G q).loc hloc).trans (ENNReal.ofReal_le_ofReal ?_)
    calc
      _ = 6*q*radius S ε q*((G q).A*(G q).B) := by ring
      _ ≤ 6*q*radius S ε q*(q:ℝ)^(ε/2) := mul_le_mul_of_nonneg_left hq (by positivity)
      _ = f q := by
        have hpow : (q:ℝ)^(-1-ε/2) = q*(q:ℝ)^(-2-ε)*(q:ℝ)^(ε/2) := by
          rw [show -1-ε/2 = 1+(-2-ε)+ε/2 by ring, Real.rpow_add hq', Real.rpow_add hq',
            Real.rpow_one]
        unfold radius f
        rw [hpow]
        ring
  obtain ⟨N,hN⟩ := eventually_atTop.mp hbound
  let T (q : ℕ) := if N ≤ q then E q else ∅
  have ht : ∑' q, μ (T q) ≠ ∞ := by
    refine ne_of_lt (lt_of_le_of_lt (ENNReal.tsum_le_tsum (g := fun n =>
      ENNReal.ofReal (f n)) ?_) (lt_top_iff_ne_top.mpr hs.tsum_ofReal_ne_top))
    intro n
    by_cases hn : N ≤ n
    · simpa [T,hn] using hN n hn
    · simp [T,hn]
  filter_upwards [ae_eventually_notMem ht] with x hx
  filter_upwards [hx, eventually_ge_atTop N] with q havoid hq
  intro M hm j hj hjx z hz
  by_contra hn
  apply havoid
  rw [show T q = E q by simp [T,hq]]
  exact mem_iUnion₂.mpr ⟨M,hm,j,z,hj,sub_ne_zero.mpr hn,hjx,hz⟩

#print axioms finite_prime_sum
#print axioms eventual_exclusion
end ExactMixed
