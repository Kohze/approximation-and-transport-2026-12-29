import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.GCongr
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.LinearCombination

/-!
A uniform nondivergence statement along one nested family of grids.
The irrationality hypothesis is written out to keep the imports small.
-/
noncomputable section
namespace MixedRecurrence

def Short (x B D : ℝ) (P r : ℕ) (j : ℤ) : Prop :=
  0 < r ∧ 2 * B * r ≤ D ∧ 2 * B * D * |(P:ℝ) * r * x - j| ≤ 1

private theorem product_bound {B D E c s u : ℝ} (hb : 1 ≤ B) (_hd : 0 < D)
    (_hc : 0 ≤ c) (hcb : c ≤ B) (hs : 0 ≤ s)
    (hsize : 2 * B * s ≤ E) (hscale : E ≤ B * D)
    (herr : 2 * B * D * |u| ≤ 1) : c*s*|u| ≤ 1/4 := by
  have hp : 0 < B := by linarith
  have ht : 2 * s ≤ D :=
    le_of_mul_le_mul_left (by nlinarith) hp
  have hh : c * s ≤ B * (D/2) := mul_le_mul hcb (by linarith) hs hp.le
  calc
    c * s * |u| ≤ B * (D/2) * |u| := mul_le_mul_of_nonneg_right hh (abs_nonneg _)
    _ ≤ 1/4 := by linarith

theorem lock {x B D E : ℝ} {P c r s : ℕ} {j k : ℤ}
    (hb : 1 ≤ B) (hd : 0 < D) (he : 0 < E) (hP : 0 < P) (hc : 0 < c)
    (hcb : (c:ℝ) ≤ B) (hde : E ≤ B * D) (hed : D ≤ B * E)
    (h : Short x B D P r j) (h' : Short x B E (P*c) s k) :
    (j:ℝ)/(P*r) = (k:ℝ)/((P*c:ℕ)*s) := by
  obtain ⟨hr,hrd,hj⟩ := h
  obtain ⟨hs,hse,hk⟩ := h'
  have hu := product_bound hb hd (Nat.cast_nonneg c) hcb (Nat.cast_nonneg s) hse hde hj
  have hv := product_bound hb he (by norm_num : (0:ℝ) ≤ 1) hb (Nat.cast_nonneg r) hrd hed hk
  let m : ℤ := c * (s:ℤ) * j - (r:ℤ) * k
  have eq : (m:ℝ) =
      1 * r * (((P*c:ℕ):ℝ)*s*x - k) - (c:ℝ)*s*((P:ℝ)*r*x - j) := by
    dsimp [m]
    push_cast
    ring
  have hm : |(m:ℝ)| < 1 := by
    rw [eq]
    refine lt_of_le_of_lt (abs_sub _ _) ?_
    rw [abs_mul (1*(r:ℝ)), abs_mul ((c:ℝ)*s),
        abs_of_nonneg (by positivity : 0 ≤ 1*(r:ℝ)),
        abs_of_nonneg (by positivity : 0 ≤ (c:ℝ)*s)]
    linarith
  have hmi : |m| < 1 := by exact_mod_cast hm
  have hz : m = 0 := by
    rw [abs_lt] at hmi
    omega
  have hz' : (c:ℝ) * s * j - (r:ℝ) * k = 0 := by
    exact_mod_cast (show (c:ℤ) * s * j - (r:ℤ) * k = 0 from hz)
  rw [div_eq_div_iff (by positivity) (by positivity)]
  push_cast
  linear_combination (P:ℝ) * hz'

/-- No tail of a nested family at comparable adjacent scales can consist solely
of short vectors. The coordinate D may vary independently of the grid P. -/
theorem returns {x B : ℝ} (P c : ℕ → ℕ) (D : ℕ → ℝ)
    (irr : ∀ (j : ℤ) (q : ℕ), 0 < q → x ≠ (j:ℝ)/q)
    (hb : 1 ≤ B) (hp : ∀ n, 0 < P n) (hc : ∀ n, 0 < c n)
    (hn : ∀ n, P (n+1) = P n * c n) (hcb : ∀ n, (c n:ℝ) ≤ B)
    (hd : ∀ n, 0 < D n) (hu : ∀ n, D (n+1) ≤ B * D n)
    (hv : ∀ n, D n ≤ B * D (n+1))
    (grow : ∀ (N : ℕ) (C : ℝ), ∃ n ≥ N, C < D n)
    (N : ℕ) : ∃ n ≥ N, ¬ ∃ (r : ℕ) (j : ℤ), Short x B (D n) (P n) r j := by
  by_contra! h
  have hh : ∀ i, ∃ (r : ℕ) (j : ℤ), Short x B (D (N+i)) (P (N+i)) r j :=
    fun i => h (N+i) (Nat.le_add_right _ _)
  choose r j hr using hh
  let a (i : ℕ) : ℝ := (j i:ℝ) / ((P (N+i):ℝ) * r i)
  have he : ∀ i, a i = a 0 := by
    intro i
    induction i with
    | zero => rfl
    | succ i ih =>
      apply Eq.trans _ ih
      have hs := hr (i+1)
      dsimp [a]
      rw [← Nat.add_assoc, hn, Nat.cast_mul]
      rw [← Nat.add_assoc, hn] at hs
      have eq := lock hb (hd (N+i)) (hd (N+i+1)) (hp (N+i)) (hc (N+i))
        (hcb (N+i)) (hu (N+i)) (hv (N+i)) (hr i) hs
      push_cast at eq
      exact eq.symm
  have hx : x ≠ a 0 := by
    have hz := irr (j 0) (P (N+0)*r 0) (Nat.mul_pos (hp _) (hr 0).1)
    rw [Nat.cast_mul] at hz
    exact hz
  have hab := abs_pos.mpr (sub_ne_zero.mpr hx)
  obtain ⟨n,hn',hD⟩ := grow N (1/|x-a 0|)
  obtain ⟨i,rfl⟩ := Nat.exists_eq_add_of_le hn'
  have hg := (div_lt_iff₀ hab).mp hD
  rw [← he i] at hg
  have hpi : (1:ℝ) ≤ (P (N+i):ℝ) := by exact_mod_cast hp (N+i)
  have hri : (1:ℝ) ≤ (r i:ℝ) := by exact_mod_cast (hr i).1
  have hm : 1 ≤ (P (N+i):ℝ) * r i := one_le_mul_of_one_le_of_one_le hpi hri
  have heq : (P (N+i):ℝ)*r i*|x-a i| =
      |(P (N+i):ℝ)*r i*x - j i| := by
    let m : ℝ := (P (N+i):ℝ)*r i
    have hm' : 0 < m := lt_of_lt_of_le zero_lt_one hm
    change m * |x - (j i:ℝ)/m| = |m*x - j i|
    conv_lhs => lhs; rw [← abs_of_pos hm']
    rw [← abs_mul, mul_sub, mul_div_cancel₀ _ hm'.ne']
  have hl := (hr i).2.2
  rw [← heq] at hl
  have hbound : D (N+i) * |x-a i| ≤
      2 * B * D (N+i) * ((P (N+i):ℝ)*r i*|x-a i|) := by
    have hpos := hd (N+i)
    calc
      _ = 1 * D (N+i) * (1 * |x-a i|) := by ring
      _ ≤ _ := by gcongr; linarith
  exact (not_lt_of_ge (hbound.trans hl)) hg

#print axioms lock
#print axioms returns
end MixedRecurrence
