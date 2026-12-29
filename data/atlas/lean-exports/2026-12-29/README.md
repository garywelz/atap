# Lean exports, 2026-12-29

Encodings made by `lean/` (`atap_export` 0.1.0, draft), Lean `v4.38.0-rc2`, Mathlib commit
`f43517a343d102a28b0695d05a6c71296dfd992f`. **These are not test-set data**: they count for no
hypothesis and change no result. They are the first formal comparison reported in the methods
paper draft (section 9).

| File | Theorem | Cut | Nodes / edges | W1′ waist (with / without definitions) |
|---|---|---|---|---|
| `irrational_sqrt_two.lean-export.json` | Mathlib `irrational_sqrt_two` | module `Mathlib.NumberTheory.Real.Irrational` | 61 / 80 (4 derived, 57 premises, 45 of them definitions) | no / no |
| `two_not_square.lean-export.json` | test example `AtapExport.Examples.two_not_square` | `AtapExport.Examples` | 20 / 23 | no / no |

- **√2.** Mathlib proves it from `Nat.Prime.irrational_sqrt` (the square root of any prime is
  irrational), which rests on `irrational_sqrt_natCast_iff` and
  `irrational_sqrt_ratCast_iff_of_nonneg`. That is a different argument from the parity proof of
  the calibration (Hammack 6.1). The four derived nodes form a chain that series contraction
  absorbs into the target, so there is no derived dominator; no local waist either. All five
  calibration encodings of √2 had a waist (ledger L-020).
- **Two is not a square.** Several premises (`Int.sub_nonneg_of_le`, `List.cons`, …) come from the
  `omega` tactic's internals, not from the proof's own text.

Each `*.w1prime.json` was computed with `score_w1p.py` (copied here), the procedure used for the
test-set profiles: pipeline 0.2.0 and `moves.remove_premise`, pre-registration §§4–5, with the
frozen blobs asserted. Validation: `schema_errors` and `check_bundle` both empty.
