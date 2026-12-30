import Mathlib.Data.Nat.GCD.Basic
import Mathlib.Tactic.Ring

namespace TranslateHeight

/-- If g_j and the pairwise divisor divide Q, their gcd is large enough.
The application uses a=g_j, b=gcd(i-j,Q), c=g_i. -/
theorem divisorBound (Q a b c : ℕ) (hQ : 0 < Q)
    (ha : a ∣ Q) (hb : b ∣ Q) (pc : 0 < c) (hc : Nat.gcd a b ∣ c) :
    a * b ≤ c * Q := by
  calc
    a * b = Nat.gcd a b * Nat.lcm a b := (Nat.gcd_mul_lcm a b).symm
    _ ≤ c * Q := Nat.mul_le_mul (Nat.le_of_dvd pc hc)
        (Nat.le_of_dvd hQ (Nat.lcm_dvd ha hb))

/-- The arithmetic part for positions j and j + k. -/
theorem forward (Q x k q : ℕ) (hQ : 0 < Q) :
    Nat.gcd x Q * Nat.gcd k Q ≤ Nat.gcd (x + k*q) Q * Q := by
  apply divisorBound Q _ _ _ hQ (Nat.gcd_dvd_right x Q)
    (Nat.gcd_dvd_right k Q) (Nat.gcd_pos_of_pos_right _ hQ)
  have h := Nat.gcd_dvd_left (Nat.gcd x Q) (Nat.gcd k Q)
  have f := Nat.gcd_dvd_right (Nat.gcd x Q) (Nat.gcd k Q)
  exact Nat.dvd_gcd (Nat.dvd_add
    (Nat.dvd_trans h (Nat.gcd_dvd_left x Q))
    (Nat.dvd_mul_right_of_dvd (Nat.dvd_trans f (Nat.gcd_dvd_left k Q)) q))
    (Nat.dvd_trans h (Nat.gcd_dvd_right x Q))

end TranslateHeight
