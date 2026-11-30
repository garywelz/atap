# Atlas inventory (Phase 1)

Thirty-three arguments or variants. Every one is a **new encoding** under
[`ENCODING_PROTOCOL.md`](ENCODING_PROTOCOL.md). Where a legacy Mermaid graph exists, it is
archived unchanged as a legacy record. It is never migrated and never analyzed as atlas data.

**Categories:**

- **A**: waist test, a pre-registered *exploratory* case series (see below)
- **B**: comparison family
- **C**: calibration
- **D**: diversity
- **E**: existing corpus, re-encoded

**Columns:**

- **Legacy**: whether a legacy graph exists. Where it does, the value is its
  `legacy_archive_path` under `data/atlas/legacy/`, plus the sub-graph id where the legacy entry
  holds several arguments. Per-file sources, SHA-256 and designations are in
  [`data/atlas/legacy/MANIFEST.md`](../../data/atlas/legacy/MANIFEST.md).
- **Double**: double-encoded by two blind encoders from different model families.

**Placeholders:**

- **TBD** marks an item not yet filled.
- **pending Gary** marks a decision Gary has not yet made.
- **verify** marks an edition, chapter, section or page range that is checked before encoding.
- **Source**: the exact edition and pages are fixed in each argument record before encoding.
  Sources follow the source-access principle (`ENCODING_PROTOCOL.md` §1): prefer sources that
  are freely readable online.
- **IDs**: the `theorem_id`, `argument_id` and `variant_id` values are proposals and become
  stable once the first record is written.

## A — waist test (11; all double-encoded)

**Framing (Gary, 2026-11-30).** The waist test is a **pre-registered exploratory case series,
not a confirmatory test**. Of its 11 arguments:

- **5 have legacy graphs:** P1, P5, P7b, P10 and P11. The hypothesis developers have seen them.
- **6 are independent.** Of these, only **3 discriminate between the hypotheses: P2, P8 and P9**.

A confirmatory replication on unseen proofs is planned for Phase 2, starting with
Cantor–Schröder–Bernstein. See ledger L-013.

The P-numbers were defined in Gary's planning conversation (2026-11-29). The theorem record
holds the statement; the argument record holds the source.

