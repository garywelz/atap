# Lean exporter for the ATAP atlas (atap_export 0.1.1, draft)

`atap_export` turns the declaration dependency graph of one Lean theorem into an atlas bundle
under schema 0.1.0, so that a formal proof can be scored by the same pipeline as the blind
encodings. It is a **separately specified formal encoding**, not an implementation of the prose
encoder packet, and it is a further encoding to compare with the blind ones, not a ground truth.
Neither a Lean proof nor an exported graph validates W1′.

## What it does

- **Target.** The target must be a theorem; any other declaration is refused (exit code 2). It
  becomes the `conclusion`.
- **Scope cut.** Declarations whose module starts with one of the given prefixes are inside the
  cut. Other theorems inside the cut are `assertion`s, and the exporter follows what they use.
  The cut is an encoding decision, not a mathematical boundary.
- **Premises.** Every other constant used is a `premise` and is not followed: `axiom` for an
  axiom, `imported_theorem` for a theorem from outside the cut, and `definition` for anything
  else, inside the cut or outside it. Here `definition` is a pragmatic declaration class
  (definitions, structures, constructors, recursors, opaque constants), not the packet's claim
  that a proof unfolds a definition.
- **Edges** come from the constants used in each declaration's type and proof term. An edge
  A → B means that A occurs in B's type or proof term, not that B's proof unfolds A. Node
  statements are Lean signatures, not paraphrases of how the proof uses a declaration.
- **Not represented:** cases, assumptions and the tactic structure inside a proof. When a step is
  closed by an automatic tactic such as `omega`, the lemmas the tactic used internally appear as
  premises beside the ones the author cited (see the test example).
- **Dropped as infrastructure** (never drawn): equality, the connectives, numerals, the arithmetic
  operator classes, instances, and internal or auxiliary names. The list is `infraRoots` and
  `dropReason` in `AtapExport/Export.lean`. Choosing it is an encoding decision that cuts both
  ways: a substantive theorem under a dropped namespace (for example `Function` or `Classical`)
  disappears with the notation, while kernel and elaboration dependencies such as `Nat`, `Real`
  and class projections (`DivisionRing.toRing`) are kept. The filter is unchanged from 0.1.0,
  which is the baseline; any change to it gets a new version, and filter or cut sensitivity is a
  separate paired analysis, never an extra vote.
- **Dropped-name manifest.** Each export writes a manifest listing every dropped name with the
  rule that dropped it, its origins and the first declaration that used it, and separately the
  auxiliary declarations (`foo._proof_1`, `foo.match_1`) that were seen through rather than
  dropped: their own uses are attributed to the declaration that uses them. A name's `origins`
  (type, proof term or both) are gathered across all its uses in the walk, and a name reached
  through an auxiliary declaration takes the origin of the place where that declaration
  occurs; `first_used_by` names only the first declaration that used it.
- **`blind`** is set by the operator for each export, with a note saying why, as the packet leaves
  it to the operator for chat encoders.

## Versions

Lean `v4.38.0-rc2`, Mathlib commit `f43517a343d102a28b0695d05a6c71296dfd992f`, pinned in
`lakefile.toml` and `lake-manifest.json` (the same pins as `garywelz/tdap-lean`). Mathlib is
required by its git URL, not through Reservoir. Do not run `lake update`: it would move the pins.

## Use

From this folder:

    lake build atap_export
    lake env .lake/build/bin/atap_export MODULE TARGET SCOPE_PREFIXES ARGUMENT_ID CITATION EDITION DATE BLIND BLIND_NOTE MANIFEST_OUT > out.json

`SCOPE_PREFIXES` is a comma-separated list of module prefixes. `BLIND` is `true` or `false`, and
`BLIND_NOTE` says why; both go into the encoding. The bundle is written to standard output and the
dropped-name manifest to `MANIFEST_OUT`. Building a Mathlib module the first time compiles it from
source unless Mathlib's prebuilt cache (`lake exe cache get`) can be reached.

The exact commands for the exports in `data/atlas/lean-exports/2026-12-29/` are in that folder's
README.

## Tests

    lake build atap_export AtapExport.Examples.TwoNotSquare AtapExport.Examples.ExporterTests
    ./tests/run_tests.sh

The tests need no Mathlib module. They check that an axiom inside the cut is typed `axiom`, a
definition inside the cut `definition` and a theorem inside the cut `assertion`; that a
non-theorem target is refused; that `blind` is the operator's value; and that representative
names are retained (`Nat.mul_le_mul`, and `List.cons` from `omega`'s internals, under the 0.1.1
baseline) or dropped with a reason (`Eq`, every instance name).
