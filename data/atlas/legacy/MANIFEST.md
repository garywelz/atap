# Legacy archive manifest

Retrieved 2026-11-29, read-only. Machine-readable version: [`MANIFEST.json`](MANIFEST.json), which also holds full SHA-256 values, GCS MD5 values and sizes. Findings: [`README.md`](README.md).

Count method: count_mermaid.py: per flowchart, distinct node ids and one edge per arrow (A & B --> C counts 2); JSON mermaid is HTML-unescaped before counting; totals sum the charts in a file.

## Counts against Table 1

| Entry (Table 1) | Table 1 nodes/edges | File | Kind | Designation | Charts: nodes/edges | Total | Matches Table 1 | SHA-256 |
|---|---|---|---|---|---|---|---|---|
| Euclid Book I bundle | 41/48 | `euclid-book-i-bundle/euclid-book-i-pilot.md` | gcs-object | legacy record | 13/18 + 13/19 + 17/22 | 43/59 | **no** | `67bd7cf5cb3a3a31…` |
| Euclid Book I bundle | 41/48 | `euclid-book-i-bundle/euclid-book-i-pilot.html` | gcs-object | legacy record | 13/18 + 13/19 + 17/22 | 43/59 | **no** | `41bf0c6f9b9cb1e7…` |
| Pythagorean Theorem | 33/39 | `pythagorean-theorem/pythagorean-comparison.json` | gcs-object | legacy record | 17/23 + 13/17 + 8/8 | 38/48 | **no** | `e9a174e721224d04…` |
| Pythagorean Theorem | 33/39 | `pythagorean-theorem/pythagorean-comparison.md` | gcs-object | legacy record | 17/23 + 13/17 + 8/8 | 38/48 | **no** | `d832503b909828bd…` |
| Pythagorean Theorem | 33/39 | `pythagorean-theorem/pythagorean-comparison.html` | gcs-object | legacy record | 17/23 + 13/17 + 8/8 | 38/48 | **no** | `6ccff4c78424243d…` |
| Infinitely Many Primes | 14/17 | `infinitely-many-primes/infinitely-many-primes.md` | gcs-object | legacy record | 16/18 + 6/6 | 22/24 | **no** | `df027c564f405455…` |
| Infinitely Many Primes | 14/17 | `infinitely-many-primes/infinitely-many-primes.html` | gcs-object | legacy record | 16/18 + 6/6 | 22/24 | **no** | `b3ff8cc77a9d7d0f…` |
| Fundamental Theorem of Arithmetic | 27/34 | `fundamental-theorem-arithmetic/fundamental-theorem-arithmetic.json` | gcs-object | legacy record | 27/30 + 9/9 + 10/10 | 46/49 | **no** | `5e7f8d4b2b8d8e04…` |
| Fundamental Theorem of Arithmetic | 27/34 | `fundamental-theorem-arithmetic/fundamental-theorem-arithmetic.md` | gcs-object | legacy record | 27/30 + 9/9 + 10/10 | 46/49 | **no** | `ffd7740ebd2f44cf…` |
| Fundamental Theorem of Arithmetic | 27/34 | `fundamental-theorem-arithmetic/fundamental-theorem-arithmetic.html` | gcs-object | legacy record | 27/30 + 9/9 + 10/10 | 46/49 | **no** | `8e93d77549795161…` |
| Goodstein termination | 8/7 | `goodstein-termination/goodstein-theorem-termination.html` | gcs-object | legacy record | 8/7 | 8/7 | yes | `83d56caadd146e41…` |
| Goodstein termination | 8/7 | `goodstein-termination/proof-graphs-md_figure-14.mmd` | manuscript-extract | comparison copy | 8/7 | 8/7 | yes | `d40ebacb621d25de…` |
| Cantor Diagonal Proofs | 42/50 | `cantor-diagonal-proofs/cantor-diagonal-proofs.json` | gcs-object | legacy record | 6/6 + 12/14 + 4/3 + 15/14 + 7/9 + 13/14 + 6/6 | 63/66 | **no** | `98d99f0e23d381ca…` |
| Cantor Diagonal Proofs | 42/50 | `cantor-diagonal-proofs/cantor-diagonal-proofs.md` | gcs-object | legacy record | 6/6 + 12/14 + 4/3 + 15/14 + 7/9 + 13/14 + 6/6 | 63/66 | **no** | `ed1d41ead34503ba…` |
| Cantor Diagonal Proofs | 42/50 | `cantor-diagonal-proofs/cantor-diagonal-proofs.html` | gcs-object | legacy record | 6/6 + 12/14 + 4/3 + 15/14 + 7/9 + 13/14 + 6/6 | 63/66 | **no** | `fc9bd70750d3237b…` |
| Cantor Diagonal Proofs | 42/50 | `cantor-diagonal-proofs/proof-graphs-md_figure-08.mmd` | manuscript-extract | comparison copy | 12/13 | 12/13 | **no** | `01da4cf84a94ba91…` |
| Gödel Completeness | 15/15 | `godel-completeness/godel-completeness-theorem.json` | gcs-object | legacy record | 15/15 | 15/15 | yes | `011aef9c146a2458…` |
| Gödel Completeness | 15/15 | `godel-completeness/godel-completeness-theorem.html` | gcs-object | legacy record | 15/15 | 15/15 | yes | `a79aabef89bd1c5e…` |
| Gödel First Incompleteness | 15/17 | `godel-first-incompleteness/godel-first-incompleteness.json` | gcs-object | divergent copy (14/13; GCS and Firestore updated 2026-08-23) | 14/13 | 14/13 | **no** | `dca66a8c69dfdae0…` |
| Gödel First Incompleteness | 15/17 | `godel-first-incompleteness/godel-first-incompleteness.html` | gcs-object | primary legacy record | 15/17 | 15/17 | yes | `cbf362b0472d5d0c…` |
| Gödel First Incompleteness | 15/17 | `godel-first-incompleteness/proof-graphs-md_figure-09.mmd` | manuscript-extract | primary legacy record (manuscript form) | 15/17 | 15/17 | yes | `b7775b2245dba558…` |
| Turing halting problem | 7/7 | `turing-halting/proof-graphs-md_figure-10.mmd` | manuscript-extract | legacy record | 7/7 | 7/7 | yes | `4750e12474804803…` |
| Rice's theorem | 9/9 | `rice/proof-graphs-md_figure-11.mmd` | manuscript-extract | legacy record | 9/9 | 9/9 | yes | `867ac4a05fc759d3…` |
| Kleene's recursion theorem | 7/6 | `kleene-recursion/proof-graphs-md_figure-12.mmd` | manuscript-extract | legacy record | 7/6 | 7/6 | yes | `5b52a0d16daef6d2…` |
| Dickson's Lemma | 7/6 | `dickson/proof-graphs-md_figure-15.mmd` | manuscript-extract | legacy record | 7/6 | 7/6 | yes | `ff219db68827fdeb…` |
| Higman's Lemma | 9/9 | `higman/proof-graphs-md_figure-16.mmd` | manuscript-extract | legacy record | 9/9 | 9/9 | yes | `d368b1df18153041…` |
| Lawvere's fixed-point theorem | 8/7 | `lawvere-fixed-point/proof-graphs-md_figure-13.mmd` | manuscript-extract | legacy record | 8/7 | 8/7 | yes | `b1a222562aeaae34…` |

