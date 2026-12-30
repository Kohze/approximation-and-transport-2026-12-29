import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum

/- The pressure inequalities for the scalar sign construction.
   The nonnegative variable x satisfies x^4 = p^3.
   This file only treats the four-digit and failed-cut bounds. -/
namespace SignCut
noncomputable def weight (a r : ℝ) : ℝ := (1+r)/((a+r)*(1+a+r))

private theorem lower {x b p c : ℝ} (hc : 0 ≤ c)
    (hx : 0 ≤ x) (eq : x^4 = p^3) (le : c ≤ p) (e : b^4 < c^3) : b < x := by
  by_contra! contra
  have h := pow_le_pow_left₀ hx contra 4
  have k := pow_le_pow_left₀ hc le 3
  linarith only [eq,h,k,e]

private theorem upper {x b p c : ℝ} (hb : 0 ≤ b) (hp : 0 ≤ p)
    (eq : x^4 = p^3) (le : p ≤ c) (e : c^3 < b^4) : x < b := by
  by_contra! contra
  have h := pow_le_pow_left₀ hb contra 4
  have k := pow_le_pow_left₀ hp le 3
  linarith only [eq,h,k,e]

theorem unsafeWeight {r x y z : ℝ} (hr : 0 ≤ r) (hr' : r ≤ 1)
    (hx : x^4 = (weight 1 r)^3) (hy : y^4 = (weight 2 r)^3)
    (hz : z^4 = (weight 4 r)^3) :
    x + y + z < 997/1000 := by
  have a : x < 59461/100000 := by
    refine upper (c:=1/2) (by norm_num) (by unfold weight; positivity) hx ?_ (by norm_num)
    unfold weight
    apply (div_le_iff₀ (by positivity)).mpr
    nlinarith [sq_nonneg r]
  have b : y < 27057/100000 := by
    refine upper (c:=7/40) (by norm_num) (by unfold weight; positivity) hy ?_ (by norm_num)
    unfold weight
    apply (div_le_iff₀ (by positivity)).mpr
    nlinarith [sq_nonneg (14*r-5)]
  have c : z < 13120/100000 := by
    refine upper (c:=1/15) (by norm_num) (by unfold weight; positivity) hz ?_ (by norm_num)
    unfold weight
    apply (div_le_iff₀ (by positivity)).mpr
    nlinarith [sq_nonneg (1-r)]
  linarith only [a,b,c]

theorem freeWeight {r x y z t : ℝ} (hr : 0 ≤ r) (hr' : r ≤ 1)
    (px : 0 ≤ x) (py : 0 ≤ y) (pz : 0 ≤ z) (pt : 0 ≤ t)
    (hx : x^4 = (weight 1 r)^3) (hy : y^4 = (weight 2 r)^3)
    (hz : z^4 = (weight 3 r)^3) (ht : t^4 = (weight 4 r)^3) :
    1002/1000 < x + y + z + t := by
  have b : 26084/100000 < y := by
    refine lower (c:=1/6) (by norm_num) py hy ?_ (by norm_num)
    unfold weight
    apply (le_div_iff₀ (by positivity)).mpr
    nlinarith [mul_nonneg hr (sub_nonneg.mpr hr')]
  have ranges : (0 ≤ r ∧ r ≤ 1/4) ∨ (1/4 ≤ r ∧ r ≤ 1/2) ∨
      (1/2 ≤ r ∧ r ≤ 3/4) ∨ (3/4 ≤ r ∧ r ≤ 1) := by
    rcases le_total r (1/4) with h | h
    · exact Or.inl ⟨hr,h⟩
    rcases le_total r (1/2) with g | g
    · exact Or.inr (Or.inl ⟨h,g⟩)
    rcases le_total r (3/4) with j | j
    · exact Or.inr (Or.inr (Or.inl ⟨g,j⟩))
    exact Or.inr (Or.inr (Or.inr ⟨j,hr'⟩))
  rcases ranges with ⟨l,u⟩ | ⟨l,u⟩ | ⟨l,u⟩ | ⟨l,u⟩
  · have a : 54433/100000 < x := by
      refine lower (c:=4/9) (by norm_num) px hx ?_ (by norm_num)
      unfold weight
      apply (le_div_iff₀ (by positivity)).mpr
      nlinarith only [l,u,mul_nonneg (sub_nonneg.mpr l) (sub_nonneg.mpr u)]
    have c : 15510/100000 < z := by
      refine lower (c:=1/12) (by norm_num) pz hz ?_ (by norm_num)
      unfold weight
      apply (le_div_iff₀ (by positivity)).mpr
      nlinarith only [l,u,mul_nonneg (sub_nonneg.mpr l) (sub_nonneg.mpr u)]
    have d : 10573/100000 < t := by
      refine lower (c:=1/20) (by norm_num) pt ht ?_ (by norm_num)
      unfold weight
      apply (le_div_iff₀ (by positivity)).mpr
      nlinarith only [l,u,mul_nonneg (sub_nonneg.mpr l) (sub_nonneg.mpr u)]
    linarith only [a,b,c,d]
  · have a : 50297/100000 < x := by
      refine lower (c:=2/5) (by norm_num) px hx ?_ (by norm_num)
      unfold weight
      apply (le_div_iff₀ (by positivity)).mpr
      nlinarith only [l,u,mul_nonneg (sub_nonneg.mpr l) (sub_nonneg.mpr u)]
    have c : 16499/100000 < z := by
      refine lower (c:=20/221) (by norm_num) pz hz ?_ (by norm_num)
      unfold weight
      apply (le_div_iff₀ (by positivity)).mpr
      nlinarith only [l,u,mul_nonneg (sub_nonneg.mpr l) (sub_nonneg.mpr u)]
    have d : 11515/100000 < t := by
      refine lower (c:=20/357) (by norm_num) pt ht ?_ (by norm_num)
      unfold weight
      apply (le_div_iff₀ (by positivity)).mpr
      nlinarith only [l,u,mul_nonneg (sub_nonneg.mpr l) (sub_nonneg.mpr u)]
    linarith only [a,b,c,d]
  · have a : 46827/100000 < x := by
      refine lower (c:=4/11) (by norm_num) px hx ?_ (by norm_num)
      unfold weight
      apply (le_div_iff₀ (by positivity)).mpr
      nlinarith only [l,u,mul_nonneg (sub_nonneg.mpr l) (sub_nonneg.mpr u)]
    have c : 17143/100000 < z := by
      refine lower (c:=2/21) (by norm_num) pz hz ?_ (by norm_num)
      unfold weight
      apply (le_div_iff₀ (by positivity)).mpr
      nlinarith only [l,u,mul_nonneg (sub_nonneg.mpr l) (sub_nonneg.mpr u)]
    have d : 12214/100000 < t := by
      refine lower (c:=2/33) (by norm_num) pt ht ?_ (by norm_num)
      unfold weight
      apply (le_div_iff₀ (by positivity)).mpr
      nlinarith only [l,u,mul_nonneg (sub_nonneg.mpr l) (sub_nonneg.mpr u)]
    linarith only [a,b,c,d]
  · have a : 43869/100000 < x := by
      refine lower (c:=1/3) (by norm_num) px hx ?_ (by norm_num)
      unfold weight
      apply (le_div_iff₀ (by positivity)).mpr
      nlinarith only [l,u,mul_nonneg (sub_nonneg.mpr l) (sub_nonneg.mpr u)]
    have c : 17548/100000 < z := by
      refine lower (c:=28/285) (by norm_num) pz hz ?_ (by norm_num)
      unfold weight
      apply (le_div_iff₀ (by positivity)).mpr
      nlinarith only [l,u,mul_nonneg (sub_nonneg.mpr l) (sub_nonneg.mpr u)]
    have d : 12735/100000 < t := by
      refine lower (c:=28/437) (by norm_num) pt ht ?_ (by norm_num)
      unfold weight
      apply (le_div_iff₀ (by positivity)).mpr
      nlinarith only [l,u,mul_nonneg (sub_nonneg.mpr l) (sub_nonneg.mpr u)]
    linarith only [a,b,c,d]
#print axioms unsafeWeight
#print axioms freeWeight
end SignCut
