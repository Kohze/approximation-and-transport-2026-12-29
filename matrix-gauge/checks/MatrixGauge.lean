import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith

namespace MatrixGauge

theorem choice {p : ℝ} (h : 2/3 < p) (h' : p ≤ 1) :
    1-p < p/2 ∧ p/2 < 2*p-1 ∧ p/2 < p ∧ p/2 < 1 := by
  constructor
  · linarith
  constructor
  · linarith
  constructor <;> linarith

theorem delayed {recent past hit actual t u v w : ℝ}
    (ht : 0 ≤ t) (h : recent ≤ past) (hh : past ≤ recent+v)
    (lo : hit-u ≤ past*t) (hi : past*t ≤ hit+u)
    (ha : actual ≤ hit) (hb : hit ≤ actual+w) :
    actual-recent*t ≤ u+v*t ∧ recent*t-actual ≤ u+w := by
  have a := mul_le_mul_of_nonneg_right h ht
  have b := mul_le_mul_of_nonneg_right hh ht
  constructor <;> linarith

theorem bootstrap {c d u : ℝ} (h : c ≤ 2) (hd : 0 ≤ d)
    (hu : u ≤ d*(1+c)) : u ≤ 3*d := by
  have hm := mul_le_mul_of_nonneg_left h hd
  linarith

end MatrixGauge
