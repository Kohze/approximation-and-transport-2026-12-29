import Mathlib.Data.Matrix.Mul

namespace Steering
open Matrix
variable {m n K : Type} [Fintype m] [Fintype n] [DecidableEq m] [DecidableEq n]
  [CommRing K]

omit [DecidableEq n] in
theorem top (u : Matrix m n K) (v : Matrix n m K) (A : Matrix m m K)
    (h : A * (1 - u * v) = 1) :
    1 + (A * u) * v = A := by
  rw [mul_sub, mul_one, ← Matrix.mul_assoc] at h
  exact (sub_eq_iff_eq_add.mp h).symm

omit [DecidableEq n] in
theorem bottomLeft (u : Matrix m n K) (v : Matrix n m K) (A : Matrix m m K)
    (h : (1 - u * v) * A = 1) :
    (v * (1 - u * v)) * A = v := by
  rw [Matrix.mul_assoc, h, Matrix.mul_one]

theorem bottomRight (u : Matrix m n K) (v : Matrix n m K) (A : Matrix m m K)
    (h : (1 - u * v) * A = 1) :
    (v * (1 - u * v)) * A * u + (1 - v * u) = 1 := by
  rw [bottomLeft u v A h, add_comm, sub_add_cancel]

theorem reverseFactor (u : Matrix m n K) (v : Matrix n m K) :
    (1 - v * u) * v = v * (1 - u * v) := by
  rw [Matrix.sub_mul, Matrix.mul_sub, Matrix.one_mul, Matrix.mul_one, Matrix.mul_assoc]

end Steering
