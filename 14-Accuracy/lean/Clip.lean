import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith

/-! Local clipping and the finite version of inversion for a positive threshold.
A mark (r,w) with r=0 is at the left endpoint. A possible separate mass at
infinity contributes zero to all three finite readings. -/
noncomputable section
namespace Accuracy

theorem tie_bound {a b u v e : ℝ} (ha : u-a ≤ e) (hb : b-v ≤ e)
    (ht : u=v) : b-a ≤ 2*e := by linarith

theorem clip {a b e : ℝ} (hab : a ≤ b) (he : 0 ≤ e) :
    let gap := max (b-a-2*e) 0
    let x := (a+b-gap)/2
    let y := (a+b+gap)/2
    x+y=a+b ∧ a≤x ∧ x≤a+e ∧ y≤b ∧ b-e≤y ∧ x≤y ∧
      (x=y ↔ b-a ≤ 2*e) := by
  dsimp only
  rcases le_total (b-a-2*e) 0 with h|h
  · rw [max_eq_right h]
    constructor
    · linarith
    refine ⟨by linarith, by linarith, by linarith, by linarith, by linarith, ?_⟩
    constructor <;> intro <;> linarith
  · rw [max_eq_left h]
    constructor
    · linarith
    refine ⟨by linarith, by linarith, by linarith, by linarith, by linarith, ?_⟩
    constructor <;> intro <;> linarith

structure Atom where
  r : ℝ
  w : ℝ

def response (c : ℝ) (p : Atom) : ℝ :=
  if p.r ≤ c then p.w else c * (p.w/p.r)

def slope (c : ℝ) (p : Atom) : ℝ :=
  if p.r ≤ c then 0 else p.w/p.r

def count (c : ℝ) (p : Atom) : ℝ :=
  if p.r ≤ c then p.w else 0

def total (f : Atom → ℝ) : List Atom → ℝ
  | [] => 0
  | p :: ps => f p + total f ps

theorem recover (c : ℝ) (ps : List Atom) :
    total (response c) ps - c * total (slope c) ps = total (count c) ps := by
  induction ps with
  | nil => simp [total]
  | cons p ps ih =>
    simp only [total,response,slope,count]
    by_cases h : p.r ≤ c
    · rw [ite_eq_left h, ite_eq_left h, ite_eq_left h]
      linarith
    · rw [ite_eq_right h, ite_eq_right h, ite_eq_right h]
      linarith

theorem exact_increment (c h : ℝ) (hh : 0 ≤ h) (ps : List Atom)
    (avoid : ∀ p ∈ ps, c < p.r → c+h < p.r) :
    total (response (c+h)) ps =
      total (response c) ps + h * total (slope c) ps := by
  induction ps with
  | nil => simp [total]
  | cons p ps ih =>
    have ih' := ih (fun z hz => avoid z (List.mem_cons_of_mem _ hz))
    simp only [total,response,slope]
    rcases le_or_gt p.r c with h₁|h₁
    · rw [ite_eq_left (show p.r ≤ c+h by linarith), ite_eq_left h₁, ite_eq_left h₁]
      linarith
    · have h₂ := avoid p (List.mem_cons_self ..) h₁
      rw [ite_eq_right (not_le_of_gt h₂), ite_eq_right (not_le_of_gt h₁), ite_eq_right (not_le_of_gt h₁)]
      linarith

#print axioms tie_bound
#print axioms clip
#print axioms recover
#print axioms exact_increment
end Accuracy
