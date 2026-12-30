import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Common coefficient bounds for the two outer runs in draft 18.
Blocks are stored from the cut towards the exterior. Lengths are allowed
to be arbitrary nonnegative reals. A speed is the fraction of pluses. -/
noncomputable section
namespace WindowCost

structure Block where
  len : ℝ
  speed : ℝ
  size : 0 ≤ len
  lower : 0 ≤ speed
  upper : speed ≤ 1

def width : List Block → ℝ
  | [] => 0
  | b :: L => width L + b.len

def count : List Block → ℝ
  | [] => 0
  | b :: L => count L + b.len * b.speed

theorem feasible (L : List Block) : 0 ≤ count L ∧ count L ≤ width L := by
  induction L with
  | nil => simp [width,count]
  | cons b L ih =>
    rw [width,count]
    exact ⟨add_nonneg ih.1 (mul_nonneg b.size b.lower),
      add_le_add ih.2 (mul_le_of_le_one_right b.size b.upper)⟩

/-- Left list records blocks in reverse order. Right list uses forward order. -/
def invLeft : List Block → ℝ
  | [] => 0
  | b :: L => invLeft L + (width L - count L) * b.len * b.speed

def invRight : List Block → ℝ
  | [] => 0
  | b :: L => invRight L + b.len * (1 - b.speed) * count L

def charge (A : ℝ → ℝ) : List Block → ℝ
  | [] => 0
  | b :: L => charge A L +
      ((width L+b.len)*A (width L+b.len)-width L*A (width L))*b.speed

theorem prependLeft {i p k t g : ℝ}
    (hp : 0 ≤ p) (hi : p ≤ i) (hk : 0 ≤ k) (ht : 0 ≤ t) (hu : t ≤ 1)
    (hg : 0 ≤ g) (hs : g ≤ k) :
    0 ≤ (i-p)*k*t + g*(p-i*t) := by
  rcases le_total (i*t) p with h|h
  · exact add_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.mpr hi) hk) ht)
      (mul_nonneg hg (sub_nonneg.mpr h))
  · have u := mul_nonneg (sub_nonneg.mpr hs) (sub_nonneg.mpr h)
    have v := mul_nonneg (mul_nonneg hk hp) (sub_nonneg.mpr hu)
    linarith

theorem prependRight {i p k t g : ℝ}
    (hp : 0 ≤ p) (hi : p ≤ i) (hk : 0 ≤ k) (ht : 0 ≤ t) (hu : t ≤ 1)
    (hg : 0 ≤ g) (hs : g ≤ k) :
    0 ≤ k*(1-t)*p + g*(i*t-p) := by
  rcases le_total p (i*t) with h|h
  · exact add_nonneg (mul_nonneg (mul_nonneg hk (sub_nonneg.mpr hu)) hp)
      (mul_nonneg hg (sub_nonneg.mpr h))
  · have u := mul_nonneg (sub_nonneg.mpr hs) (sub_nonneg.mpr h)
    have v := mul_nonneg (mul_nonneg hk ht) (sub_nonneg.mpr hi)
    linarith

/-- A is indexed by the prefix length. -/
theorem prefixBound (A : ℝ → ℝ)
    (hA : ∀ i k, 0 ≤ i → 0 ≤ k → 0 ≤ A i-A (i+k) ∧ A i-A (i+k) ≤ k)
    (L : List Block) :
    A (width L) * count L ≤ invLeft L + charge A L := by
  induction L with
  | nil => simp [count,invLeft,charge]
  | cons b L ih =>
    obtain ⟨hp,hi⟩ := feasible L
    obtain ⟨lo,up⟩ := hA (width L) b.len (hp.trans hi) b.size
    have H := prependLeft hp hi b.size b.lower b.upper lo up
    rw [width,count,invLeft,charge]
    linarith

/-- B is indexed by the suffix length, i.e. B(i) here is B_{d-i} in the paper. -/
theorem suffixBound (B : ℝ → ℝ)
    (hB : ∀ i k, 0 ≤ i → 0 ≤ k → 0 ≤ B (i+k)-B i ∧ B (i+k)-B i ≤ k)
    (L : List Block) :
    B (width L) * count L ≤ invRight L + charge B L := by
  induction L with
  | nil => simp [count,invRight,charge]
  | cons b L ih =>
    obtain ⟨hp,hi⟩ := feasible L
    obtain ⟨lo,up⟩ := hB (width L) b.len (hp.trans hi) b.size
    have H := prependRight hp hi b.size b.lower b.upper lo up
    rw [width,count,invRight,charge]
    linarith

/-- Removing the middle inversions changes the supporting slope by k-u. -/
theorem middleIdentity (m n a k u p z e g l r : ℝ)
    (h : m*n-e+g*(p-z)-(m*n-(a-p)*(m-p)) = (p-l)*(p-r)) :
    m*n-(e+(k-u)*(m-u-z))+(g+k-u)*(p-z)-
       (m*n-(a-p)*(m-p)-(k-u)*(m-u-p)) = (p-l)*(p-r) := by
  linarith

#print axioms prefixBound
#print axioms suffixBound
#print axioms middleIdentity
end WindowCost
