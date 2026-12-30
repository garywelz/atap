/-
Test declarations for the exporter (atap_export 0.1.1): an axiom and a definition inside
the scope cut, and a theorem that uses both. Exporting `uses_axiom` with the cut
`AtapExport.Examples.ExporterTests` must type `local_axiom` as an axiom, `double` as a
definition and `double_eq` as an assertion; exporting `double` must be refused, because
it is not a theorem. No Mathlib.
-/
namespace AtapExport.Examples.ExporterTests

axiom local_axiom (n : Nat) : n + 0 = n

def double (n : Nat) : Nat := n + n

theorem double_eq (n : Nat) : double n = n + n := rfl

theorem uses_axiom (n : Nat) : double (n + 0) = n + n := by
  rw [local_axiom n, double_eq]

end AtapExport.Examples.ExporterTests
