import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum

namespace CutInterval

def allowed (J : ℝ → Prop) (z T a x : ℝ) : Prop :=
  J (1 / (a + x)) ∧ a + z + x ≤ T

/-- If two outside digits can be followed by admissible tails, then
the entire middle cylinder is admissible. -/
theorem wholeMiddle {J : ℝ → Prop}
    (convex : ∀ {p q u : ℝ}, J p → J q → p ≤ u → u ≤ q → J u)
    {z T a b c x y : ℝ} (ha : 0 < a) (ab : a + 1 ≤ b) (bc : b + 1 ≤ c)
    (hx : 0 ≤ x) (hx' : x ≤ 1) (hy : 0 ≤ y)
    (left : allowed J z T a x) (right : allowed J z T c y) :
    ∀ u : ℝ, 0 ≤ u → u ≤ 1 → allowed J z T b u := by
  intro u hu hu'
  have ax : 0 < a + x := by linarith
  have bu : 0 < b + u := by linarith
  refine ⟨convex right.1 left.1 ?_ ?_, ?_⟩
  · exact one_div_le_one_div_of_le bu (by linarith)
  · exact one_div_le_one_div_of_le ax (by linarith)
  · linarith [right.2]

noncomputable def weight (a r : ℝ) : ℝ := (1+r)/((a+r)*(1+a+r))

private theorem upper {x b p c : ℝ} (hb : 0 ≤ b) (hp : 0 ≤ p)
    (eq : x^4 = p^3) (le : p ≤ c) (e : c^3 < b^4) : x < b := by
  by_contra! contra
  have h := pow_le_pow_left₀ hb contra 4
  have k := pow_le_pow_left₀ hp le 3
  linarith only [eq,h,k,e]

theorem unsafeWeight {r x y : ℝ} (hr : 0 ≤ r)
    (hx : x^4 = (weight 1 r)^3) (hy : y^4 = (weight 2 r)^3)
    :
    x + y < 866/1000 := by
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

  linarith only [a,b]
#print axioms wholeMiddle
#print axioms unsafeWeight
end CutInterval
