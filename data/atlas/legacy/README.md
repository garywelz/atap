# Legacy proof-graph archive

These are the existing ATAP proof-graph encodings (the 14 entries of Table 1 in
`collaborations/mathematics-database/proof-graphs.md`), preserved **unchanged** for the
historical record and for later comparison with the new atlas encodings.

- **Not atlas data.** They are never migrated and never analyzed as atlas data. Under the atlas
  format (atap PR #2) a legacy encoding is a record that points here through
  `legacy_archive_path`.
- **Byte-for-byte.**
  - **GCS objects:** each was downloaded raw (no transcoding). Its MD5 was checked against the
    GCS object's MD5, and its SHA-256 recorded.
  - **Manuscript extracts:** each is the exact bytes of the figure's Mermaid body at a pinned
    commit.
  - **Git conversion:** `.gitattributes` turns off line-ending conversion for every archived
    file.
- **Do not edit these files.** A correction to a legacy graph is a finding for the
  [discovery ledger](../../../docs/atlas/DISCOVERY_LEDGER.md), not an edit here.

[`MANIFEST.md`](MANIFEST.md) and [`MANIFEST.json`](MANIFEST.json) give, per file:

- source path (GCS URL and generation, or commit, path and line range);
- retrieval date (2026-11-29);
- SHA-256;
- node and edge counts, checked against Table 1.

## Where the entries are stored

| Entry | GCS (bucket `regal-scholar-453620-r7-podcast-storage`, prefix `mathematics-processes-database/`) | Firestore (`copernicusai` db) |
|---|---|---|
| Euclid Book I bundle | `proof-graphs/euclid-book-i-pilot.{md,html}` | none |
| Pythagorean Theorem | `processes/proof_graphs/pythagorean-comparison.json`, `proof-graphs/pythagorean-comparison.{md,html}` | `atap_graphs/pythagorean-comparison` |
| Infinitely Many Primes | `proof-graphs/infinitely-many-primes.{md,html}` | none (the separate `infinitely-many-primes-v2-demo` exists in both; not in Table 1, not archived) |
| Fundamental Theorem of Arithmetic | `processes/proof_graphs/fundamental-theorem-arithmetic.json`, `proof-graphs/fundamental-theorem-arithmetic.{md,html}` | `atap_graphs/fundamental-theorem-arithmetic` |
| Goodstein termination | `proof-graphs/goodstein-theorem-termination.html` | none |
| Cantor Diagonal Proofs | `processes/proof_graphs/cantor-diagonal-proofs.json`, `proof-graphs/cantor-diagonal-proofs.{md,html}` | `atap_graphs/cantor-diagonal-proofs` |
| Gödel Completeness | `processes/proof_graphs/godel-completeness-theorem.json`, `proof-graphs/godel-completeness-theorem.html` | `atap_graphs/godel-completeness-theorem` |
| Gödel First Incompleteness | `processes/proof_graphs/godel-first-incompleteness.json`, `proof-graphs/godel-first-incompleteness.html` | `atap_graphs/godel-first-incompleteness` |
| Turing halting, Rice, Kleene recursion, Dickson, Higman, Lawvere | **not stored** in GCS or Firestore | none |
| "Cantor Power Set" | inside `cantor-diagonal-proofs` (section id `cantor-power-set-theorem`); no separate object | inside `atap_graphs/cantor-diagonal-proofs` |

## Known, not archived

These are stored in GCS and Firestore but are not Table 1 entries, so they are not archived
here (scope accepted by Gary, 2026-11-29):

- `infinitely-many-primes-v2-demo`: the shape-and-palette demo of §5.4.
  - GCS: `processes/proof_graphs/infinitely-many-primes-v2-demo.json` and
    `proof-graphs/infinitely-many-primes-v2-demo.{md,html}`.
  - Firestore: `atap_graphs/infinitely-many-primes-v2-demo`.
- `kirby-paris-goodstein-independence`: a former Table 1 row, still a linked database entry
  flagged frontier (§5.1).
  - GCS: `processes/proof_graphs/kirby-paris-goodstein-independence.json` and
    `proof-graphs/kirby-paris-goodstein-independence.html`.
  - Firestore: `atap_graphs/kirby-paris-goodstein-independence`.

## Findings (reported, not fixed)

**L1. Six entries exist only in the manuscript.**

- The six entries are Turing halting, Rice, Kleene recursion, Dickson, Higman and Lawvere.
- They have no JSON or Mermaid object in GCS, and no document in `math_processes` or
  `atap_graphs`.
- I searched the whole math prefix and the other bucket prefixes that could hold them:
  - `mathematics-dependency-graphs/`, `canonical/`, `research_data/`, `validation/`;
  - both computer-science process prefixes.
- Their only stored form is the manuscript figure (Figures 10–13, 15, 16). These figures are
  archived as `proof-graphs-md_figure-NN.mmd` extracts from commit `db27f32`.
- **This repo archive is their legacy record** (Gary, 2026-11-29). They are not to be written to
  GCS or Firestore.

**L2. Firestore `math_processes` is empty.**

- Its 237 math documents are in `atap_graphs` (see `migrate_math_processes_to_atap_graphs.py`
  in copernicus-web).
- For the five proof graphs stored as JSON, `atap_graphs.mermaid` and `mermaid_code` are
  identical (SHA-256) to the GCS JSON's `mermaid`.
- Firestore is therefore a mirror, not a separate source, and is not archived separately.

**L3. Counts do not match Table 1 for five entries.** These use the count method in the
manifest.

| Entry | Table 1 | Stored files (all formats agree) |
|---|---|---|
| Euclid Book I bundle | 41 / 48 | 43 / 59 (3 charts: 13/18, 13/19, 17/22) |
| Pythagorean Theorem | 33 / 39 | 38 / 48 (3 charts: 17/23, 13/17, 8/8) |
| Infinitely Many Primes | 14 / 17 | 22 / 24 (2 charts: 16/18, 6/6) |
| Fundamental Theorem of Arithmetic | 27 / 34 | 46 / 49 (3 charts: 27/30, 9/9, 10/10) |
| Cantor Diagonal Proofs | 42 / 50 | 63 / 66 (7 charts) |

- These are the inherited entries whose Table 1 figures are "May 2026 deployed-manifest counts".
- The stored files hold several charts each. No single chart, and no sum of all charts,
  reproduces Table 1.
- **Status: the counting method is undocumented; helper charts were possibly counted.
  Manuscript revision is deferred to Gary.** The manuscript is not changed here.

**L4. The manifest no longer carries counts.** The deployed `process-index.json` records
`nodes: 0, edges: 0` for every proof-graph entry. So Table 1's manifest counts for the inherited
entries cannot be re-derived from the current manifest. `metadata.json` has no entry for these
ids.

**L5. Gödel First Incompleteness: the stored copies diverge.**

- **Primary legacy record:** the HTML page `godel-first-incompleteness.html` (GCS, 2026-06-29),
  with manuscript Figure 9 (`proof-graphs-md_figure-09.mmd`) as its manuscript form. Both give
  15 nodes / 17 edges, which matches Table 1.
- **Divergent copy:** the JSON `godel-first-incompleteness.json` and its Firestore mirror
  `atap_graphs/godel-first-incompleteness`, both updated 2026-08-23. They give 14 / 13.
- Gary designated these on 2026-11-29. Both copies stay archived unchanged.
- **The divergence is a finding:** the copy that the live database serves was changed after the
  graph in the manuscript, and it no longer matches it.

**L6. "Cantor Power Set proofs" located.**

- It is not a separate entry. It is the `cantor-power-set-theorem` section of Cantor Diagonal
  Proofs.
- The same entry also holds `rationals-are-countable` and `reals-are-uncountable-diagonal`.
- This bears on the atlas inventory (PR #2): P1 (Cantor's theorem) and P5 (the rationals) have a
  legacy graph too. By the inventory's rule, they are therefore exploratory.

**L7. Matches.** These match Table 1 exactly:

- Goodstein (HTML and Figure 14);
- Gödel Completeness (JSON and HTML);
- Gödel First Incompleteness (HTML and Figure 9);
- all six manuscript-only entries.

**L8. Encoding detail.** The `mermaid` field in the GCS JSON files is HTML-entity-escaped
(`&quot;`). It is archived as stored and unescaped only for counting.

**Count method caveat.** Counts come from a regex-based Mermaid parser. It was checked against a
hand count of Figure 8 (12 nodes, 13 edges) and Figure 10 (7 / 7). Per flowchart, it counts
distinct node ids and one edge per arrow. Table 1's original counting method is not documented,
so a mismatch may partly reflect method, for example treating legend or auxiliary charts as part
of the entry.
