import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

/- Finite checks for the spectral estimates of draft 67. The proof
allows an arbitrary joint law of two words. It uses no independence
between the left and right amplitudes at a given prime. -/
namespace CubeTruncation
open Finset
noncomputable section

def keep (L X Y : ℝ) : ℝ :=
  if X ≤ L ∧ Y ≤ L then 1 else 0

theorem point {a b L d X Y : ℝ} (hd : 0 < d)
    (hx : a+d ≤ L) (hy : b+d ≤ L) :
    d^2 * (1-keep L X Y) ≤ (X-a)^2+(Y-b)^2 := by
  unfold keep
  split
  · rw [sub_self, mul_zero]
    exact add_nonneg (sq_nonneg _) (sq_nonneg _)
  · rename_i h
    rw [sub_zero, mul_one]
    rcases le_or_gt X L with h1 | h1
    · have h2 : L < Y := lt_of_not_ge (fun he => h ⟨h1,he⟩)
      have h3 : d*d ≤ (Y-b)*(Y-b) :=
        mul_self_le_mul_self hd.le (by linarith)
      nlinarith [sq_nonneg (X-a)]
    · have h3 : d*d ≤ (X-a)*(X-a) :=
        mul_self_le_mul_self hd.le (by linarith)
      nlinarith [sq_nonneg (Y-b)]

variable {ι : Type*}

/-- If both marginal means are below a common cutoff by d, the
discarded joint weight times d^2 is bounded by the sum of variances. -/
theorem trimmed (S : Finset ι) (w X Y : ι → ℝ)
    {a b L d vx vy : ℝ}
    (hw : ∀ i ∈ S, 0 ≤ w i) (hs : ∑ i ∈ S, w i = 1)
    (hd : 0 < d) (hx : a+d ≤ L) (hy : b+d ≤ L)
    (h1 : ∑ i ∈ S, w i * (X i-a)^2 ≤ vx)
    (h2 : ∑ i ∈ S, w i * (Y i-b)^2 ≤ vy) :
    d^2 * (1 - ∑ i ∈ S, w i * keep L (X i) (Y i)) ≤ vx + vy := by
  have hh : d^2 * ((∑ i ∈ S, w i) - ∑ i ∈ S, w i * keep L (X i) (Y i)) ≤
      (∑ i ∈ S, w i * (X i-a)^2) + ∑ i ∈ S, w i * (Y i-b)^2 := by
    rw [← sum_sub_distrib, mul_sum, ← sum_add_distrib]
    refine sum_le_sum fun i hi => ?_
    have h := mul_le_mul_of_nonneg_left (point (X:=X i) (Y:=Y i) hd hx hy) (hw i hi)
    linarith
  rw [hs] at hh
  exact hh.trans (add_le_add h1 h2)

/-- An information cutoff is a lower bound on every kept squared entry. -/
theorem support (S A : Finset ι) (q : ι → ℝ) {m : ℝ}
    (hs : A ⊆ S) (hn : ∀ i ∈ S, 0 ≤ q i) (hu : ∑ i ∈ S, q i ≤ 1)
    (hm : ∀ i ∈ A, m ≤ q i) :
    (A.card : ℝ) * m ≤ 1 := by
  have h : ∑ _i ∈ A, m ≤ ∑ i ∈ A, q i := sum_le_sum hm
  have h' : (∑ i ∈ A, q i) ≤ ∑ i ∈ S, q i :=
    sum_le_sum_of_subset_of_nonneg hs (fun i hi _ => hn i hi)
  simpa only [sum_const, nsmul_eq_mul] using h.trans (h'.trans hu)

/-- To compare two infima with common penalty, evaluate the difference
at both minimizers, retaining the orientation of each bound. -/
theorem sandwich {α : Type*} (F G W : α → ℝ) (x y : α)
    (hx : ∀ z, F x + W x ≤ F z + W z) (hy : ∀ z, G y + W y ≤ G z + W z) :
    F x-G x ≤ F x+W x-(G y+W y) ∧ F x+W x-(G y+W y) ≤ F y-G y := by
  constructor <;> linarith [hx y,hy x]

end
end CubeTruncation
