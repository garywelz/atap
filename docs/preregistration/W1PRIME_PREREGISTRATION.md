# W1′ pre-registration (version 1.0)

**Status: draft for Gary's review.** It is frozen when Gary merges the pull request that adds
it. The merge commit is the freeze point. After that the text is never edited; changes are made
only as dated amendments in §10, each with a ledger entry.

**Written:** 2026-12-24, after calibration (ledger L-020) and **before any test-set encoding**.
No encoding of a category A argument (`docs/atlas/INVENTORY.md`) exists at the time of writing.

**What it governs:** every W1′ waist result reported from the atlas, in the methods paper and in
the diagonal-arguments paper. It fixes the measure, the instruments, how each result is reported,
and how the waist test (category A) is read. It answers the pointers in ledger entries L-003 and
L-013, which said the definition of W1′ "will live in the pre-registration".

---

## 1. Framing

- **The waist test is a pre-registered exploratory case series, not a confirmatory test** (Gary,
  2026-11-30; ledger L-013). Results are reported as exploratory.
- **5 of the 15 category A arguments have legacy graphs** (P1, P5, P7b, P10, P11). The hypothesis
  developers have seen them, so their new encodings are exploratory, however blindly they are
  made (`INVENTORY.md`, "Exploratory status").
- **10 are independent; 7 of those discriminate** between the hypotheses: P2, P8, P9, G1, G2, G3,
  G4.
- **A confirmatory replication on unseen proofs follows in Phase 2,** starting with
  Cantor–Schröder–Bernstein, which is held out of Phase 1.

## 2. The hypotheses and the grid

Two rival hypotheses, approved 2026-11-25 to 30:

- **H-R:** the waist tracks the proof's logical role, **refuting a correspondence**.
- **H-D:** the waist tracks the proof's method, **the diagonal pattern**.

The 2×2 grid crosses *refutes / constructs* with *diagonal / not diagonal*. Each hypothesis
predicts a W1′ waist in its own column of the grid and none outside it:

| Cell | H-R predicts | H-D predicts | Discriminates? |
|---|---|---|---|
| refutes, diagonal | waist | waist | no |
| refutes, not diagonal | waist | no waist | **yes** |
| constructs, diagonal | no waist | waist | **yes** |
| constructs, not diagonal | no waist | no waist | no |

**Placement of the 15 arguments:**

