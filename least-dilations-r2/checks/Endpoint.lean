import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith

/-!
Scalar obstruction for the example on the Dirichlet fibre in dimension six.
The contact times t, q, u are at cuts 5, 3, 1, respectively. Coordinates
are x,y,z,w,v,b at q, c,d at positions 5,6 at t and a,h at 1,2 at u.
The hypotheses are consequences of ordering, monotonicity and the three
contacts. An incoming piece has positive length ell. Its three alternatives
describe a move in the first four, the fifth or the sixth.
-/

namespace Dilation

theorem obstruction {L t q u x y z w v b c d a h ell : ℝ}
    (box₁ : 200 ≤ x) (box₆ : b ≤ 200 * L)
    (ord₁ : x ≤ y) (ord₂ : y ≤ z) (_ord₃ : z ≤ w)
    (ord₄ : w ≤ v) (ord₅ : v ≤ b)
    (total : x + y + z + w + v + b = q)
    (cut₂ : 530*(x+y) ≥ 141*q)
    (cut₃ : 5*(x+y+z) = 2*q)
    (cut₄ : 1590*(x+y+z+w) ≥ 953*q)
    (box₅ : 200 ≤ c) (top : d ≤ 200 * L)
    (outer₅ : 8*(800+c) ≤ 25*d)
    (base : 200 ≤ a) (edge : h ≤ 200 * L)
    (outer₁ : 8*a ≤ h + 800*L)
    (before₅ : q ≤ t → v ≤ c) (after₅ : t ≤ q → d ≤ b)
    (before₁ : q ≤ u → x ≤ a) (after₁ : u ≤ q → h ≤ y)
    (duration : 0 < ell)
    (incoming : t < q →
        1590*(x+y+z+w-ell) ≥ 953*(q-ell) ∨
        w ≤ v-ell ∨ d ≤ b-ell) :
    42 < 25 * L := by
  by_contra! hL
  have qmin : 1500 ≤ q := by linarith only [box₁, ord₁, ord₂, cut₃]
  have qmax : q ≤ 1000*L := by
    linarith only [total, cut₃, ord₄, ord₅, box₆]
  have left : 1590*x ≥ 210*q := by linarith only [cut₂, cut₃, ord₂]
  have mid : 1590*z ≤ 213*q := by linarith only [cut₂, cut₃]
  have right : 1590*w ≥ 317*q := by linarith only [cut₃, cut₄]
  have last : 1590*b ≤ 320*q := by linarith only [right, ord₄, total, cut₃]
  have ht : t < q := by
    by_contra! hq
    linarith only [before₅ hq, ord₄, outer₅, top, qmin, right, hL]
  have hu : q < u := by
    by_contra! hq
    linarith only [after₁ hq, ord₂, mid, qmax, outer₁, base, hL]
  have dmin : 320 ≤ d := by linarith only [outer₅, box₅]
  have atop : a ≤ 125*L := by linarith only [outer₁,edge]
  have eq : q = 1590 := by
    apply le_antisymm
    · linarith only [before₁ hu.le, left, atop, hL]
    · linarith only [after₅ ht.le, last, dmin]
  have beq : b = 320 := by linarith only [dmin, last, eq, after₅ ht.le]
  have weq : w = 317 := by linarith only [eq, right, cut₃, total, beq, ord₄]
  rcases incoming ht with early | fifth | sixth
  · linarith only [early, eq, weq, cut₃, duration]
  · linarith only [fifth, total, cut₃, eq, weq, beq, duration]
  · linarith only [sixth, beq, dmin, duration]

end Dilation
