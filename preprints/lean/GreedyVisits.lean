import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith

/- The cardinal part of the greedy near-visit count, for arbitrary
   overlap patterns. The window size here is d+1, the list is the
   interior scan range after removing the initial and final margins. -/
namespace GreedyVisits

def hits : List Bool → ℕ
  | [] => 0
  | true :: xs => 1 + hits xs
  | false :: xs => hits xs

def selected (d : ℕ) : List Bool → ℕ
  | [] => 0
  | true :: xs => 1 + selected d (xs.drop d)
  | false :: xs => selected d xs
termination_by xs => xs.length
decreasing_by all_goals simp <;> omega

theorem drop_hits (d : ℕ) (xs : List Bool) :
    hits (xs.drop d) ≤ hits xs ∧ hits xs ≤ hits (xs.drop d) + d := by
  induction d generalizing xs with
  | zero => simp
  | succ d ih =>
    cases xs with
    | nil => simp [hits]
    | cons h t =>
      have a := ih t
      cases h <;> simp [hits] <;> omega

theorem cover (d : ℕ) (xs : List Bool) :
    selected d xs ≤ hits xs ∧ hits xs ≤ (d+1)*selected d xs := by
  match xs with
  | [] => simp [hits, selected]
  | false :: ys =>
    simpa [hits, selected] using cover d ys
  | true :: ys =>
    have f := cover d (ys.drop d)
    have g := drop_hits d ys
    rw [hits, selected, Nat.mul_add, Nat.mul_one]
    omega
termination_by xs.length
decreasing_by all_goals simp <;> omega

theorem margins (d m : ℕ) (a b xs : List Bool)
    (h : a.length + b.length ≤ m) :
    selected d xs ≤ hits (a ++ xs ++ b) ∧
    hits (a ++ xs ++ b) ≤ (d+1)*selected d xs + m := by
  have add (l r : List Bool) : hits (l ++ r) = hits l + hits r := by
    induction l with
    | nil => simp [hits]
    | cons v t ih =>
      cases v <;> simp [hits, ih]
      omega
  have bound (l : List Bool) : hits l ≤ l.length := by
    induction l with
    | nil => simp [hits]
    | cons v t ih => cases v <;> simp [hits] <;> omega
  rw [add,add]
  have c := cover d xs
  have ha := bound a
  have hb := bound b
  omega

/-- Prefix-suffix estimates use disjoint strips even in very short
    pieces. A whole-block average alone provides no such restriction. -/
theorem transition_separation {a b tol s t : ℝ} (ht : 0 < tol)
    (sep : 10*tol ≤ b-a) (l : s ≤ a + 2*tol) (r : b - 2*tol ≤ t) :
    0 < t-s ∧ 6*tol ≤ t-s := by constructor <;> linarith

end GreedyVisits
