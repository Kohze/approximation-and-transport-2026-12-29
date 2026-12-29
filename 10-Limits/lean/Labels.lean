import Mathlib.Algebra.Ring.Basic
import Mathlib.Tactic.Ring

/-!
Congruence calculations for line limits.
Over R = Z/mZ the predicate primitive means that the entries generate
the unit ideal, expressed by the existence of a determinant-one partner.
The proof also works over any commutative ring.
-/
namespace CongruenceLines

variable {R : Type*} [CommRing R]

def det (u v : R × R) : R := u.1*v.2 - u.2*v.1
def primitive (u : R × R) : Prop := ∃ v, det u v = 1
def column (u v : R × R) (k l : R) : R × R :=
    (k*u.1+l*v.1,k*u.2+l*v.2)

/-- The line index is read from the determinant, independently of the
other coordinate in the basis. -/
theorem line_index {u v : R × R} (h : det u v = 1) (k l : R) :
    det u (column u v k l) = l := by
  calc
    _ = l * det u v := by unfold det column; dsimp; ring
    _ = l := by rw [h,mul_one]

theorem basis_coordinates {u v : R × R} (h : det u v = 1) (b : R × R) :
    column u v (det b v) (det u b) = b := by
  apply Prod.ext
  · calc
      _ = b.1 * det u v := by unfold column det; dsimp; ring
      _ = b.1 := by rw [h,mul_one]
  · calc
      _ = b.2 * det u v := by unfold column det; dsimp; ring
      _ = b.2 := by rw [h,mul_one]

theorem unique_coordinates {u v : R × R} (h : det u v = 1)
    (b : R × R) (k l : R) : column u v k l = b ↔ k = det b v ∧ l = det u b := by
  constructor
  · intro eq
    subst b
    constructor
    · calc
        k = k * det u v := by rw [h,mul_one]
        _ = _ := by unfold column det; dsimp; ring
    · exact (line_index h _ _).symm
  · rintro ⟨rfl,rfl⟩
    exact basis_coordinates h _

theorem primitive_of_unit_line {u v : R × R} (h : det u v = 1) :
    primitive v := by
  refine ⟨(-u.1,-u.2), ?_⟩
  calc
    _ = det u v := by unfold det; dsimp; ring
    _ = 1 := h

/-- Equal support on line one recovers the first residue column. In fact
one inclusion already suffices. -/
theorem recover_label {u w : R × R} (hu : primitive u)
    (h : ∀ b, primitive b → det u b = 1 → det w b = 1) : w = u := by
  obtain ⟨v,hv⟩ := hu
  have hw := h v (primitive_of_unit_line hv) hv
  let b := column u v 1 1
  have hb : det u b = 1 := line_index hv _ _
  have hwb := h b (primitive_of_unit_line hb) hb
  have hwu : det w u = 0 := by
    calc
      _ = det w b - det w v := by unfold b column det; dsimp; ring
      _ = 0 := by rw [hwb,hw,sub_self]
  have huw : det u w = 0 := by
    calc
      _ = -(det w u) := by unfold det; ring
      _ = 0 := by rw [hwu,neg_zero]
  calc
    w = column u v (det w v) (det u w) := (basis_coordinates hv _).symm
    _ = u := by rw [hw,huw]; unfold column; simp

#print axioms line_index
#print axioms unique_coordinates
#print axioms recover_label
end CongruenceLines
