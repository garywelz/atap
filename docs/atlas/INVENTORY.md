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
  A source marked **Verify** or TBD is not yet confirmed; Gary confirms each before encoding.
- **IDs**: the `theorem_id`, `argument_id` and `variant_id` values are proposals and become
  stable once the first record is written.

## A — waist test (11; all double-encoded)

The P-numbers and their sources were defined in Gary's planning conversation (relayed
2026-11-29). The theorem record holds the statement; the argument record holds the source.

| # | theorem_id | argument_id | variant_id | Argument | Legacy | Double | Source | text_policy |
|---|---|---|---|---|---|---|---|---|
| 1 | `cantor-theorem` | `cantor-theorem.cantor1891` | P1 | Cantor's theorem \|X\| < \|P(X)\|, general form | no | yes | Cantor 1891, "Ueber eine elementare Frage der Mannigfaltigkeitslehre", *Jahresbericht DMV* 1, 75–78. **Verify pages.** | public-domain-text |
| 2 | `reals-uncountable` | `reals-uncountable.nested-intervals` | P2 | Uncountability of the reals by nested intervals | no | yes | Cantor 1874, "Ueber eine Eigenschaft des Inbegriffes aller reellen algebraischen Zahlen", *J. reine angew. Math.* 77, 258–262. **Verify pages.** | public-domain-text |
| 3 | `cohen-generic-not-in-ground-model` | `cohen-generic-not-in-ground-model.textbook` | P4 | **Scope only**: the lemma that the Cohen generic real is not in the ground model. The scope target is that lemma node (`target_kind: designated_lemma`). The full P4 is deferred to Phase 2. | no | yes | Standard textbook account; edition TBD by Gary | citation-only |
| 4 | `rationals-countable` | `rationals-countable.cantor` | P5 | Countability of the rationals, in the form Cantor himself gave it | no | yes | **TBD: an open question** (possibly a height ordering rather than the zigzag picture). See ledger L-009. | TBD with source |
| 5 | `algebraic-reals-countable` | `algebraic-reals-countable.height` | P6 | Countability of the real algebraic numbers by height | no | yes | Cantor 1874, same paper as P2. **Verify pages.** | public-domain-text |
| 6 | `reals-uncountable` | `reals-uncountable.two-symbol-diagonal` | P7a | Uncountability of the reals by diagonalization over two-symbol sequences | no | yes | Cantor 1891, same paper as P1. **Verify pages.** | public-domain-text |
| 7 | `reals-uncountable` | `reals-uncountable.decimal-diagonal` | P7b | Decimal-digit diagonal form, including the handling of dual expansions (0.4999… = 0.5) | **yes**: within "Cantor Diagonal Proofs" (path pending block C) | yes | Standard textbook account; edition TBD | citation-only |
| 8 | `reals-uncountable` | `reals-uncountable.measure` | P8 | Uncountability of the reals by measure: countable sets have Lebesgue measure zero, while [0,1] has measure 1 | no | yes | Standard real-analysis text; edition TBD | citation-only |
| 9 | `diagonal-lemma` | `diagonal-lemma.TBD` | P9 | The diagonal (fixed-point) lemma | no | yes | Gödel 1931 (*Monatshefte für Mathematik und Physik* 38); general form Carnap 1934 (*Logische Syntax der Sprache*). **Which text is encoded: TBD by Gary.** | citation-only, pending Gary (see note) |
| 10 | `lawvere-fixed-point` | `lawvere-fixed-point.lawvere1969` | P10 | Lawvere's fixed-point theorem | **yes**: the legacy "Lawvere's fixed-point theorem" entry (path pending block C) | yes | Lawvere 1969, "Diagonal arguments and cartesian closed categories", *Lecture Notes in Mathematics* 92, 134–145 | citation-only, pending Gary (see note) |
| 11 | `kleene-recursion` | `kleene-recursion.kleene1938` | P11 | Kleene's recursion theorem | **yes**: the legacy "Kleene's recursion theorem" entry (path pending block C) | yes | Kleene 1938, "On notation for ordinal numbers", *Journal of Symbolic Logic* 3, 150–155 | citation-only, pending Gary (see note) |

- **The copyright default needs Gary's confirmation.** The relay said "public domain unless
  marked". Cantor (died 1918) is public domain, so P1, P2, P6 and P7a are `public-domain-text`.
  P9, P10 and P11 are set to `citation-only`, the protocol's safe default, until Gary confirms:
  - Lawvere 1969 is a Springer *Lecture Notes* volume and Kleene 1938 a *JSL* article. Both are
    very likely still in copyright.
  - Gödel 1931 enters the US public domain only on 2027-01-01, and Gödel died in 1978, so it
    is in copyright in life+70 jurisdictions until 2049.
  - Carnap 1934: Carnap died in 1970, so it is in copyright under life+70 until 2041.
- **Shared theorem.** P2, P7a, P7b and P8 are four arguments for one theorem record,
  `reals-uncountable`. That record's exact statement still has to be written. Note that P7a's
  source argues over two-symbol sequences, so its encoding needs a node linking those sequences
  to the reals (or the theorem statement needs care).
- **Deferred:** P3 (Gödel's L) and the full P4 stay deferred to Phase 2.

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
  record before encoding. Draft statement, **pending Gary**: V − E + F = 2 for a connected
  finite graph with a fixed plane embedding, F counting the outer face. Gary will decide whether
  loops and multiple edges are allowed.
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
| P3 (Gödel's L) | Deferred to Phase 2. |
| P4 (whole) | Deferred to Phase 2. Only the generic-real lemma scope (row 3) is in Phase 1. |
| Cantor–Schröder–Bernstein | Held out for replication. Not encoded in Phase 1. |
| "Cantor Power Set proofs" | To locate. Named in `proof-graphs.md` §3.3 but not found as a corpus entry. The Core lane will search GCS and Firestore for it in a separate task. |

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
