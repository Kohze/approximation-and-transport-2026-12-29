import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity

/- Explicit constants in the short-arm estimates of drafts 58 and 65. -/
namespace ShortArms

/-- Sorted intervals with disjoint interiors meeting [a,b]. -/
theorem packing {a b d : ℝ} (hd : 0 < d) {n k : ℕ}
    (l r : ℕ → ℝ) (size : b-a ≤ (k:ℝ)*d)
    (hits : ∀ i < n, a ≤ r i ∧ l i ≤ b)
    (lengths : ∀ i < n, d ≤ r i - l i)
    (order : ∀ i, i+1 < n → r i ≤ l (i+1)) :
    n ≤ k+2 := by
  by_contra! h
  have grow : ∀ j : ℕ, j+1 < n → a+(j:ℝ)*d ≤ l (j+1) := by
    intro j
    induction j with
    | zero =>
      intro h0
      have h' := (hits 0 (Nat.lt_trans (Nat.zero_lt_succ _) h0)).1
      simpa using h'.trans (order 0 h0)
    | succ j ih =>
      intro h1
      have h0 := Nat.lt_trans (Nat.lt_succ_self (j+1)) h1
      have hp := ih h0
      rw [Nat.cast_succ,add_mul,one_mul]
      linarith only [hp,lengths (j+1) h0,order (j+1) h1]
  have hg := grow (k+1) h
  rw [Nat.cast_succ,add_mul,one_mul] at hg
  linarith only [hd,hg,(hits (k+1+1) h).2,size]

theorem nineteen {a b d h : ℝ} (hd : 0 < d) {n : ℕ}
    (l r : ℕ → ℝ) (short : b-a ≤ d) (wide : h ≤ 8*d)
    (hits : ∀ i < n, a-h ≤ r i ∧ l i ≤ b+h)
    (lengths : ∀ i < n, d ≤ r i - l i)
    (order : ∀ i, i+1 < n → r i ≤ l (i+1)) :
    n ≤ 19 :=
  packing (k:=17) hd l r (by norm_num; linarith) hits lengths order

/-- The factor 255^(-49/25) is encoded by a nonnegative root.
The geometric ratio for the scalar arm sum must be at most 9/10. -/
theorem endpoint_bound {x u : ℝ}
    (root : x^25 * 255^49 = 1) (hu : u ≤ 9/10) :
    2*2*2*19*2*8*x/(1-u) < 1/2 := by
  have hx' : x < 1/50000 := by
    by_contra! bad
    have h := pow_le_pow_left₀ (by norm_num : (0:ℝ) ≤ 1/50000) bad 25
    have v := mul_le_mul_of_nonneg_right h (by norm_num : (0:ℝ) ≤ 255^49)
    rw [root] at v
    norm_num at v
  apply (div_lt_iff₀ (by linarith : 0 < 1-u)).mpr
  linarith

/-- The robust-core argument sums over all possible rational thresholds.
Here z bounds the sum of reciprocals of k^(19/5). -/
theorem two_ends {x z u : ℝ} (hx : 0 ≤ x)
    (root : x^10 * 62^19 = 1) (hu : u ≤ 94/100) (hz : z ≤ 6/5) :
    48*z*x/(1-u) < 1/2 := by
  have hx' : x < 1/2400 := by
    by_contra! bad
    have h := pow_le_pow_left₀ (by norm_num : (0:ℝ) ≤ 1/2400) bad 10
    have v := mul_le_mul_of_nonneg_right h (by norm_num : (0:ℝ) ≤ 62^19)
    rw [root] at v
    norm_num at v
  apply (div_lt_iff₀ (by linarith : 0 < 1-u)).mpr
  linarith [mul_le_mul_of_nonneg_right hz hx]

end ShortArms