## Sources

| File | Source | GCS generation | Firestore mirror |
|---|---|---|---|
| `euclid-book-i-bundle/euclid-book-i-pilot.md` | `gs://regal-scholar-453620-r7-podcast-storage/mathematics-processes-database/proof-graphs/euclid-book-i-pilot.md` | 1778166203820671 | — |
| `euclid-book-i-bundle/euclid-book-i-pilot.html` | `gs://regal-scholar-453620-r7-podcast-storage/mathematics-processes-database/proof-graphs/euclid-book-i-pilot.html` | 1782695014959819 | — |
| `pythagorean-theorem/pythagorean-comparison.json` | `gs://regal-scholar-453620-r7-podcast-storage/mathematics-processes-database/processes/proof_graphs/pythagorean-comparison.json` | 1780663355018303 | `atap_graphs/pythagorean-comparison` |
| `pythagorean-theorem/pythagorean-comparison.md` | `gs://regal-scholar-453620-r7-podcast-storage/mathematics-processes-database/proof-graphs/pythagorean-comparison.md` | 1782695015081153 | — |
| `pythagorean-theorem/pythagorean-comparison.html` | `gs://regal-scholar-453620-r7-podcast-storage/mathematics-processes-database/proof-graphs/pythagorean-comparison.html` | 1782695015062436 | — |
| `infinitely-many-primes/infinitely-many-primes.md` | `gs://regal-scholar-453620-r7-podcast-storage/mathematics-processes-database/proof-graphs/infinitely-many-primes.md` | 1778166203685446 | — |
| `infinitely-many-primes/infinitely-many-primes.html` | `gs://regal-scholar-453620-r7-podcast-storage/mathematics-processes-database/proof-graphs/infinitely-many-primes.html` | 1782695014930626 | — |
| `fundamental-theorem-arithmetic/fundamental-theorem-arithmetic.json` | `gs://regal-scholar-453620-r7-podcast-storage/mathematics-processes-database/processes/proof_graphs/fundamental-theorem-arithmetic.json` | 1780663355280171 | `atap_graphs/fundamental-theorem-arithmetic` |
| `fundamental-theorem-arithmetic/fundamental-theorem-arithmetic.md` | `gs://regal-scholar-453620-r7-podcast-storage/mathematics-processes-database/proof-graphs/fundamental-theorem-arithmetic.md` | 1782695015212721 | — |
| `fundamental-theorem-arithmetic/fundamental-theorem-arithmetic.html` | `gs://regal-scholar-453620-r7-podcast-storage/mathematics-processes-database/proof-graphs/fundamental-theorem-arithmetic.html` | 1782695015222832 | — |
| `goodstein-termination/goodstein-theorem-termination.html` | `gs://regal-scholar-453620-r7-podcast-storage/mathematics-processes-database/proof-graphs/goodstein-theorem-termination.html` | 1782695015161211 | — |
| `goodstein-termination/proof-graphs-md_figure-14.mmd` | `garywelz/atap@db27f329fcf5d50f9a65912d7eb0ec2a641b51f2:collaborations/mathematics-database/proof-graphs.md lines 757-774 (Figure 14; Mermaid body between the fences)` | — | — |
| `cantor-diagonal-proofs/cantor-diagonal-proofs.json` | `gs://regal-scholar-453620-r7-podcast-storage/mathematics-processes-database/processes/proof_graphs/cantor-diagonal-proofs.json` | 1787497652102178 | `atap_graphs/cantor-diagonal-proofs` |
| `cantor-diagonal-proofs/cantor-diagonal-proofs.md` | `gs://regal-scholar-453620-r7-podcast-storage/mathematics-processes-database/proof-graphs/cantor-diagonal-proofs.md` | 1782695015188312 | — |
| `cantor-diagonal-proofs/cantor-diagonal-proofs.html` | `gs://regal-scholar-453620-r7-podcast-storage/mathematics-processes-database/proof-graphs/cantor-diagonal-proofs.html` | 1782695015088784 | — |
| `cantor-diagonal-proofs/proof-graphs-md_figure-08.mmd` | `garywelz/atap@db27f329fcf5d50f9a65912d7eb0ec2a641b51f2:collaborations/mathematics-database/proof-graphs.md lines 563-595 (Figure 8; Mermaid body between the fences)` | — | — |
| `godel-completeness/godel-completeness-theorem.json` | `gs://regal-scholar-453620-r7-podcast-storage/mathematics-processes-database/processes/proof_graphs/godel-completeness-theorem.json` | 1780663354831112 | `atap_graphs/godel-completeness-theorem` |
| `godel-completeness/godel-completeness-theorem.html` | `gs://regal-scholar-453620-r7-podcast-storage/mathematics-processes-database/proof-graphs/godel-completeness-theorem.html` | 1782695014964794 | — |
| `godel-first-incompleteness/godel-first-incompleteness.json` | `gs://regal-scholar-453620-r7-podcast-storage/mathematics-processes-database/processes/proof_graphs/godel-first-incompleteness.json` | 1787497649957956 | `atap_graphs/godel-first-incompleteness` |
| `godel-first-incompleteness/godel-first-incompleteness.html` | `gs://regal-scholar-453620-r7-podcast-storage/mathematics-processes-database/proof-graphs/godel-first-incompleteness.html` | 1782695015218628 | — |
| `godel-first-incompleteness/proof-graphs-md_figure-09.mmd` | `garywelz/atap@db27f329fcf5d50f9a65912d7eb0ec2a641b51f2:collaborations/mathematics-database/proof-graphs.md lines 603-640 (Figure 9; Mermaid body between the fences)` | — | — |
| `turing-halting/proof-graphs-md_figure-10.mmd` | `garywelz/atap@db27f329fcf5d50f9a65912d7eb0ec2a641b51f2:collaborations/mathematics-database/proof-graphs.md lines 646-665 (Figure 10; Mermaid body between the fences)` | — | — |
| `rice/proof-graphs-md_figure-11.mmd` | `garywelz/atap@db27f329fcf5d50f9a65912d7eb0ec2a641b51f2:collaborations/mathematics-database/proof-graphs.md lines 671-692 (Figure 11; Mermaid body between the fences)` | — | — |
| `kleene-recursion/proof-graphs-md_figure-12.mmd` | `garywelz/atap@db27f329fcf5d50f9a65912d7eb0ec2a641b51f2:collaborations/mathematics-database/proof-graphs.md lines 704-720 (Figure 12; Mermaid body between the fences)` | — | — |
| `dickson/proof-graphs-md_figure-15.mmd` | `garywelz/atap@db27f329fcf5d50f9a65912d7eb0ec2a641b51f2:collaborations/mathematics-database/proof-graphs.md lines 780-796 (Figure 15; Mermaid body between the fences)` | — | — |
| `higman/proof-graphs-md_figure-16.mmd` | `garywelz/atap@db27f329fcf5d50f9a65912d7eb0ec2a641b51f2:collaborations/mathematics-database/proof-graphs.md lines 802-823 (Figure 16; Mermaid body between the fences)` | — | — |
| `lawvere-fixed-point/proof-graphs-md_figure-13.mmd` | `garywelz/atap@db27f329fcf5d50f9a65912d7eb0ec2a641b51f2:collaborations/mathematics-database/proof-graphs.md lines 726-743 (Figure 13; Mermaid body between the fences)` | — | — |

## Known, not archived

- `infinitely-many-primes-v2-demo`: shape-and-palette demo, not in Table 1. GCS: `processes/proof_graphs/infinitely-many-primes-v2-demo.json`, `proof-graphs/infinitely-many-primes-v2-demo.{md,html}`; Firestore: `atap_graphs/infinitely-many-primes-v2-demo`.
- `kirby-paris-goodstein-independence`: former Table 1 row; still a linked database entry flagged frontier, not printed in the manuscript. GCS: `processes/proof_graphs/kirby-paris-goodstein-independence.json`, `proof-graphs/kirby-paris-goodstein-independence.html`; Firestore: `atap_graphs/kirby-paris-goodstein-independence`.
