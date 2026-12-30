import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith

/-! Four-contact obstruction after multiplying all heights by 100.
The input inequalities are the linear consequences of the four designated
contacts, the box constraints and the order of the coordinates. Counts are
relaxed to nonnegative real variables in the final estimate. -/
namespace PowerEndpoint

theorem order {L r s t u x y i j : ℝ} (hL : 1000*L ≤ 1395)
    (low6 : 600 ≤ 612*r) (high6 : 406*r ≤ 300*L)
    (low4 : 400 ≤ 406*s) (high4 : 672*s ≤ 500*L)
    (x7 : 134*r ≤ x) (y4 : y ≤ 102*s)
    (i8 : 69*(i+700) ≤ 40000*L) (j3 : 966-600*L ≤ j)
    (before : 1018*r ≤ t → x ≤ i)
    (after : u ≤ 1078*s → j ≤ y) :
    t < 1018*r ∧ 1018*r < 1078*s ∧ 1078*s < u := by
  constructor
  · by_contra! h
    linarith only [low6, x7, before h, i8, hL]
  constructor
  · linarith only [low4, high6, hL]
  · by_contra! h
    linarith only [after h, y4, j3, high4, hL]

theorem pinch {L r s x7 x8 x9 y1 y2 y3 y4 : ℝ}
    (tail : x7+x8+x9 = 406*r) (bound7 : 134*r ≤ x7)
    (ord7 : x7 ≤ x8) (base9 : 138 ≤ x9)
    (head : y1+y2+y3+y4 = 406*s) (bound4 : y4 ≤ 102*s)
    (ord3 : y3 ≤ y4) (box2 : 69*(y1+y2) ≤ 10000*L) :
    1 ≤ r ∧ 6969*s ≤ 5000*L ∧
    x8-x7 + 2*(x7-134*r) + (x9-138) = 138*(r-1) ∧
    69*(y4-y3+2*(102*s-y4)) ≤ 10000*L-13938*s := by
  refine ⟨?_, ?_, ?_, ?_⟩ <;> linarith

theorem middle_gap {r s x y p q : ℝ}
    (head : x ≤ 406*s) (tail : 406*r ≤ y)
    (bound : x+p+q+y ≤ 2*(x+p)) :
    q-p ≤ 406*(s-r) := by
  linarith

theorem travel {r s p q n L : ℝ}
    (hr : 1 ≤ r) (hs : 6969*s ≤ 5000*L)
    (hmon : r ≤ s)
    (start : p ≤ 206*r) (finish : 266*s ≤ q)
    (hn : 0 ≤ n) (pieces : q-p ≤ 406*n*(s-r)) :
    60 ≤ 406*n*(s-r) ∧ 6969 < 5000*L := by
  have lower : 60 ≤ 406*n*(s-r) := by linarith
  refine ⟨lower, ?_⟩
  have strict : r < s := by
    by_contra! h
    have H := mul_nonpos_of_nonneg_of_nonpos hn (sub_nonpos.mpr h)
    linarith only [H, lower]
  linarith only [hr, strict, hs]

#print axioms order
#print axioms pinch
#print axioms middle_gap
#print axioms travel
end PowerEndpoint
