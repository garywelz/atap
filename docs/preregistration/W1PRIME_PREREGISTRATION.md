# W1′ pre-registration (version 1.0)

**Status.** Before the merge of the pull request that adds this file, this is a draft for Gary's
review. From that merge on, it is frozen: the merge commit is the freeze point, §§1–9 are never
edited, and §10 is append-only (dated amendments, each with a ledger entry).

**Written:** 2026-12-24, after calibration (ledger L-020) and **before any new category A test
encoding**. At the time of writing the repo holds no new encoding of a category A argument
(`docs/atlas/INVENTORY.md`); five category A arguments have legacy graphs, which are archived
records and never analysed (§1). Gary confirmed on 2026-12-24 that no category A test encoding
and no run on the final 0.4.0 packet had been made outside the repo.

**What it governs:** every W1′ waist result reported from the atlas, in the methods paper and in
the diagonal-arguments paper. It fixes the measure, the instruments, how each result is reported,
and how the waist test (category A) is run and read. It answers the pointers in ledger entries
L-003 and L-013, which said the definition of W1′ "will live in the pre-registration".

---

## 1. Framing

- **The waist test is a pre-registered exploratory case series, not a confirmatory test** (Gary,
  2026-11-30; ledger L-013). Results are reported as exploratory.
- **5 of the 15 category A arguments have legacy graphs** (P1, P5, P7b, P10, P11). The hypothesis
  developers have seen them, so their new encodings are exploratory, however blindly they are
  made (`INVENTORY.md`, "Exploratory status").
- **10 have no legacy graph** ("independent" in `INVENTORY.md`, meaning unseen by the hypothesis
  developers, not statistically independent: P2, P8 and G1 share the theorem
  `reals-uncountable`). **7 of those 10 sit in a cell where the hypotheses disagree** (§2) and
  are the cases that count: P2, P8, P9, G1, G2, G3, G4. Ten arguments in all sit in such cells;
  the other three (P5, P10, P11) have legacy graphs and do not count.
- **A confirmatory replication on unseen proofs follows in Phase 2,** starting with
  Cantor–Schröder–Bernstein, which is held out of Phase 1.

## 2. The hypotheses and the grid

Two rival hypotheses, approved 2026-11-25 to 30:

- **H-R:** the waist tracks the proof's logical role, **refuting a correspondence**.
- **H-D:** the waist tracks the proof's method, **the diagonal pattern**.

The 2×2 grid crosses *refutes / constructs* with *diagonal / not diagonal*. **H-R predicts a W1′
waist in both "refutes" cells and none in the "constructs" cells; H-D predicts a waist in both
"diagonal" cells and none in the "not diagonal" cells.**

| Cell | H-R predicts | H-D predicts | Hypotheses disagree? |
|---|---|---|---|
| refutes, diagonal | waist | waist | no |
| refutes, not diagonal | waist | no waist | **yes** |
| constructs, diagonal | no waist | waist | **yes** |
| constructs, not diagonal | no waist | no waist | no |

