#!/usr/bin/env bash
# Tests for atap_export 0.1.1. Run from lean/ after `lake build atap_export
# AtapExport.Examples.TwoNotSquare AtapExport.Examples.ExporterTests` (no Mathlib module is needed).
set -u
cd "$(dirname "$0")/.."
OUT=$(mktemp -d)
E=.lake/build/bin/atap_export
M=AtapExport.Examples.ExporterTests
lake env $E $M $M.uses_axiom $M lean-test.uses-axiom test test 2026-12-29 false test "$OUT/m1.json" > "$OUT/uses_axiom.json" || { echo "FAIL: export of uses_axiom"; exit 1; }
lake env $E $M $M.double $M lean-test.double test test 2026-12-29 false test "$OUT/m2.json" > "$OUT/double.json" 2> "$OUT/double.err"
rc=$?
lake env $E AtapExport.Examples.TwoNotSquare AtapExport.Examples.two_not_square AtapExport.Examples lean-test.two-not-square test test 2026-12-29 false test "$OUT/m3.json" > "$OUT/two.json" || { echo "FAIL: export of two_not_square"; exit 1; }
python3 -I tests/check_exports.py "$OUT" "$rc"
