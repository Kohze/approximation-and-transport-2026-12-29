import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith

noncomputable section
namespace SampledSlopes

/-- An edge in scaled time. M is a bound on the magnitude of an
allowed slope. A regular cell provides two consecutive secants lying
on a single affine piece up to vertical sample error in [0,e]. -/
structure Edge where
    p : ℝ
    b : ℝ
    bad : Bool

def regular (e p b : ℝ) : Prop :=
  (p = b ∨ 4*e < |p-b|) ∧
  ∃ x y z : ℝ, 0 ≤ x ∧ x ≤ e ∧ 0 ≤ y ∧ y ≤ e ∧ 0 ≤ z ∧ z ≤ e ∧
    b + y - x - e ≤ p ∧ p ≤ b + z - y + e

theorem quantize {e p b : ℝ} (h : regular e p b) : p=b := by
  obtain ⟨h0,x,y,z,hx,hx',hy,hy',hz,hz',hl,hr⟩ := h
  rcases h0 with h|h
  · exact h
  · have H : |p-b| ≤ 4*e := abs_le.mpr ⟨by linarith, by linarith⟩
    exact False.elim (not_lt.mpr H h)

def good (M e : ℝ) (s : Edge) : Prop :=
  |s.p| ≤ M ∧ |s.b| ≤ M ∧ (s.bad = false → regular e s.p s.b)

def mass : List Edge → ℝ
  | [] => 0
  | s::ss => |s.p - s.b| + mass ss

def faults : List Edge → ℝ
  | [] => 0
  | s::ss => (if s.bad then 1 else 0) + faults ss

theorem integrate {M e : ℝ} (ss : List Edge) (h : ∀ s ∈ ss, good M e s) :
    mass ss ≤ 2*M*faults ss := by
  induction ss with
  | nil => simp [mass,faults]
  | cons s ss ih =>
    obtain ⟨ha,hb,hc⟩ := h s (by simp)
    have ht := ih (fun u hu => h u (List.mem_cons_of_mem s hu))
    simp only [mass, faults]
    cases he : s.bad with
    | false =>
        have hz := quantize (hc he)
        simpa [hz] using ht
    | true =>
        have h1 := abs_le.mp ha
        have h2 := abs_le.mp hb
        have hx : |s.p-s.b| ≤ 2*M := abs_le.mpr ⟨by linarith, by linarith⟩
        simp only [ite_true]
        linarith

/-- At a strict hull vertex the observed gap at the left endpoint
must have exceeded the activation threshold. -/
theorem active {h b b0 M C A L s : ℝ} (pos : 0 < s) (hh : 0 < h)
    (hu : h ≤ b+4*C*s-2*A*s) (hl : b ≤ b0+2*L*s)
    (scale : 4*C+10*M+2*L < 2*A) : 10*M*s < b0 := by
  linarith [mul_lt_mul_of_pos_right scale pos]

end SampledSlopes
