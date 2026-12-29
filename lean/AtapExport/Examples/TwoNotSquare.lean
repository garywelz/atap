/-
A small core-Lean example for testing the exporter: 2 is not the square of a
natural number, by cases on whether n ≤ 1. No Mathlib.
-/
namespace AtapExport.Examples

theorem sq_le_one {n : Nat} (h : n ≤ 1) : n * n ≤ 1 := by
  have := Nat.mul_le_mul h h
  simpa using this

theorem sq_ge_four {n : Nat} (h : 2 ≤ n) : 4 ≤ n * n := by
  have := Nat.mul_le_mul h h
  simpa using this

theorem two_not_square (n : Nat) : n * n ≠ 2 := by
  intro hn
  rcases Nat.lt_or_ge n 2 with h | h
  · have := sq_le_one (Nat.le_of_lt_succ h)
    omega
  · have := sq_ge_four h
    omega

end AtapExport.Examples
