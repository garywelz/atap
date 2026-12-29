# Lean exporter for the ATAP atlas (atap_export 0.1.0, draft)

`atap_export` turns the declaration dependency graph of one Lean theorem into an atlas bundle
under schema 0.1.0, so that a formal proof can be scored by the same pipeline as the blind
encodings. It is a further encoding to compare with them, not a ground truth.

## What it does

- **Scope cut.** Declarations whose module starts with one of the given prefixes are inside the
  cut. The target theorem is the `conclusion`; other theorems inside the cut are `assertion`s, and
  the exporter follows what they use. Definitions inside the cut are `premise` nodes with subtype
  `definition`.
- **Premises.** Everything used from outside the cut is a `premise` and is not followed:
  `axiom` for an axiom, `imported_theorem` for a theorem, `definition` for any other constant.
- **Edges** come from the constants used in each declaration's type and proof term. An edge
  A → B means B uses A.
- **Dropped as infrastructure** (counted in the encoding's notes, never drawn): equality, the
  connectives, numerals, the arithmetic operator classes, instances, and internal or auxiliary
  names. The list is `infraRoots` in `AtapExport/Export.lean`. Choosing it is an encoding
  decision.
- **Auxiliary declarations** that Lean generates while elaborating a proof (`foo._proof_1`,
  `foo.match_1`) are not drawn; their uses are attributed to the declaration that uses them.
- **Not seen:** the tactic structure inside a proof. When a step is closed by an automatic
  tactic such as `omega`, the lemmas the tactic used internally appear as premises beside the
  ones the author cited (see the test example).

## Versions

Lean `v4.38.0-rc2`, Mathlib commit `f43517a343d102a28b0695d05a6c71296dfd992f` (pinned in
`lakefile.toml`, the same pins as `garywelz/tdap-lean`). Mathlib is required by its git URL, not
through Reservoir.

## Use

    lake update
    lake exe cache get          # Mathlib's prebuilt files; or build what you need from source
    lake build atap_export
    lake env .lake/build/bin/atap_export MODULE TARGET SCOPE_PREFIXES ARGUMENT_ID CITATION EDITION DATE > out.json

Example, Mathlib's √2:

    lake build Mathlib.NumberTheory.Real.Irrational
    lake env .lake/build/bin/atap_export Mathlib.NumberTheory.Real.Irrational irrational_sqrt_two \
      Mathlib.NumberTheory.Real.Irrational lean-mathlib.irrational-sqrt-two \
      "see encoding notes" "Mathlib commit f43517a343d102a28b0695d05a6c71296dfd992f, Lean v4.38.0-rc2" 2026-12-29

`AtapExport/Examples/TwoNotSquare.lean` is a small core-Lean test (2 is not the square of a
natural number) that needs no Mathlib.

Outputs and their W1′ scores: `data/atlas/lean-exports/`.
