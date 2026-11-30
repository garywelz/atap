# Atlas inventory (Phase 1)

Thirty-three arguments or variants. Every one is a **new encoding** under
[`ENCODING_PROTOCOL.md`](ENCODING_PROTOCOL.md). Where a legacy Mermaid graph exists, it is
archived unchanged as a legacy record. It is never migrated and never analyzed as atlas data.

**Categories:**

- **A**: waist test
- **B**: comparison family
- **C**: calibration
- **D**: diversity
- **E**: existing corpus, re-encoded

**Columns:**

- **Legacy**: whether a legacy graph exists. Archive paths under `data/atlas/legacy/` are
  filled in once block C lands.
- **Double**: double-encoded by two blind encoders from different model families.

**Placeholders:**

- **TBD** marks an item this PR could not fill from the repo.
- **Source**: the exact edition and pages are fixed in each argument record before encoding.
  None are fixed yet.
- **IDs**: the `theorem_id`, `argument_id` and `variant_id` values are proposals and become
  stable once the first record is written.

## A — waist test (11; all double-encoded)

| # | theorem_id | argument_id | variant_id | Legacy | Double | Source |
|---|---|---|---|---|---|---|
| 1 | TBD | `P1` | P1 | no | yes | TBD |
| 2 | TBD | `P2` | P2 | no | yes | TBD |
| 3 | TBD | `P4.generic-real-lemma` | P4 | no | yes | TBD. **Scope only**: the scope target is the generic-real lemma node (`target_kind: designated_lemma`). P4 as a whole is deferred to Phase 2. |
| 4 | TBD | `P5` | P5 | no | yes | TBD |
| 5 | TBD | `P6` | P6 | no | yes | TBD |
| 6 | `reals-uncountable` (TBD) | `P7a` | P7a (two-symbol diagonal) | no | yes | TBD |
| 7 | `reals-uncountable` (TBD) | `P7b` | P7b (decimal diagonal) | **yes**: within "Cantor Diagonal Proofs" (path pending block C) | yes | TBD |
| 8 | TBD | `P8` | P8 | no | yes | TBD |
| 9 | TBD | `P9` | P9 | no | yes | TBD |
| 10 | TBD | `P10` | P10 | **yes** (entry name and path pending) | yes | TBD |
| 11 | TBD | `P11` | P11 | **yes** (entry name and path pending) | yes | TBD |

## B — comparison families (9)

| # | theorem_id | argument_id | variant_id | Legacy | Double | Source |
|---|---|---|---|---|---|---|
| 12 | `infinitude-of-primes` | `infinitude-of-primes.euclid` | — | **yes**: "Infinitely Many Primes" (path pending) | no | TBD |
| 13 | `infinitude-of-primes` | `infinitude-of-primes.euler` | — | no | no | TBD |
| 14 | `infinitude-of-primes` | `infinitude-of-primes.furstenberg` | — | no | no | TBD |
| 15 | `euler-formula-planar` | `euler-formula-planar.cauchy` | — | no | no | TBD |
| 16 | `euler-formula-planar` | `euler-formula-planar.edge-induction` | — | no | no | TBD |
| 17 | `euler-formula-planar` | `euler-formula-planar.tree-cotree` | — | no | no | TBD |
| 18 | `pythagorean` | `pythagorean.euclid-I47` | — | **yes**: multi-argument legacy | no | TBD |
| 19 | `pythagorean` | `pythagorean.similar-triangles` | — | **yes**: multi-argument legacy | no | TBD |
| 20 | `pythagorean` | `pythagorean.rearrangement` | — | **yes**: multi-argument legacy | no | TBD |

- **Euler's formula** is for connected planar graphs. Record its exact statement in the theorem
  record before encoding. A starting draft, for Gary to confirm: V − E + F = 2 for a connected
  finite plane graph, with F counting the outer face. Fix the setting there too: plane
  embedding, multigraphs allowed or not.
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

| # | theorem_id | argument_id | variant_id | Legacy (manuscript entry) | Double | Source |
|---|---|---|---|---|---|---|
| 26 | `fundamental-theorem-arithmetic` | `fundamental-theorem-arithmetic.TBD` | — | **yes**: "Fundamental Theorem of Arithmetic" | no | TBD |
| 27 | `goedel-completeness` | `goedel-completeness.TBD` | — | **yes**: "Gödel Completeness Theorem" | no | TBD |
| 28 | `goedel-first-incompleteness` | `goedel-first-incompleteness.TBD` | — | **yes**: "Gödel First Incompleteness Theorem" | no | TBD |
| 29 | `halting-problem` | `halting-problem.turing` | — | **yes**: "Turing halting problem" | no | TBD |
| 30 | `rice` | `rice.reduction-to-halting` | — | **yes**: "Rice's theorem" | no | TBD |
| 31 | `goodstein` | `goodstein.ordinal-descent` | — | **yes**: "Goodstein termination" | no | TBD |
| 32 | `dickson` | `dickson.TBD` | — | **yes**: "Dickson's Lemma" | no | TBD |
| 33 | `higman` | `higman.minimal-bad-sequence` | — | **yes**: "Higman's Lemma" | no | TBD |

All archive paths are pending block C.

## Totals

| | count |
|---|---|
| Arguments or variants | 33 |
| Double-encoded (A) | 11 |
| New encodings planned | 44 (11 × 2 + 22 × 1) |
| Arguments with a legacy graph | 15. A: P7b, P10, P11. B: Euclid primes and the three Pythagorean arguments. E: all eight. |

## Recorded separately (not counted in the 33)

| Item | Status |
|---|---|
| Euclid Book I bundle | Legacy only. To be split into separate arguments later. Not counted. |
| P3 | Deferred to Phase 2. |
| P4 (whole) | Deferred to Phase 2. Only the generic-real lemma scope (row 3) is in Phase 1. |
| Cantor–Schröder–Bernstein | Held out for replication. Not encoded in Phase 1. |
| "Cantor Power Set proofs" | To locate. Named in `proof-graphs.md` §3.3 but not found as a corpus entry. |

## Exploratory status

**Every argument with a legacy graph** (the 15 above) has been seen by the hypothesis
developers. Its new encoding is therefore **exploratory, not an independent test**, however
blindly the encoders work.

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