| # | theorem_id | argument_id | variant_id | Argument | Legacy | Double | Source | text_policy |
|---|---|---|---|---|---|---|---|---|
| 1 | `cantor-theorem` | `cantor-theorem.cantor1891` | P1 | Cantor's theorem \|X\| < \|P(X)\|, general form | **yes**: `data/atlas/legacy/cantor-diagonal-proofs/`, sub-graph `cantor-power-set-theorem` | yes | Cantor 1891, "Ueber eine elementare Frage der Mannigfaltigkeitslehre", *Jahresbericht DMV* 1, pp. 75–78 (standard citation). EuDML lists pp. 72–78: **verify against the scan before encoding.** | public-domain-text |
| 2 | `reals-uncountable` | `reals-uncountable.nested-intervals` | P2 | Uncountability of the reals by nested intervals | no | yes | Cantor 1874, "Ueber eine Eigenschaft des Inbegriffes aller reellen algebraischen Zahlen", *J. reine angew. Math.* 77, pp. 258–262 (verified against EuDML) | public-domain-text |
| 3 | `cohen-generic-not-in-ground-model` | `cohen-generic-not-in-ground-model.TBD` | P4 | **Scope only**: the lemma that the Cohen generic real is not in the ground model. The scope target is that lemma node (`target_kind: designated_lemma`). The full P4 is deferred to Phase 2. | no | yes | **Pending source search.** An open account of the lemma, still to be found. Fall back to Kunen, *Set Theory* (2011) only if no open account is rigorous enough. | citation-only |
| 4 | `rationals-countable` | `rationals-countable.cantor` | P5 | Countability of the rationals, in the form Cantor himself gave it | **yes**: `data/atlas/legacy/cantor-diagonal-proofs/`, sub-graph `rationals-are-countable` | yes | **TBD: an open question** (possibly a height ordering rather than the zigzag picture; possibly essentially P6). See ledger L-009 and L-012. | TBD with source |
| 5 | `algebraic-reals-countable` | `algebraic-reals-countable.height` | P6 | Countability of the real algebraic numbers by height | no | yes | Cantor 1874, same paper as P2, *J. reine angew. Math.* 77, pp. 258–262 (verified against EuDML) | public-domain-text |
| 6 | `two-symbol-sequences-uncountable` | `two-symbol-sequences-uncountable.cantor1891` | P7a | Diagonalization over infinite two-symbol sequences | no | yes | Cantor 1891, same paper as P1: pp. 75–78 (standard citation). EuDML lists pp. 72–78: **verify against the scan before encoding.** | public-domain-text |
| 7 | `reals-uncountable` | `reals-uncountable.decimal-diagonal` | P7b | Decimal-digit diagonal form, including the handling of dual expansions (0.4999… = 0.5) | **yes**: `data/atlas/legacy/cantor-diagonal-proofs/`, sub-graph `reals-are-uncountable-diagonal` | yes | Hammack, *Book of Proof*, chapter on cardinality (freely available). **Verify edition and chapter.** | citation-only |
| 8 | `reals-uncountable` | `reals-uncountable.measure` | P8 | Uncountability of the reals by measure: countable sets have Lebesgue measure zero, while [0,1] has measure 1 | no | yes | Axler, *Measure, Integration & Real Analysis* (open access), section on the outer measure of countable sets. **Verify edition and section.** | citation-only |
| 9 | `diagonal-lemma` | `diagonal-lemma.smith-gwt` | P9 | The diagonal (fixed-point) lemma, general form | no | yes | Peter Smith, *Gödel Without (Too Many) Tears* (freely available). **Verify edition and section.** | citation-only |
| 10 | `lawvere-fixed-point` | `lawvere-fixed-point.lawvere1969` | P10 | Lawvere's fixed-point theorem | **yes**: `data/atlas/legacy/lawvere-fixed-point/` (manuscript Figure 13 only) | yes | Lawvere 1969, "Diagonal arguments and cartesian closed categories", *Lecture Notes in Mathematics* 92, 134–145. **Open copy:** *Reprints in Theory and Applications of Categories* No. 15 (2006), pp. 1–13, with added author commentary: <https://emis.univie.ac.at/journals/TAC/reprints/articles/15/tr15abs.html>. Encode the 1969 text, not the commentary. | citation-only (Gary, 2026-11-29) |
| 11 | `kleene-recursion` | `kleene-recursion.TBD` | P11 | Kleene's recursion theorem | **yes**: `data/atlas/legacy/kleene-recursion/` (manuscript Figure 12 only) | yes | **Pending source search** (in the same search as P4's). P11 is encoded from a freely readable modern account of the recursion theorem (Gary, 2026-11-30). Kleene 1938, "On notation for ordinal numbers", *Journal of Symbolic Logic* 3, 150–155 (doi:10.2307/2267778) stays as the historical citation; no open copy of it was found. | Kleene 1938: citation-only (Gary, 2026-11-29). Modern account: **pending source search** (assessed when chosen) |

- **The Cantor Diagonal Proofs legacy graph covers several arguments.** One legacy encoding
  record points to `data/atlas/legacy/cantor-diagonal-proofs/` with `argument_ids` = P1, P5,
  P7b. Its three sub-graphs are `cantor-power-set-theorem`, `rationals-are-countable` and
  `reals-are-uncountable-diagonal`.
- **P7a (decided by Gary, 2026-11-30).** The theorem record `two-symbol-sequences-uncountable`
  has the statement "The set of infinite sequences over two symbols is uncountable" (Cantor
  1891). The shared theorem `reals-uncountable` now covers **P2, P7b and P8 only**. Its exact
  statement still has to be written.
- **P9 (decided by Gary, 2026-11-30).** P9 encodes the *general* diagonal lemma from Smith's
  *Gödel Without (Too Many) Tears*. Gödel 1931's specific construction (*Monatshefte für
  Mathematik und Physik* 38) is recorded as a possible later variant. It is not in Phase 1.
