# Lean exports, 2026-12-29

Encodings made by `lean/` (`atap_export` 0.1.1, draft), Lean `v4.38.0-rc2`, Mathlib commit
`f43517a343d102a28b0695d05a6c71296dfd992f`, at the commit that adds this version of this README.
**These are not test-set data**: they count for no hypothesis and change no result. They are the
first formal comparison reported in the methods paper draft (section 9).

"Formal comparison" here means comparing two representations of different arguments at
different grains. It is not a test of encoder agreement, and not a check of mathematical
validity.

| File | Theorem | Cut | Nodes / edges | W1′ waist (with / without definitions) |
|---|---|---|---|---|
| `irrational_sqrt_two.lean-export.json` | Mathlib `irrational_sqrt_two` | module `Mathlib.NumberTheory.Real.Irrational` | 61 / 80 (4 derived, 57 premises: 45 definitions, 12 imported theorems) | no / no |
| `two_not_square.lean-export.json` | test example `AtapExport.Examples.two_not_square` | `AtapExport.Examples` | 20 / 23 | no / no |

- **√2.** Mathlib proves it from `Nat.Prime.irrational_sqrt` (the square root of any prime is
  irrational), which rests on `irrational_sqrt_natCast_iff` and
  `irrational_sqrt_ratCast_iff_of_nonneg`. That is a different argument from the parity proof of
  the calibration (Hammack 6.1). The four derived nodes form a chain that series contraction
  absorbs into the target, so there is no derived dominator, and no local waist either. This
  shows what the export sees at the grain of declarations; it does not show that Mathlib's proof
  has no waist at a finer grain. All five calibration encodings of √2 had a waist, but **only
  with definition premises: all five lose it without them** (ledger L-020). With definitions
  removed, the export and the calibration encodings agree: no waist.
- **Two is not a square.** Several premises (`Int.sub_nonneg_of_le`, `List.cons`, …) come from the
  `omega` tactic's internals, not from the proof's own text. The source proof splits into two
  cases, which the export does not represent.
- **`blind` is false** in both, set by the operator: the exporter's author had seen the calibration
  encodings of √2 when choosing the infrastructure filter, and wrote the test example.
- **`*.dropped.json`** are the dropped-name manifests: every constant dropped as infrastructure,
  with its rule, its origins and its first user, and the auxiliary declarations seen through.
  `origins` (type, proof term or both) are gathered across all of a name's uses, and carried
  through auxiliary declarations; `first_used_by` names only the first user.

Version 0.1.1 changes no graph: the two graphs are identical to those of 0.1.0, and so are their
scores. It fixes the typing of an axiom inside the cut, refuses non-theorem targets, makes `blind`
the operator's value and adds the manifests.

## Reproduce

From `lean/`, with the pinned manifest (do not run `lake update`):

    lake build atap_export Mathlib.NumberTheory.Real.Irrational AtapExport.Examples.TwoNotSquare
    D=../data/atlas/lean-exports/2026-12-29
    ED="Mathlib commit f43517a343d102a28b0695d05a6c71296dfd992f, Lean v4.38.0-rc2"
    lake env .lake/build/bin/atap_export Mathlib.NumberTheory.Real.Irrational irrational_sqrt_two \
      Mathlib.NumberTheory.Real.Irrational lean-mathlib.irrational-sqrt-two "see encoding notes" "$ED" 2026-12-29 \
      false "the exporter is a program that reads only the Lean environment, but its author had seen the calibration encodings of the square root of 2 when choosing the infrastructure filter, so this export is not an independent blind encoding." \
      $D/irrational_sqrt_two.dropped.json > $D/irrational_sqrt_two.lean-export.json
    lake env .lake/build/bin/atap_export AtapExport.Examples.TwoNotSquare AtapExport.Examples.two_not_square \
      AtapExport.Examples lean-example.two-not-square "see encoding notes" "$ED" 2026-12-29 \
      false "the example theorem and the exporter have the same author, so this export is not an independent blind encoding." \
      $D/two_not_square.dropped.json > $D/two_not_square.lean-export.json

The files here were then re-indented with Python's `json.dump(..., indent=2, ensure_ascii=False)`,
which changes no content.

Validate and score from the repository root (Python with `networkx` and `jsonschema`, as in
`scripts/atlas/requirements.txt`):

    python3 -I -c "import json,sys; sys.path.insert(0,'scripts/atlas'); from gen_mermaid import schema_errors, check_bundle; d=json.load(open(sys.argv[1])); print(schema_errors(d), check_bundle(d))" data/atlas/lean-exports/2026-12-29/irrational_sqrt_two.lean-export.json
    python3 -I data/atlas/lean-exports/2026-12-29/score_w1p.py . data/atlas/lean-exports/2026-12-29/irrational_sqrt_two.lean-export.json data/atlas/lean-exports/2026-12-29/irrational_sqrt_two.lean-export.w1prime.json 2026-12-29

and the same for `two_not_square`. Both validations print `[] []`.

Each `*.w1prime.json` was computed with `score_w1p.py` (copied here), the procedure used for the
test-set profiles: pipeline 0.2.0 and `moves.remove_premise`, pre-registration §§4–5, with the
frozen blobs asserted. Its last argument is the date recorded on the derived records it makes
(the transform date); the scores do not depend on it.