| Argument | Cell | Where the placement comes from |
|---|---|---|
| G1 Baire uncountability | refutes, not diagonal | `INVENTORY.md`, pilot growth (Gary, 2026-11-30) |
| G2 Fourier, e irrational | refutes, not diagonal | same |
| G3 Löb's theorem | constructs, diagonal | same |
| G4 λ-calculus fixed point | constructs, diagonal | same |
| P2 nested intervals | refutes, not diagonal | implied: P2 is recorded as discriminating (L-013) and refutes a correspondence |
| P8 outer measure | refutes, not diagonal | implied: as P2 |
| P9 diagonal lemma | constructs, diagonal | implied: recorded as discriminating, and constructs a fixed point |
| P1 Cantor's theorem | refutes, diagonal | Gary, 2026-12-24 (PR #22) |
| P7a two-symbol sequences | refutes, diagonal | Gary, 2026-12-24 (PR #22) |
| P7b decimal diagonal | refutes, diagonal | Gary, 2026-12-24 (PR #22) |
| P4-lemma, Cohen generic real | refutes, diagonal | Gary, 2026-12-24 (PR #22) |
| P6 algebraic numbers by height | constructs, not diagonal | Gary, 2026-12-24 (PR #22) |
| P5 rationals, zigzag | constructs, diagonal | Gary, 2026-12-24 (PR #22) (legacy, so not counted as discriminating) |
| P10 Lawvere | constructs, diagonal | Gary, 2026-12-24 (PR #22) (legacy) |
| P11 Kleene recursion | constructs, diagonal | Gary, 2026-12-24 (PR #22) (legacy) |

These eight placements were proposed in this pull request and confirmed by Gary on 2026-12-24.
They agree with the recorded counts: of the 10 independent arguments, exactly the 7 named in
L-013 fall in a discriminating cell.

**Encoders are never told the hypotheses, the grid or the measure.** `ENCODER_PACKET.md` contains
none of them, and `scripts/atlas/test_encoder_packet.py` checks that.

## 3. The instruments, fixed at the freeze

Every test-set encoding is made with, and every result computed by, these versions. Blob ids are
`git hash-object` values at `main` commit `8affa28` (the merge of PR #21), the commit this draft
was written against.

| Instrument | Version | Blob |
|---|---|---|
| `docs/atlas/ENCODER_PACKET.md` | 0.4.0 | `caec21490eafac139e01f5d452712ba0563f2a15` |
| `docs/atlas/ENCODING_PROTOCOL.md` | 0.4.0 | `54431c4861f66a77b88f31a3a31782757cca45cb` |
| `docs/atlas/OPERATOR_GUIDE.md` | 2026-12-24 | `ae40893ccc6bfe01108f4f2670ef744b4e0d353f` |
| `docs/atlas/schema/atlas.schema.json` | 0.1.0 | `2faee5575253310907e249a9f26015c8dfd1c5ca` |
| `scripts/atlas/atlas_profile.py` | pipeline 0.2.0 | `39a5da2c6b5744c2d403ef234a67560c64ebe01e` |
| `scripts/atlas/moves.py` | (unversioned) | `3ad8ddb675941e50bc077af6356d5de2dd1ccf29` |
| `scripts/atlas/gen_mermaid.py` | (unversioned) | `5068fcbfde117edb06620b6207997da5c189c962` |

If any of these files changes on `main` after the freeze, that is a deviation (§9).

## 4. The measure: W1′

W1′ is computed by `atlas_profile.py` pipeline 0.2.0 exactly as written; the code is the
definition. In words, for one encoding and its one scope with target node t:

1. Validate the document; ignore every edge into an `assumption` node (step 1b, L-020).
2. Keep t and its ancestors; contract each algorithm capsule to one node; condense any cycle.
3. **Structural roots** are the nodes with no inputs (premises, assumptions). The rest are
   **derived** nodes.
4. Reduce: suppress relay nodes and contract series edges among derived nodes, in the fixed order
   the pipeline documents, never across a capsule boundary, until nothing changes.
5. Take the **dominators of t among the derived nodes** (from a super-source joined to every
   derived node that has no derived input).
6. For each such dominator w: **C** = the largest number of internally vertex-disjoint paths
   from the roots into w; **V** = the largest number of internally vertex-disjoint paths from w to
   t.
7. **w is a W1′ waist when C ≥ 2 and V ≥ 2.** At most one dominator of t can qualify.

**Binding result:** whether t has a W1′ waist, and if so which node, with C and V.

**Reported with it, never changing it** (each already computed by the pipeline):

- the capsule bottleneck and capsule / non-capsule W1′ split, which compares W1′ with the
  manuscript's notion of the waist (L-003);
- the transitive-reduction variant and the original W1 (sensitivity);
- the local waist profile (exploratory; L-014).

## 5. How every waist result is reported: with and without definition premises

Decided by Gary on 2026-12-24 (L-020), building on the reporting rule of 2026-12-02 (L-018).

- **Primary result: with definition premises,** that is, the encoding as delivered.
- **Second column: "Still a waist with every definition premise removed? yes / no".** Computed
  on a derived record made by applying `moves.remove_premise` to every node with
  `premise_subtype: definition`, then profiled by the same pipeline. Removing a node removes all
  its edges, so the order of removal does not change the result. If `remove_premise` refuses a
  node (for example, it is the only member of a capsule), the column reads "not computable" for
  that encoding and the reason is reported.
- **Removing one definition at a time** is computed and kept in the data files, but it is not a
  separate table in the papers.
- **Neither column replaces the other.** If waists appear only with definitions, the papers say
  so as a result: in calibration, W1′ marked the step where an assumption meets the definitions
  that unpack it (L-020).

## 6. How the waist test is read

The reading rules below (no graph edited by review; a split stays a split; when a pattern
"favors" a hypothesis) were proposed in this pull request and accepted by Gary on 2026-12-24.

- **Each category A argument is encoded twice,** once by a Claude encoder and once by a ChatGPT
  encoder, each blind under `AGENTS.md` "Blinding (hard rule)" and `OPERATOR_GUIDE.md`.
- **Graphs are profiled as delivered.** Only the operator fields are filled in. Reviews
  (`pi_informed_review`, `blinded_independent_review`) are recorded beside an encoding and never
  edit its graph.
- **An encoding counts only if** it passes the validator and its exposure declaration is clean.
  Otherwise it is kept as exploratory data with `blind: false` or `status: rejected`, and a fresh
  blind encoding replaces it.
- **A case's outcome:**
  - **agreed waist** or **agreed no waist** when both counting encodings give the same binding
    result;
  - **split** when they differ. A split is reported as a split, with the one-edge reason where
    it can be found, as in L-020. It is not resolved by a third encoding unless a dated amendment
    says so before that encoding is made.
- **Reading the seven discriminating cases** (P2, P8, P9, G1–G4), on the primary result:
  - for each agreed case, record whether it matches H-R's prediction and H-D's;
  - report the counts, case by case and in total, with the "every definition removed" column
    beside each;
  - **the pattern is described as favoring a hypothesis** when that hypothesis matches more
    agreed discriminating cases than its rival. Otherwise, or when most discriminating cases
    split, it is described as **undecided**. With n = 7 no significance test is run or claimed.
- **The eight other arguments** are reported case by case in the same form. Matches in the
  non-discriminating cells, and in the legacy arguments, are not counted for either hypothesis.

## 7. Known limits, stated before the data

- **Proofs by cases and inductions** rarely show a top-level waist under W1′, because their parts
  meet only at the conclusion (L-014, L-020). An absent waist in such a proof is reported with its
  local waist profile, and the papers say that W1′ cannot see this structure.
- **The assumption rule was chosen after seeing the calibration data,** because it brought the
  encoders into agreement (L-020). This document says so, and so must the papers.
- **Every calibration waist depended on definition premises** (L-020). §5's second column is how
  the test set shows whether that holds there too.
- **Edge semantics:** the measures ignore `dependency_type`, so AND and OR read the same
  (documented limitation of the pipeline).

## 8. What the calibration does and does not show

- **The calibration evidence is retrospective.** The eleven calibration encodings were made
  under packet 0.3.1 and under `0.4.0-draft1`, which lacked the assumption rule. Their 0.4.0
  agreement comes from pipeline 0.2.0 **deleting** edges into assumptions after the fact.
- **The final packet asks for something different.** It tells encoders to **redirect** such an
  edge into the first step that uses the assumption. Deletion and redirection can differ: on
  ChatGPT's `0.4.0-draft1` √2 graph, deletion gives C = 2, which flips off without the definition
  of rational, while redirection gives C = 3, which survives that removal (L-020, Codex's review of
  PR #21).
- **So calibration shows how pipeline 0.2.0 reads those graphs, not how encoders following the
  final 0.4.0 packet behave.**
- **No encoder has yet been run on the final 0.4.0 packet** (blob in §3). The first test-set
  encodings are its first prospective use. Any packet problem they reveal is handled under §9,
  not by changing this document in place.

## 9. Deviations

- **Any change after the freeze** to this document, or to an instrument in §3, is a deviation. It
  is made only as a dated amendment in §10, with a ledger entry, before the encodings it affects
  are made where possible.
- **Encodings keep the version they were made under** (`encoder.prompt_version`). Results under
  the frozen instruments stay the primary results. Results under any amended version are
  reported beside them, never in their place.
- **An amendment made after seeing test-set results** says so in its first line.

## 10. Amendments

None.

## Related records

`docs/atlas/DISCOVERY_LEDGER.md` L-003, L-013, L-014, L-018, L-020; `docs/atlas/INVENTORY.md`
category A; `data/atlas/calibration/2026-12-24/`; `scripts/atlas/atlas_profile.py`;
`scripts/atlas/moves.py`.
