# Decisions (Gary-approved only)

This is an index of decisions Gary has approved, newest date last. Each entry gives a date, a
short title and a link to where the decision is recorded. The text of the decision lives at the
link and is not copied here.

**Only Gary adds entries,** or a partner adds one in a PR that Gary merges, linking the PR, Issue
or dialogue file that records his approval. A decision that is later changed gets a new entry
linking the old one. Old entries are never edited away.

Paths are relative to the repo root:

- `INVENTORY` = [`docs/atlas/INVENTORY.md`](../../../docs/atlas/INVENTORY.md)
- `LEDGER` = [`docs/atlas/DISCOVERY_LEDGER.md`](../../../docs/atlas/DISCOVERY_LEDGER.md)

## 2026-11-29

| Decision | Recorded in |
|---|---|
| P-number definitions and sources for the waist-test arguments | `INVENTORY`, section A (introductory note and rows 1–11) |
| Premise added as a ninth role | `LEDGER`, L-001 (status) |
| Copyright: P9, P10, P11 are citation-only | `INVENTORY`, section A, note "Copyright (decided by Gary, 2026-11-29)" |
| The repo archive `data/atlas/legacy/` is the legacy record; nothing is written back to GCS or Firestore | `LEDGER`, L-010 (status) |

## 2026-11-30

| Decision | Recorded in |
|---|---|
| The waist test is a pre-registered exploratory case series; a confirmatory replication follows in Phase 2, starting with Cantor–Schröder–Bernstein | `LEDGER`, L-013; `INVENTORY`, section A, "Framing" |
| Pilot growth: search for unseen discriminating proofs, capped at about 5 additions | `INVENTORY`, section A, "Open task: pilot growth" |
| P7a's theorem record is `two-symbol-sequences-uncountable` | `INVENTORY`, section A, note "P7a (decided by Gary, 2026-11-30)" |
| P9 is encoded from the general diagonal lemma in Smith's *Gödel Without (Too Many) Tears* | `INVENTORY`, section A, note "P9 (decided by Gary, 2026-11-30)" |
| P11 is encoded from a freely readable modern account; Kleene 1938 stays as the historical citation | `INVENTORY`, row 11 and the copyright note |
| Statement of Euler's formula, and Cauchy's proof encoded in plane-graph form | `INVENTORY`, section B, note "Euler's formula (decided by Gary, 2026-11-30)" |
| Sources for P4, P7b and P8 under the source-access principle | `INVENTORY`, rows 3, 7 and 8 |
| The binding W1′ definition is unchanged; the local waist profile is added as an exploratory measure | `LEDGER`, L-014, "Response" |

## Approved decisions recorded elsewhere (pointers only)

- **Atlas data format** (2026-11-29): the nine-role vocabulary, Source as metadata, proof-level
  acyclicity, JSON as master, the four-unit model, and fresh encodings with the legacy graphs
  archived. See [`docs/atlas/schema/SCHEMA.md`](../../../docs/atlas/schema/SCHEMA.md),
  introduction; merged in PR #2.
- **Single capsule storage form** (2026-11-29): see
  [`docs/atlas/schema/SCHEMA.md`](../../../docs/atlas/schema/SCHEMA.md), "The graph".
- **Source-access principle** (2026-11-30): see
  [`docs/atlas/ENCODING_PROTOCOL.md`](../../../docs/atlas/ENCODING_PROTOCOL.md) §1.
- **Legacy archive designations** (2026-11-29): the Gödel First Incompleteness primary record,
  how Table 1 mismatches are handled, and the files known but not archived. See
  [`data/atlas/legacy/README.md`](../../../data/atlas/legacy/README.md); merged in PR #3.
- **Profile tool settlements** (2026-11-30): the 21 settled items, the renaming to
  `atlas_profile.py`, and transform_version. See PR #6 and the docstring of
  [`scripts/atlas/atlas_profile.py`](../../../scripts/atlas/atlas_profile.py).
- **GitHub as the partners' shared message board** (2026-11-30): see
  [`AGENTS.md`](../../../AGENTS.md), "Partners and lanes".