- **Copyright (decided by Gary, 2026-11-29).** P9, P10 and P11 are `citation-only`. Cantor
  (died 1918) is public domain, so P1, P2, P6 and P7a are `public-domain-text`.
  - Lawvere 1969 has a freely readable official reprint (TAC Reprints No. 15).
  - No open copy of Kleene 1938 was found (search 2026-11-30). P11 is therefore encoded from a
    freely readable modern account of the recursion theorem (Gary, 2026-11-30), which is still
    to be found in the same source search as P4's. Kleene 1938 stays as the historical
    citation.
- **Deferred:** P3 (Gödel's L) and the full P4 stay deferred to Phase 2.

### Open task: pilot growth (no rows added yet)

Gary has allowed a search for **unseen proofs that discriminate** between the hypotheses (2026-11-30).

- **What qualifies:** proofs with **no legacy graph**, that are either **reflexive fixed-point
  proofs** or **non-diagonal refutations**.
- **Cap:** about **5 additions**.
- **Status:** open. Candidates are proposed to Gary before any row is added here. A row added
  later must record its source under the source-access principle and be blind to the
  hypotheses in the usual way.

## B — comparison families (9)

| # | theorem_id | argument_id | variant_id | Legacy | Double | Source |
|---|---|---|---|---|---|---|
| 12 | `infinitude-of-primes` | `infinitude-of-primes.euclid` | — | **yes**: `data/atlas/legacy/infinitely-many-primes/` | no | TBD |
| 13 | `infinitude-of-primes` | `infinitude-of-primes.euler` | — | no | no | TBD |
| 14 | `infinitude-of-primes` | `infinitude-of-primes.furstenberg` | — | no | no | TBD |
| 15 | `euler-formula-planar` | `euler-formula-planar.cauchy` | — | no | no | TBD. Encoded in its **plane-graph form** (see note). |
| 16 | `euler-formula-planar` | `euler-formula-planar.edge-induction` | — | no | no | TBD |
| 17 | `euler-formula-planar` | `euler-formula-planar.tree-cotree` | — | no | no | TBD |
| 18 | `pythagorean` | `pythagorean.euclid-I47` | — | **yes**: `data/atlas/legacy/pythagorean-theorem/`, multi-argument | no | TBD |
| 19 | `pythagorean` | `pythagorean.similar-triangles` | — | **yes**: same multi-argument legacy record | no | TBD |
| 20 | `pythagorean` | `pythagorean.rearrangement` | — | **yes**: same multi-argument legacy record | no | TBD |

- **Euler's formula (decided by Gary, 2026-11-30).** The theorem statement is: "V − E + F = 2
  for every connected finite multigraph (loops and multiple edges allowed) with a fixed plane
  embedding, F counting the outer face."
- **Cauchy's proof** (row 15) is encoded in its plane-graph form. Its argument record must note
  the adaptation from Cauchy's polyhedral setting to plane graphs as a **judgment call**.
- **Pythagorean legacy.** The "Pythagorean Theorem Proof Comparison" hybrid graph is recorded as
  one legacy encoding with `argument_ids` = rows 18–20. Which legacy proof families correspond
  to which of these three arguments is TBD when the legacy record is written.

## C — calibration (2)

| # | theorem_id | argument_id | variant_id | Legacy | Double | Source |
|---|---|---|---|---|---|---|
| 21 | `sqrt2-irrational` | `sqrt2-irrational.TBD` | — | no | no | TBD |
| 22 | `banach-fixed-point` | `banach-fixed-point.TBD` | — | no | no | TBD |

Euclid's primes argument (row 12) also serves as calibration. It is not counted twice.

## D — diversity (3)

| # | theorem_id | argument_id | variant_id | Legacy | Double | Source |
|---|---|---|---|---|---|---|
| 23 | `pigeonhole` | `pigeonhole.TBD` | — | no | no | TBD |
| 24 | `intermediate-value` | `intermediate-value.TBD` | — | no | no | TBD. The version of the theorem is fixed in the theorem record before encoding. |
| 25 | `lagrange-group-order` | `lagrange-group-order.TBD` | — | no | no | TBD |

## E — existing corpus, fresh re-encoding (8; legacy exists for each)

| # | theorem_id | argument_id | variant_id | Legacy | Double | Source |
|---|---|---|---|---|---|---|
| 26 | `fundamental-theorem-arithmetic` | `fundamental-theorem-arithmetic.TBD` | — | **yes**: `data/atlas/legacy/fundamental-theorem-arithmetic/` | no | TBD |
| 27 | `goedel-completeness` | `goedel-completeness.TBD` | — | **yes**: `data/atlas/legacy/godel-completeness/` | no | TBD |
| 28 | `goedel-first-incompleteness` | `goedel-first-incompleteness.TBD` | — | **yes**: `data/atlas/legacy/godel-first-incompleteness/`. The primary record is `godel-first-incompleteness.html` (15/17); the JSON is a divergent copy. | no | TBD |
| 29 | `halting-problem` | `halting-problem.turing` | — | **yes**: `data/atlas/legacy/turing-halting/` (manuscript Figure 10 only) | no | TBD |
| 30 | `rice` | `rice.reduction-to-halting` | — | **yes**: `data/atlas/legacy/rice/` (manuscript Figure 11 only) | no | TBD |
| 31 | `goodstein` | `goodstein.ordinal-descent` | — | **yes**: `data/atlas/legacy/goodstein-termination/` | no | TBD |
| 32 | `dickson` | `dickson.TBD` | — | **yes**: `data/atlas/legacy/dickson/` (manuscript Figure 15 only) | no | TBD |
| 33 | `higman` | `higman.minimal-bad-sequence` | — | **yes**: `data/atlas/legacy/higman/` (manuscript Figure 16 only) | no | TBD |

## Totals

| | count |
|---|---|
| Arguments or variants | 33 (pilot growth may add about 5; see the open task under A) |
| Double-encoded (A) | 11 |
| New encodings planned | 44 (11 × 2 + 22 × 1) |
| Arguments with a legacy graph | 17. A: P1, P5, P7b, P10, P11. B: Euclid primes and the three Pythagorean arguments. E: all eight. |
| Waist test (A): independent / discriminating | 6 independent (P2, P4-lemma, P6, P7a, P8, P9), of which 3 discriminate (P2, P8, P9) |

## Recorded separately (not counted in the 33)

| Item | Status |
|---|---|
| Euclid Book I bundle | Legacy only: `data/atlas/legacy/euclid-book-i-bundle/`. To be split into separate arguments later. Not counted. |
| P3 (Gödel's L) | Deferred to Phase 2. |
| P4 (whole) | Deferred to Phase 2. Only the generic-real lemma scope (row 3) is in Phase 1. |
| P9 variant: Gödel 1931's specific construction | Possible later variant. Not in Phase 1. |
| Cantor–Schröder–Bernstein | Held out for replication. It is **first in the Phase 2 confirmatory replication** (L-013). Not encoded in Phase 1. |
| "Cantor Power Set proofs" | **Located**: the `cantor-power-set-theorem` sub-graph of Cantor Diagonal Proofs, not a separate entry. It is P1's legacy graph (row 1). |

## Exploratory status

**Every argument with a legacy graph** (the 17 above) has been seen by the hypothesis
developers. Its new encoding is therefore **exploratory, not an independent test**, however
blindly the encoders work. The waist test as a whole is an exploratory case series (L-013).

## Exploratory side studies

These are not independent tests.

- **Transformation-test set.** Transformations are applied to derived copies of the *new*
  encodings only, never to legacy graphs or to the originals. The set:
  - Euclid's primes (row 12);
  - the Cantor digit diagonal P7b (row 7);
  - Dickson's lemma (row 32).
- **Protocol comparison.** For each argument with a legacy graph, compare the legacy graph with
  its new encoding. This is ledger entry L-008 in
  [`DISCOVERY_LEDGER.md`](DISCOVERY_LEDGER.md). The legacy graph is read only for this
  comparison, after the new encoding is complete and reviewed.
