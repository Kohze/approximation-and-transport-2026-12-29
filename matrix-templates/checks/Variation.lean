import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

noncomputable section
namespace VariationCost

/-- Left and right contacts of a longest component around a largest interval.
The bound uses only order and the one-Lipschitz property of tent heights. -/
theorem intercept {u v x ru rv rx bu bv bx : ℝ}
    (hu : u-ru ≤ x-rx) (hv : x+rx ≤ v+rv)
    (hu' : ru ≤ rx) (hv' : rv ≤ rx)
    (hbu : bx-bu ≤ |x-u|) (hbv : bx-bv ≤ |v-x|) :
    2*bx ≤ v+bv-u+bu := by
  have lu : 0 ≤ x-u := by linarith
  have lv : 0 ≤ v-x := by linarith
  rw [abs_of_nonneg lu] at hbu
  rw [abs_of_nonneg lv] at hbv
  linarith

theorem affineQuotient {a b k l x y : ℝ} (h : b ≤ a)
    (hx : 0 < x) (hxy : x ≤ y) :
    ((a+k*y)-(b+l*y))/y ≤ ((a+k*x)-(b+l*x))/x := by
  rw [div_le_div_iff₀ (hx.trans_le hxy) hx]
  linarith [mul_nonneg (sub_nonneg.mpr h) (sub_nonneg.mpr hxy)]

structure Node where
  x : ℝ
  f : ℝ
  q : ℝ
  h : ℝ
  k : ℝ
  D : ℝ
  pos : 0 < x
  qpos : 0 ≤ q

def K (a : Node) := a.f + a.x*a.q
def p (a : Node) := (a.f-a.D)/a.x
def Good (a : Node) : Prop := a.D ≤ K a - a.x*a.k
def charge (a b : Node) := (b.f-a.f-p a*(b.x-a.x))/b.x

structure Step (a b : Node) : Prop where
  inc : a.x < b.x
  fsec : b.f-a.f = a.h*(b.x-a.x)
  ksec : K b-K a = a.k*(b.x-a.x)
  fall : b.q ≤ a.q
  concave : b.k ≤ a.k
  scan : b.D = max a.D (b.f-b.x*b.h)

def Local (a : Node) : Prop := a.f-a.x*a.h ≤ K a-a.x*a.k

theorem finalLocal (a : Node) (hk : a.k = 0) (hh : a.h = 0) : Local a := by
  unfold Local K
  rw [hh,hk]
  linarith [mul_nonneg a.pos.le a.qpos]

theorem localStep {a b : Node} (s : Step a b) : Local a := by
  have h := s.ksec
  unfold K at h
  have he : (b.x-a.x)*(a.k-a.h-a.q) ≤ 0 := by
    linarith [s.fsec,mul_nonneg b.pos.le (sub_nonneg.mpr s.fall)]
  have he' : a.k-a.h-a.q ≤ 0 := by
    by_contra ht
    have hh := mul_pos (sub_pos.mpr s.inc) (lt_of_not_ge ht)
    exact (not_lt_of_ge he) hh
  unfold Local K
  linarith [mul_nonpos_of_nonneg_of_nonpos a.pos.le he']

theorem initial {a : Node} (h : Local a) (hk : a.x*a.k ≤ K a)
    (hd : a.D = max 0 (a.f-a.x*a.h)) : Good a := by
  unfold Good
  rw [hd]
  exact max_le (sub_nonneg.mpr hk) h

theorem propagate {a b : Node} (s : Step a b)
    (ha : Good a) (hb : Local b) : Good b := by
  unfold Good at ha ⊢
  rw [s.scan]
  refine max_le ?_ hb
  linarith [s.ksec,mul_nonneg b.pos.le (sub_nonneg.mpr s.concave)]

theorem chargeBound {a b : Node} (s : Step a b)
    (ha : Good a) : charge a b ≤ a.q-b.q := by
  have hp : a.k-a.q ≤ p a := by
    unfold p
    rw [le_div_iff₀ a.pos]
    unfold Good K at ha
    linarith
  have hs := s.ksec
  unfold K at hs
  unfold charge
  rw [div_le_iff₀ b.pos]
  linarith [mul_le_mul_of_nonneg_right hp (sub_nonneg.mpr s.inc.le)]

/-- Start with charge zero. Each edge pays for the newly added slope;
the first threshold is interpolated freely. -/
inductive Run : Node → Node → ℝ → Prop
 | start (a : Node) : Run a a 0
 | next {a b c : Node} {r : ℝ} :
    Run a b r → Step b c → Local c → Run a c (r+charge b c)

theorem accumulated {a b : Node} {r : ℝ} (hr : Run a b r) (ha : Good a) :
    Good b ∧ r ≤ a.q-b.q := by
  induction hr with
  | start => exact ⟨ha,by linarith⟩
  | next _ s h ih =>
    obtain ⟨hb,hh⟩ := ih
    exact ⟨propagate s hb h,by linarith [chargeBound s hb]⟩

theorem budget {a b : Node} {r B : ℝ} (hr : Run a b r)
    (ha : Good a) (hb : a.q ≤ 2*B) : r/2 ≤ B := by
  linarith [(accumulated hr ha).2,b.qpos]

#print axioms intercept
#print axioms affineQuotient
#print axioms initial
#print axioms localStep
#print axioms finalLocal
#print axioms budget
end VariationCost
