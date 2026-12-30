import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

noncomputable section
namespace ClippedRow

/-- Each row entry stores its displacement after clipping (or taking
positive parts), a test coefficient and a guaranteed reserve. -/
structure Entry where
  dx : ℝ
  c : ℝ
  z : ℝ

def test (lam : ℝ) (u : Entry) : Prop :=
  u.z ≤ (u.c - lam)*u.dx

theorem bottom {lam c W t : ℝ} (hc : c ≤ lam) (hW : t ≤ W) :
    test lam ⟨0-W, c, (lam-c)*t⟩ := by
  change (lam-c)*t ≤ (c-lam)*(0-W)
  linarith [mul_nonneg (sub_nonneg.mpr hc) (sub_nonneg.mpr hW)]

theorem outer {lam c x : ℝ}
    (h : (c ≤ lam ∧ x ≤ 0) ∨ (lam ≤ c ∧ 0 ≤ x)) :
    test lam ⟨x,c,0⟩ := by
  change 0 ≤ (c-lam)*x
  rcases h with ⟨a,b⟩ | ⟨a,b⟩
  · exact mul_nonneg_of_nonpos_of_nonpos (sub_nonpos.mpr a) b
  · exact mul_nonneg (sub_nonneg.mpr a) b

def sm (f : Entry → ℝ) : List Entry → ℝ
  | [] => 0
  | u :: us => f u + sm f us

theorem total {lam : ℝ} {us : List Entry} (h : ∀ u ∈ us, test lam u) :
    lam * sm Entry.dx us + sm Entry.z us ≤ sm (fun u => u.c*u.dx) us := by
  induction us with
  | nil => simp [sm]
  | cons u us ih =>
    have hu := h u (by simp)
    unfold test at hu
    have hr := ih (fun v hv => h v (List.mem_cons_of_mem u hv))
    simp only [sm]
    linarith

/-- The extra displacement created by lower clipping is paid for
even when the common coefficient is negative. Here t = min(e,θ). -/
theorem compensation {a b B d t e M Z : ℝ}
    (hb : 0 ≤ b) (ha : b ≤ a) (hB : 0 ≤ B) (ht : 0 ≤ t)
    (hM : 0 ≤ M) (hM' : M ≤ b*e) (balance : B*e ≤ (d-B)*t)
    (reserve : b*(d+a-B-b)*t ≤ Z) : 0 ≤ (a-B)*M+Z := by
  have ha' := hb.trans ha
  have v := mul_nonneg (mul_nonneg hb (sub_nonneg.mpr ha)) ht
  linarith [mul_le_mul_of_nonneg_left balance hb, mul_nonneg ha' hM,
    mul_le_mul_of_nonneg_left hM' hB]

/-- The common signed test covers dispersion (k=0) and the negative
of the opening support functional (k at least d-B). The coefficient
on the middle group has already been replaced by its mean. -/
theorem clippingBound {a b B d t e k : ℝ} {us : List Entry}
    (hb : 0 ≤ b) (ha : b ≤ a) (hB : 0 ≤ B) (ht : 0 ≤ t)
    (hM : 0 ≤ sm Entry.dx us) (hM' : sm Entry.dx us ≤ b*e)
    (balance : B*e ≤ (d-B)*t)
    (reserve : b*(d+a-B-b)*t ≤ sm Entry.z us)
    (h : ∀ u ∈ us, test (a-B-k) u) :
    0 ≤ sm (fun u => u.c*u.dx) us + k*sm Entry.dx us := by
  linarith [total h, compensation hb ha hB ht hM hM' balance reserve]

theorem partialDispersion {r k M H HW S D : ℝ}
    (h : 0 ≤ -H+HW+k*M) (hk : 0 ≤ k) (hm : r+M ≤ S)
    (hs : k*S-H ≤ D) : k*r-HW ≤ D := by
  linarith [mul_le_mul_of_nonneg_left hm hk]

end ClippedRow