**Placement of the 15 arguments.** The table is authoritative: the cell label decides the
prediction, even where the everyday description fits loosely (G2 refutes the rationality of e
rather than a literal correspondence; P5's zigzag enumeration is classed as diagonal).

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
| P6 real algebraic numbers by height | constructs, not diagonal | Gary, 2026-12-24 (PR #22) |
| P5 rationals, zigzag | constructs, diagonal | Gary, 2026-12-24 (PR #22) (legacy, so it does not count) |
| P10 Lawvere | constructs, diagonal | Gary, 2026-12-24 (PR #22) (legacy) |
| P11 Kleene recursion | constructs, diagonal | Gary, 2026-12-24 (PR #22) (legacy) |

The eight placements marked "Gary, 2026-12-24" were proposed in this pull request and confirmed
by Gary on that date. They agree with the recorded counts: of the 10 arguments without a legacy
graph, exactly the 7 named in L-013 fall in a cell where the hypotheses disagree.

**Encoders are never told the hypotheses, the grid or the measure.** `ENCODER_PACKET.md` contains
none of them, and `scripts/atlas/test_encoder_packet.py` checks that.

## 3. What is fixed at the freeze

### 3a. Instruments

Every test-set encoding is made with, and every primary result computed by, these files. Blob
ids are `git hash-object` values at `main` commit `8affa28` (the merge of PR #21), the commit
this document was written against.

| Instrument | Version | Blob |
|---|---|---|
| `docs/atlas/ENCODER_PACKET.md` | 0.4.0 | `caec21490eafac139e01f5d452712ba0563f2a15` |
| `docs/atlas/ENCODING_PROTOCOL.md` | 0.4.0 | `54431c4861f66a77b88f31a3a31782757cca45cb` |
| `docs/atlas/OPERATOR_GUIDE.md` | 2026-12-24 | `ae40893ccc6bfe01108f4f2670ef744b4e0d353f` |
| `docs/atlas/schema/atlas.schema.json` | 0.1.0 | `2faee5575253310907e249a9f26015c8dfd1c5ca` |
| `scripts/atlas/atlas_profile.py` | pipeline 0.2.0 | `39a5da2c6b5744c2d403ef234a67560c64ebe01e` |
| `scripts/atlas/moves.py` | moves 0.1.0 (`MOVES_VERSION`) | `3ad8ddb675941e50bc077af6356d5de2dd1ccf29` |
| `scripts/atlas/gen_mermaid.py` | (unversioned) | `5068fcbfde117edb06620b6207997da5c189c962` |

**Validation includes the JSON Schema.** `gen_mermaid.schema_errors` validates against the schema
only when `jsonschema` is installed and is silently skipped otherwise. Every validation and
profile of a test-set record therefore runs with `jsonschema` installed, as well as the graph and
bundle checks.

**Each profile run records its environment:** the blob ids of the files above as actually used,
and the Python, NetworkX and jsonschema versions.

### 3b. The cases, sources and targets

- **The 15 category A arguments, their sources (edition, theorem, pages) and their targets are
  those of `INVENTORY.md` section A at `8affa28`.**
- **Targets:** P4 targets the designated generic-real lemma only (`target_kind:
  designated_lemma`, inventory row 3). The other 14 target their conclusions.
- **Within a pair,** both encoders receive the same packet, the same source excerpt, the same
  edition and the same target, under `OPERATOR_GUIDE.md` §2.
- **Each run yields exactly one new encoding and one scope** naming the intended target. A file
  that validates but names another target, or more than one scope, is a failed run (§6c).

## 4. The measure: W1′

W1′ is computed by `atlas_profile.py` pipeline 0.2.0 exactly as written; the code is the
definition (`prepare`, `_reduce` and `waist_measures`). In words, for one encoding and its one
scope with target node t:

1. **Validate** the document. **Ignore every edge into an `assumption` node** (step 1b, L-020).
2. **Restrict** to t and its ancestors; contract each algorithm capsule to one node; condense any
   remaining cycle.
3. **Roots** are all vertices with in-degree 0 at this point, whatever their role. They are fixed
   here, before reduction, and the reduction never changes them. The other vertices are
   **derived**. If t is a root, there is no waist.
4. **Reduce,** repeating until nothing changes:
   - *relay suppression:* a derived vertex other than t, not a capsule, with exactly one derived
     predecessor, no root input and exactly one successor, is removed and its predecessor joined
     to its successor (unless that edge already exists);
   - *series contraction:* an edge u→v between non-capsule derived vertices, where u has exactly
     one successor and v exactly one derived predecessor, is contracted (into t when v is t),
     smallest eligible edge first.
5. **Dominators.** In the reduced graph restricted to derived vertices, join a super-source to
   every derived vertex with no derived predecessor. The candidates are the **strict dominators
   of t** from that super-source (excluding the super-source and t).
6. **C and V,** in the **full reduced graph** (roots included):
   - **C** = the largest number of internally vertex-disjoint paths into w from a fresh
     super-source joined to every root. Roots are internal vertices of these paths, so two routes
     from the same root count at most once.
   - **V** = the largest number of internally vertex-disjoint paths from w to t. A direct edge
     w→t counts as one path.
7. **w is a W1′ waist when C ≥ 2 and V ≥ 2.** At most one candidate can qualify: of two
   dominators, the later lies on every path from the earlier to t, so the earlier has V ≤ 1.

**Binding result for one encoding:** whether t has a W1′ waist (capsule or not), and if so the
node, its members, C and V.

**Reported with it, never changing it** (each already computed by the pipeline):

- the capsule bottleneck and the capsule / non-capsule W1′ split, which compare W1′ with the
  manuscript's notion of the waist (L-003);
- the transitive-reduction variant and the original W1 (sensitivity);
- the local waist profile (exploratory; L-014).

None of these votes in §6.

## 5. How every waist result is reported: with and without definition premises

Decided by Gary on 2026-12-24 (L-020), building on the reporting rule of 2026-12-02 (L-018).

- **Primary result: with definition premises,** that is, the encoding as delivered (§6).
- **Second column: "W1′ waist with every definition premise removed? yes / no / not
  computable".** It asks whether any W1′ waist is present after removal, computed independently
  for each encoding. It can read yes when the primary reads no, and a waist that moves to another
  node still reads yes (the node is reported). This replaces the earlier working label "still a
  waist", which was ambiguous when a waist appears only after removal.
- **How the second column is computed:**
  1. If the encoding has no node with `premise_subtype: definition`, the column repeats the
     primary result.
  2. Otherwise, starting from the original encoding, apply `moves.remove_premise` to each
     definition premise in ascending node-id order, each step applied to the record the previous
     step produced.
  3. Put the final derived record in a bundle with its source encoding and the original scope,
     and profile it with the same pipeline. The column is read only from an actual profile of
     that record for the original target.
  4. If `remove_premise` refuses a node (for example, it is the only member of a capsule), or the
     chain or the profile fails for any other reason, the column reads **not computable**, with
     the reason. A partial chain or a missing output is never read as no.

  Removing nodes changes the graph in the same way whatever the order, so a successful chain
  gives the same final graph in any order; the fixed order makes the provenance reproducible.
- **One definition at a time:** for each definition premise, `remove_premise` is applied to the
  original encoding alone and the result profiled. Every flip of the binding result is **named in
  the text beside the primary result** as a known sensitivity (L-018). The full single-removal
  results stay in the data files; they are not a separate table in the papers.
- **Both encodings' values are kept,** even when the two encoders' second columns differ.
- **Neither column replaces the other.** If waists appear only with definitions, the papers say
  so as a result: in calibration, W1′ marked the step where an assumption meets the definitions
  that unpack it (L-020).

## 6. How the waist test is run and read

The reading rules in 6d (agreement on presence; a split stays a split; when a pattern "favors" a
hypothesis) were proposed in this pull request and accepted by Gary on 2026-12-24; Codex's
review then asked for agreement to be defined on the presence of a waist alone, and for "most"
to be spelled out as four or more of seven. The rules in 6c and 6e also come from that review;
Gary accepted them on 2026-12-24.

### 6a. Encodings

- **Each category A argument is encoded twice,** once by a Claude encoder and once by a ChatGPT
  encoder, each blind under `AGENTS.md` "Blinding (hard rule)" and `OPERATOR_GUIDE.md`.
- **Graphs are scored as delivered.** Only the operator fields are filled in, and only the
  obvious syntax fixes that `OPERATOR_GUIDE.md` §3 allows, each noted. No operator or reviewer
  edits a graph's content. Reviews (`pi_informed_review`, `blinded_independent_review`) are
  recorded beside an encoding and never change it.

### 6b. Exposure

- **Actual exposure, or exposure that cannot be ruled out,** makes the encoding `blind: false`,
  with a note saying what was seen. It is kept as exploratory data, does not count, and a fresh
  blind encoding in a brand-new chat replaces it (`OPERATOR_GUIDE.md` §1).
- **A clean declaration does not override contrary evidence** from the session log or the
  output.

### 6c. Failed runs, repairs and restarts

- **Repairs are only for validation failures** (schema, graph or bundle checks, or the one-target
  rule in 3b). A repair request is made in the same chat and logged; every raw response is saved
  (`OPERATOR_GUIDE.md` §§2–3).
- **At most two repair requests per chat.** If the output still fails, the run is abandoned and
  the encoding restarts in a brand-new chat, as a new encoding.
- **A packet violation in a valid graph is not repaired.** For example, an edge into an
  assumption node: the graph counts as delivered, the pipeline reads it as written (step 1b
  ignores such an edge), and the violation is listed with the results.
- **The first eligible encoding per model family counts** for each argument. An eligible
  encoding is blind and valid. Later encodings of the same argument by the same family do not
  count, unless they replace an exposed or abandoned run.
- **Every exclusion is logged before any W1′ result is read:** which run, why, and what replaced
  it.

### 6d. A case's outcome and the verdict

- **Agreement is on presence alone.** A case is an **agreed waist** when both counting encodings
  have a W1′ waist (capsule or not), and **agreed no waist** when neither has one. Node ids are
  local to each encoding, and C and V may differ between agreeing encodings, so the node,
  members, C and V are reported separately for each encoding and do not enter agreement.
- **A split** is a case where one counting encoding has a waist and the other does not. It is
  reported as a split, with the one-edge reason where it can be found (as in L-020). It is not
  resolved by a third encoding unless a dated amendment says so before that encoding is made;
  any such encoding is reported separately and never replaces the original pair.
- **The verdict on the seven counting cases** (P2, P8, P9, G1–G4), on the primary result:
  1. For each agreed case, record whether it matches H-R's prediction and H-D's. Report the
     matches case by case and in total, with the second column of §5 beside each.
  2. **If four or more of the seven are splits, the verdict is undecided,** whatever the totals.
  3. Otherwise, compare the two hypotheses' match totals over the agreed cases. The pattern is
     described as **favoring** the hypothesis with more matches; a tie is **undecided**.
  4. With n = 7 no significance test is run or claimed. Neither the sensitivity measures, the
     single-removal results nor the local profile vote.
- **The eight other arguments** are reported case by case in the same form. Matches in the cells
  where the hypotheses agree, and in the legacy arguments, are not counted for either hypothesis.

### 6e. An incomplete series

- **A missing case is neither a split nor a negative.** A case is missing when a family yields no
  eligible encoding, or a primary result cannot be profiled.
- **The verdict of 6d is withheld until all seven counting cases have a complete pair.** Until
  then the series is reported as incomplete, case by case.
- **Stopping rule:** if three brand-new chats in one family fail to give an eligible encoding of
  the same argument, Gary decides, by a dated amendment, whether to stop that case. A stopped case
  stays missing, and the verdict stays withheld.

## 7. Known limits, stated before the data

- **Independent branches that meet only at the target.** If t's derived ancestors split into
  branches that meet only at t, t has no strict derived dominator and so no W1′ waist. Proofs by
  cases and inductions often have that shape (L-014, L-020), though not always. An absent waist
  in such a proof is reported with its local waist profile, and the papers say that W1′ cannot
  see this structure.
- **The assumption rule was chosen after seeing the calibration data,** because it brought the
  encoders into agreement (L-020). This document says so, and so must the papers.
- **Every calibration waist depended on definition premises** (L-020). §5's second column is how
  the test set shows whether that holds there too.
- **Edge semantics:** the measures ignore `dependency_type`, so AND and OR read the same
  (documented limitation of the pipeline).

## 8. What the calibration does and does not show

- **The calibration evidence is retrospective.** The eleven calibration encodings were made
  under packet 0.3.1 and under `0.4.0-draft1`, which lacked the assumption rule. The agreement
  under 0.4.0 holds for the five `0.4.0-draft1` reruns of two proofs (√2 and Euclid), scored
  after the fact by pipeline 0.2.0, which **deletes** edges into assumptions. The older 0.3.1
  Euclid pair still splits.
- **The final packet asks for something different.** It tells encoders to **redirect** such an
  edge into the first step that uses the assumption. Deletion and redirection can differ: on
  ChatGPT's `0.4.0-draft1` √2 graph, deletion gives C = 2, which flips off without the definition
  of rational, while redirection gives C = 3, which survives that removal (L-020; confirmed again
  in Codex's review of PR #22).
- **So calibration shows how pipeline 0.2.0 reads those graphs, not how encoders following the
  final 0.4.0 packet behave.**
- **No encoder has yet been run on the final 0.4.0 packet** (blob in §3a): the repo records
  none, and Gary confirmed on 2026-12-24 that none was made outside it. The first test-set
  encodings are its first prospective use. Any packet problem they reveal is handled under §9,
  not by changing this document in place.

## 9. Deviations

- **What counts:** any change after the freeze to this document; any change on `main` to a file
  in §3a; and any run that uses an instrument other than the frozen blob, or departs from §§3–6
  (including operator errors).
- **How it is handled:** only as a dated amendment in §10, with a ledger entry, made before the
  encodings it affects where possible. Each amendment names the affected cases and runs, the
  instrument versions actually used, and **which results, if any, had already been seen**. An
  amendment made after seeing test-set results says so in its first line.
- **Primary runs keep the frozen blobs.** Encodings keep the packet version they were made under
  (`encoder.prompt_version`), and each profile records the blobs it used (§3a), since the prompt
  version alone does not identify the profiler. Results under the frozen instruments stay the
  primary results. Results under an amended version are reported beside them, never in their
  place.
- **If an amendment prevents completing the original series,** the series is reported as
  incomplete under §6e, and results from the amended version are reported separately.

## 10. Amendments

### Amendment 1 (2026-12-27): departures during the test-set runs of the seven counting cases

*Written after all seven counting cases had been profiled and their results read, and revised
the same day after a second review (Dot, ChatGPT, on the liaison thread).* It changes no rule. It
records, as §9 requires, the ways the runs departed from §§3–6 and from `OPERATOR_GUIDE.md` §2.
For each departure it says when it was decided and which results of the series had been read by
then. Ledger entry: L-021. Records, session logs, results and file hashes:
`data/atlas/test-set/w1prime/`.

**When results were read.** Read times were not logged. The closest evidence is the time each
working profile file was written (its file timestamp), since each result was computed and printed
in the same step; the result was then reported to Gary in the chat. Profile written, UTC: G2
2026-12-24 23:30:07; G4 2026-12-25 01:47:35–36; P9 02:07:13–14; G3 02:20:50; P8 2026-12-27
22:14:50–51 (reported to Gary at 22:16:15); G1 22:27:56–58; P2 22:48:13–14. Times written in
the session logs are approximate where they differ from these; P8's log gives 22:16 for the
profiling, which is the time it was reported, not computed.

**Instruments.** Every run used the frozen packet (`ENCODER_PACKET.md` 0.4.0, blob `caec2149…`),
and every profile used the frozen pipeline 0.2.0 blobs of §3a; each profile records them. No
instrument was changed. No encoding needed a repair under §6c.

1. **G4, ChatGPT: which run counts.** The first ChatGPT run of G4 (about 01:30 UTC, 2026-12-25)
   was made signed out in a private browser window, not in the non-personalized temporary chat
   that the guide names, and the model was not shown. It declared no exposure and no look-ups,
   and it is valid.
   - **During the runs:** Gary excluded it at 01:42 UTC, after G2's result had been read and
     before any G4 result, and a rerun in a signed-in chat was counted instead. The session log
     records the rerun as a temporary chat because that is what was asked for; Gary did not
     restate it and no screenshot was kept.
   - **After the series:** the exclusion rested on a ground that §6b and §6c do not list, while
     §6c counts the first eligible (blind and valid) encoding per family. On 2026-12-27 at 23:05
     UTC, **after every counting result had been read**, including both G4 ChatGPT results,
     Gary chose to apply §6c as frozen: the first run counts, and the rerun does not.
   - **Effect:** G4 is an agreed waist, and the verdict is H-D 5, H-R 2, with no splits. With the
     rerun counted instead (the series as conducted), G4 is a split and the totals are H-D 4,
     H-R 2. Both are reported; the as-conducted result is never put in place of the verdict.
     Both favor H-D.
2. **P8, ChatGPT: a personalized run, excluded.** The first ChatGPT run of P8 (about 21:54 UTC,
   2026-12-27) was in a temporary chat whose page read "Personalized" and said that it could
   reference memory, plugins and custom instructions; the model menu showed GPT-6.2 under
   "Instant", which may not be the model that ran. Gary excluded it at 21:59 UTC, **after G2,
   G4, P9 and G3 had been read and before any P8 result**, and the rerun counts. Under §6b,
   exposure that cannot be ruled out makes an encoding `blind: false`; its record now says so,
   with an operator note, so the exclusion is one that §6b provides for. The encoder's
   declaration is kept unchanged. The run was not profiled.
3. **ChatGPT session types.** The guide names a non-personalized temporary chat.
   - **Temporary chats:** G2 (Gary's word at the time) and G3 (shown by a screenshot), and the G4
     rerun (see item 1).
   - **Signed out:** the counting G4 run (item 1).
   - **Ordinary signed-in chats, which ChatGPT saves:** P9 (2026-12-24), found to be one only
     at 02:11 UTC, **after P9's own result and those of G2 and G4 had been read**. Its memory
     setting was not checked in that session. The evidence that exposure is ruled out is what was
     recorded at the time, not its result: in reporting the G2 ChatGPT run that evening (sent
     23:19 UTC), Gary said that memory and personalization were turned off; P9's session log records, for the run itself, "personalization off as before" (whether that line was saved before the result was read cannot be told from the files); its screenshot
     (02:04 UTC) shows only the new chat with the pasted message and the model name, with no
     personalization notice. G2 and G3 count on the same kind of evidence, Gary's word at the
     time. On 2026-12-27 at 23:21 UTC, after all results had been read, Gary decided that P9
     counts on this evidence rather than being replaced under §6b. Then the P8 rerun, G1 and P2
     (2026-12-27): Gary chose this at 22:05 UTC, **after G2, G4, P9 and G3 had
     been read and before any P8 result**, because the temporary chat then offered only GPT-6.2.
     For these three runs, screenshots of ChatGPT's settings that day show memory off, the
     reference to writing style off and custom instructions empty, and each chat was new. For the
     P8 rerun, Gary sent those screenshots at 22:14:36 UTC, before its profile was written
     (22:14:50); whether the session log's line recording that the rerun counts was saved before
     or after the profile cannot be told from the files, whose timestamps show only the last
     write.
4. **Sources, editions and excerpts** (§3b names INVENTORY's sources). Each choice below was made
   before the case's own runs.
   - **G4:** the Open Logic text came from Gary's build of revision `8d13b50` (Release 26.12), not
     the `2e19d09` that INVENTORY names; the section's source file is the same git blob at both
     revisions. The message named `2e19d09`, by Gary's decision at 23:51 UTC on 2026-12-24,
     after G2's result had been read.
   - **P9:** INVENTORY does not say which of Smith's two proofs to use. Gary chose the main proof,
     not the "Alternative proof", at 01:54 UTC on 2026-12-25, after G2 and G4 had been read.
   - **P8 and G1:** Axler's open-access PDF was the version dated 14 December 2026; INVENTORY
     verified the version of 12 June 2026. The numbers and statements of the results used match;
     the full texts were not compared. Gary chose the P8 excerpt at 20:14 UTC on 2026-12-27 (after
     G2, G4, P9 and G3 had been read). The G1 excerpt was proposed in the message that reported
     P8's result (22:16:15) and approved by Gary at 22:16:48, so after P8 had been read.
   - **P2:** Gary sent the German original at 22:35 UTC on 2026-12-27 and chose the excerpt at
     22:36 UTC, after six cases had been read. It was transcribed by hand from a scan of the
     printed pages, because the scan's text layer was unusable; English translations were not
     used.
   - **G2 and G3:** the excerpts were chosen on 2026-12-24, G2's before any result, and G3's
     after G2 and G4 had been read; whether P9's result had been read by then was not logged.
5. **Intended identical input, not always identical as received.** Each pair was sent the same
   message. In P8 and G1, claude.ai removed invisible Unicode variation selectors (6 and 10) that
   the PDF text extraction had attached to some symbols, so the Claude encoder's copy lacked them
   and the ChatGPT encoder's did not. Separately, encoders repaired text-extraction damage in the
   sources under the packet's repair rule (G1, G2, G4, P8, P9); each repair is listed in the
   encoding's notes. The excerpts are not stored in the repository, so these repairs can be
   checked only against the working files, whose hashes are in `PROVENANCE.md`.
6. **Records are transcriptions.** The replies were pasted by Gary and transcribed, so the saved
   files are not byte-for-byte raw output (`data/atlas/raw/README.md`). They are kept with the
   test-set records, as the calibration records were. The profiles were regenerated from the
   stored copies on 2026-12-27; every result and count is unchanged.

**Effect.** No saved graph was edited, and nothing was rescored under a changed instrument.
Item 1 changes which G4 ChatGPT encoding counts, and so the tally; item 2 changes only the
excluded P8 record's `blind` flag and adds a note to it.

### Amendment 2 (2026-12-28): command-line encoders for the eight other arguments, and a declared reliability rerun of the seven counting cases

*Written on 2026-12-28 and approved by Gary at 16:33 UTC that day, before any encoding of the eight other arguments was made and before any
command-line run of any case. The seven counting cases had all been read (Amendment 1). For P6, a
chat message was built and sent to Gary on 2026-12-28 at about 00:12 UTC but not run; it is
withdrawn, and P6 is run as this amendment says.* It changes no rule for the seven counting cases:
their verdict (§6d, ledger L-021) stands as recorded and nothing below can replace or revise it.

1. **Session type for the eight other arguments** (P1, P4-lemma, P5, P6, P7a, P7b, P10, P11).
   Each encoding is made with a command-line tool instead of a chat app: Claude Code for the Claude
   family and Codex for the ChatGPT family. This replaces `OPERATOR_GUIDE.md` §2's chat settings
   for these runs only. Everything else in §§3–6 and the guide applies unchanged: the same packet
   (blob `caec2149…`), one message built as the guide's §2 says, the same message for both
   families within a pair, one encoding per run, at most two repairs, and the §6b blindness test.
2. **Conditions for each run.** The session log records each item.
   - The run starts in a **new, empty folder outside any repository**, holding only the message
     file. No project, repository or other file is in reach.
   - **User-level instruction files** for each tool (for Claude Code, `~/.claude/CLAUDE.md` and
     any memory it loads; for Codex, its global `AGENTS.md` and any memory) are read before the
     first run. Their contents are recorded, and anything about this project is removed.
   - **Web search, fetching and other tools are turned off** where the tool allows it. Where a
     tool cannot be turned off, the run's full transcript is saved, and any lookup it shows makes
     the encoding not blind under §6b.
   - The message is passed to the tool **from the file, unchanged**. Each run is **one fresh,
     non-interactive session**; a repair is a follow-up in that same session, and a restart is a
     new encoding in a new folder.
   - The **model and tool version** are named on the command line or read from the tool's output,
     recorded, and kept the same for every run of one family in the series.
   - The **raw output** (the encoder's whole answer and, where available, the transcript) is saved
     to a file as the tool wrote it. Records are made from that file, not from a paste.
3. **Reporting.** The eight arguments are reported case by case as §6d says, with their session
   type stated. Their matches count for neither hypothesis. The paper states that they were
   encoded under a different session type from the seven counting cases.
4. **Reliability rerun of the seven counting cases (declared now, run only on Gary's word).** If
   Gary chooses to run it, each counting case (P2, P8, P9, G1, G2, G3, G4) is encoded once more in
   each family under items 1 and 2, with the same message as its original pair (the same excerpt,
   statement, citation, edition and target). Its rules, fixed now:
   - It is a **separate series**. It never replaces an original encoding, never enters the §6d
     tally, and leaves the verdict unchanged whatever it shows.
   - Within the rerun, the first eligible encoding per family counts (§6c), and the same
     exclusion rules apply.
   - **What is reported:** for each case and family, whether the rerun's waist presence matches
     the original encoding's; for each case, whether the rerun pair agrees and whether its
     agreed result matches the original agreed result. All seven are reported, whatever they show.
   - The rerun's own hypothesis matches are reported beside the original tally, labelled as the
     rerun, and are not described as favoring either hypothesis.
   - The hypothesis developers have read all original results; the encoders have not. The
     rerun measures the encoding step's stability across session types, not the hypotheses.

### Amendment 3 (2026-12-28): what the command-line run set-up enforced, and what it did not

*Written on 2026-12-28 after all sixteen encodings of the eight other arguments had been profiled
and read, following a methods review of the pull request that reports them.* It changes no rule,
no record and no result. It corrects how strongly Amendment 2, item 2, describes the run
conditions, and records a check made after the runs.

1. **Codex could read outside the run folder.** Amendment 2 says "No project, repository or other
   file is in reach." For Codex that was not enforced. The runs used `-s read-only` in the Windows
   non-admin sandbox (the admin sandbox failed to set up twice; `SESSION_LOG_CLI_SETUP.md`), which
   blocks writes, not reads. The evidence that no file was read is the event log of each run: a
   thread start, a turn start, one answer message identical to the answer file, and the turn's
   end, with no command, tool or file item. That shows no read happened; it does not show that
   one could not.
2. **Claude Code could not read files, but loads some by itself.** The runs used `--tools ""`, so
   the model had no file, shell or web tool. Claude Code still loads instruction files
   (`CLAUDE.md` and `CLAUDE.local.md` in the working folder and its parent folders, and the
   user-level `~/.claude/CLAUDE.md`) and the working folder's own memory into the model's
   context. Before the first run only the user-level file was checked (absent). The parent
   folders and the memory folders were not checked at the time.
3. **Check made after the runs** (2026-12-28 at about 19:25 UTC, by Gary on his PC with one
   PowerShell command that only tests paths and lists files; results read from his pasted
   output). None of these exists: `CLAUDE.md`, `CLAUDE.local.md`, `AGENTS.md`,
   `AGENTS.override.md` or a `.claude` folder in `C:\` or in `C:\atap-runs` (the parents of every
   run folder); `AGENTS.md` or `AGENTS.override.md` in the Codex settings folder used for the runs;
   the user-level `~/.claude/CLAUDE.md`, `~/.claude/rules` and `~/.codex/AGENTS.md`. Claude Code
   has a memory folder for each of the eight Claude run folders, and none holds any file. The
   run folders themselves held only the message when each run started (the case session logs).
   This check was made after the runs, so it shows the state then, not at each run; nothing in
   the session logs suggests any of these files was created or removed in between.
4. **What blindness rests on.** For these sixteen runs, `blind: true` rests on the §6b test: the
   recorded absence of any lookup, tool or web request, and the encoders' declarations, with the
   check in item 3. It does not rest on an enforced file boundary. Each Claude-family encoder said
   it could see its run folder's name and a memory folder path, and in P5 the account email
   address; none is project material. No `blind` flag changes.
5. **The failed P6 launch.** The first P6 Claude launch stopped at sign-in with zero input tokens
   and never reached the model. It is not an encoding and not a rerun of one; the P6 encoding is
   the next launch, the first that reached the model.

Ledger: recorded in L-022.

## Related records

`docs/atlas/DISCOVERY_LEDGER.md` L-003, L-013, L-014, L-018, L-020; `docs/atlas/INVENTORY.md`
category A; `docs/atlas/OPERATOR_GUIDE.md`; `data/atlas/calibration/2026-12-24/`;
`scripts/atlas/atlas_profile.py`; `scripts/atlas/moves.py`.
