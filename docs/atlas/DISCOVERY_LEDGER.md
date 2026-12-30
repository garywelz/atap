# Atlas discovery ledger

A running record of questions, observations and conjectures that come up while building and
studying the atlas. Each entry is kept separate from the
[encoding protocol](ENCODING_PROTOCOL.md), which states no hypotheses. Entries are appended and
never deleted. When an entry changes status, add a dated line under its **status** field rather
than rewriting history.

**Fields:** id · question · origin · evidence already seen · conjecture · status · validation
plan · related artifacts.

**Status values:**

- `exploratory`: not yet set up as a test;
- `under test`: a validation plan is running;
- `supported`
- `refuted`
- `unresolved`: examined, but undecided.

Evidence a hypothesis developer has already seen cannot later count as an independent test of
that hypothesis. Record it under **evidence already seen**.

---

## L-001 — The Premise role is missing from the eight-role vocabulary

- **Question:** Does the eight-role vocabulary have a role for established facts that an
  argument uses but does not prove? These include axioms, definitions, imported theorems and
  lemmas, and background facts.
- **Origin:** Atlas design review, 2026-11-29. Bears on frontier question `atap-f2` in
  `docs/research_focus.json`.
- **Evidence already seen:** In `proof-graphs.md` §6.1, Figure 8 gives the background
  requirement "choose decimal expansions not ending in repeating 9s" the role **Source**. Figure 9
  uses the labels "Given:", "Lemma:" and "Target:", which are outside the eight roles. In both
  cases a background fact had no role of its own.
- **Conjecture:** A ninth role, Premise, is needed. It is distinct from Assumption, because a
  Premise is never discharged.
- **Status:** Adopted into the protocol (Gary, 2026-11-29). Whether nine roles are enough
  remains `exploratory` (atap-f2).
- **Validation plan:** Encoders record every node they found hard to place in its `notes`. After
  Phase 1, tally the role-placement difficulties across the 44 encodings, focusing on categories
  D and B (unfamiliar proof types).
- **Related artifacts:** `ENCODING_PROTOCOL.md` §2; `schema/atlas.schema.json` (`premise_subtype`);
  `collaborations/mathematics-database/proof-graphs.md` §3.3 and §6.1.

## L-002 — Manuscript conflict: proof-level acyclicity vs induction back-edges

- **Question:** Can proof graphs be acyclic at the proof level while induction is drawn with a
  back-edge?
- **Origin:** Atlas design review, 2026-11-29.
- **Evidence already seen:** `proof-graphs.md` §3.3 says that at the proof level proof graphs
  are DAGs. §4.2 then draws induction with an edge from the inductive step back to the
  hypothesis, which together with IH → ST forms a cycle (IH → ST → IH) at proof level.
- **Conjecture:** None. This is an inconsistency, not a hypothesis.
- **Status:** Resolved for the atlas by the protocol. Induction is acyclic: the hypothesis is an
  Assumption scoped to the step and discharged there, and the induction principle is a Premise.
  The manuscript text is still to be revised by Gary. This PR does not touch it.
- **Validation plan:** The checker rejects proof-level cycles (`gen_mermaid.check_graph`).
  Category B edge induction (Euler's formula) and the FTA re-encoding exercise the rule.
- **Related artifacts:** `ENCODING_PROTOCOL.md` §5; `scripts/atlas/test_gen_mermaid.py`
  (`test_induction_back_edge_rejected`); `proof-graphs.md` §3.3, §4.2.

## L-003 — Two notions of "waist"

- **Question:** The manuscript's waist and the pre-registered waist are different notions. Do
  they pick out the same structure in the new encodings?
- **Origin:** Atlas design review, 2026-11-29.
- **Evidence already seen:**
  - `proof-graphs.md` §6.1 describes the waist as the algorithm capsule: "a procedural
    bottleneck through which every upstream construction must pass". That makes the waist a
    capsule bottleneck by construction.
  - The pre-registered waist (W1′) is defined without reference to capsules. Its definition
    will live in the pre-registration, which does not exist yet. It will be written at the end
    of Phase 0, after calibration.
- **Conjecture:** None stated here. Both are to be measured.
- **Status:** `exploratory`.
- **Validation plan:** Measure both on the category A encodings, from the new encodings only.
  Report where they coincide and where they differ. Encoders are not told either definition:
  the protocol contains no waist definitions.
- **Related artifacts:** `INVENTORY.md` category A; `proof-graphs.md` §6.1; W1′
  pre-registration: **pending**, to be written at `docs/preregistration/` (filename TBD).
  - **2026-12-24:** the W1′ pre-registration is
    `docs/preregistration/W1PRIME_PREREGISTRATION.md`, frozen when its pull request is merged.
    Its §4 defines W1′ and reports the capsule bottleneck beside it, so both notions are measured.

## L-004 — Pure derived-edge subdivision preserves reachability, dominance and disjoint-path counts

- **Question:** Which structural quantities are unchanged when a derived edge is subdivided by
  a new intermediate node?
- **Origin:** ChatGPT, 2026-11-29. Relayed through Claude Chat and not re-derived in this PR.
- **Evidence already seen:** Claimed argument, under two conditions:
  - the protected vertices are not the subdividing vertex;
  - no direct edge already exists between the endpoints.
- **Conjecture:** Under those conditions, pure subdivision preserves reachability between
  original vertices, the dominance relations among them, and vertex-disjoint path counts
  between them.
- **Status:** `exploratory`. Relayed from the planning dialogue; not yet verified in the repo.
  - 2026-12-30: validation step (1) done, step (2) still open. Claude wrote the proof out as
    Proposition 1 in the methods paper (`papers/methods/methods-paper.md`, section 5.4), and on
    2026-12-29 it was checked by a reviewer other than its author: Dot, a ChatGPT session, on
    the liaison issue of the private repository `garywelz/duet-dot-liaison`. The verdict was
    correct, with clarifications now in the paper: acyclicity is not needed; the condition is
    that no edge u→v remains after the replacement (with the direct edge kept, a one-edge graph
    goes from 1 disjoint path to 2); paths may have length zero; path families consist of
    distinct paths; and the dominance part uses the reachability part. The original claim also
    came from ChatGPT (origin above), so the reviewer is outside the model that wrote this proof,
    not outside the model family that first stated it. The relay remark beside it holds only on
    the prepared graph and leaves L-005 open. Step (2), the empirical transformation test, has not
    been run.
- **Validation plan:** (1) Write the proof out and have it checked by a reviewer outside the
  model that produced it. (2) Test it empirically: apply subdivision as a `derived` transform to
  the transformation-test set (Euclid primes, P7b, Dickson) and compare the quantities.
- **Related artifacts:** `INVENTORY.md` (transformation-test set); `schema/SCHEMA.md` (derived
  records).

## L-005 — Attributed relay reduction is not confluent

- **Question:** Does attributed relay reduction give the same result whatever order the
  reductions are applied in?
- **Origin:** Atlas design discussion, 2026-11-29.
- **Evidence already seen:**
  - A parallel-relay counterexample shows that reduction is **not confluent** in general.
  - In that example, W1′ agrees on both outcomes.
- **Conjecture:** Open. W1′ may be invariant under the choice of reduction order even though the
  reduced graph is not. A route to a general statement is Newman's lemma: termination plus local
  confluence, restricted to whatever W1′ observes.
- **Status:** Relayed from the planning dialogue; not yet verified in the repo.
  - Non-confluence of the reduction: supported by counterexample, as relayed.
  - Invariance of W1′ in general: `unresolved`.
- **Validation plan:** (1) Write up the counterexample as a `derived`-record test fixture. (2)
  Attempt the Newman's-lemma argument. (3) Run every reduction order on the
  transformation-test set and compare W1′.
- **Related artifacts:** L-003, L-006.

## L-006 — Invariance framework: three transformation classes

- **Question:** Under which changes of presentation should structural measurements of a proof
  graph stay the same?
- **Origin:** Atlas design discussion, 2026-11-29.
- **Evidence already seen:** L-004 and L-005.
- **Conjecture:** There are three transformation classes, studied as progressively broader
  equivalences:
  1. **representation**: relabelling, edge-direction conventions, capsule form;
  2. **granularity**: subdivision, relay reduction, merging steps;
  3. **logical presentation**: e.g. reordering independent steps, or contrapositive versus
     contradiction.

  A measure earns trust by being invariant under the narrower classes. The examples in each
  class are the drafter's illustrations and are not part of the approved framework.
- **Status:** `exploratory`.
- **Validation plan:** Define each class as a versioned `derived` transform. Apply the classes
  in order to the transformation-test set, recording which measures survive which class.
- **Related artifacts:** `schema/SCHEMA.md` (derived records); L-004, L-005.

## L-007 — Edge semantics differ across engines

- **Question:** Can graph-structural findings transfer between engines whose edges mean
  different things?
- **Origin:** Atlas design discussion, 2026-11-29.
- **Evidence already seen:**
  - In ATAP an edge is justification: "B follows from, depends on, or uses A"
    (`proof-graphs.md` §3.3).
  - In GLMP an edge is process: a step or flow between stages.
- **Conjecture:** A candidate suite-wide principle: every engine states its edge semantics
  explicitly, and a cross-engine structural comparison is valid only between graphs with the
  same edge semantics, or through an explicit translation.
- **Status:** `exploratory`.
- **Validation plan:** Raise with Gary as a governance or suite question before treating it as a
  principle. If adopted, it belongs in shared governance, not here.
- **Related artifacts:** `research_focus.json` `atap-f4`; GLMP (copernicus-web).

## L-008 — How much does the change of encoding protocol alter measured structure?

- **Question:** For arguments that have both a legacy graph and a new encoding, how different
  are the two?
- **Origin:** Atlas design review, 2026-11-29. The decision to re-encode rather than migrate
  makes this measurable.
- **Evidence already seen:** None yet. The legacy graphs have been seen by the hypothesis
  developers, so any result is exploratory.
- **Conjecture:** None stated.
- **Status:** `exploratory`.
- **Validation plan:** For each of the 17 arguments with a legacy graph (`INVENTORY.md`; 15 before
  PR #3 located the P1 and P5 sub-graphs, 2026-11-29),
  compare the legacy graph with the reviewed new encoding. Compare node and edge counts, role
  distribution, capsule placement, and any measures adopted under L-003 and L-006. The legacy
  graph is read only after the new encoding is complete and reviewed.
- **Related artifacts:** `INVENTORY.md` (protocol comparison); `data/atlas/legacy/` (after
  block C).

## L-009 — In what form did Cantor himself prove the rationals countable?

- **Question:** What is the primary source for P5, the countability of the rationals in
  Cantor's own form? Is Cantor's argument a height ordering (as in his 1874 treatment of the
  algebraic numbers, P6) rather than the zigzag (diagonal-walk) picture usually credited to him?
- **Origin:** Gary's planning conversation, relayed 2026-11-29, which defined P5.
- **Evidence already seen:** None recorded in the repo. The manuscript (`proof-graphs.md` §3.3)
  refers to "the diagonal enumeration in the Rationals Are Countable proof" without a primary
  citation.
- **Conjecture:** None stated. The attribution of the zigzag picture to Cantor is in question.
- **Status:** `exploratory`. The source is TBD; it blocks encoding of P5.
  - **2026-11-30 (Gary, from the planning conversation's source search; not yet checked against
    the texts in the repo):**
    - Cantor's own 1873 proof is in his letters to Dedekind.
    - In the published 1874 paper (*J. reine angew. Math.* 77, pp. 258–262), the rationals appear
      only within the height enumeration of the algebraic numbers, which is P6.
  - **P5 is no longer blocked.** It now encodes the **textbook zigzag enumeration** (Hammack,
    *Book of Proof*, Theorem 14.4), labelled "textbook form, not Cantor's own" (`INVENTORY.md`
    row 4). The question of Cantor's own form stays open as history, but it no longer gates
    encoding.
- **Validation plan:** Locate Cantor's own statement and proof of the countability of the
  rationals in the primary literature, with exact edition and pages. Record what form the
  argument takes. Fix P5's argument record from that source alone. (Superseded for encoding by
  the 2026-11-30 decision above. It still applies if a "Cantor's own form" variant is ever
  added, for example from the 1873 Dedekind correspondence.)
- **Related artifacts:** `INVENTORY.md` row 4 (P5); P6 (row 5); L-012. The legacy
  `rationals-are-countable` sub-graph of Cantor Diagonal Proofs (PR #3) shows how the old corpus
  encoded it. It is not a source.

## L-010 — Legacy storage is fragmented

- **Question:** Where do the legacy proof graphs actually live, and is any one store complete?
- **Origin:** Core-lane legacy archive, atap PR #3, 2026-11-29.
- **Evidence already seen:** Of the 14 Table 1 entries:
  - **5 are stored as GCS JSON** (`processes/proof_graphs/`), mirrored exactly in Firestore
    `copernicusai/atap_graphs`. These are Pythagorean, FTA, Cantor Diagonal Proofs, Gödel
    Completeness and Gödel First Incompleteness.
  - **3 are stored as pages only** (`proof-graphs/*.md` / `.html`): Euclid Book I, Infinitely
    Many Primes and Goodstein.
  - **6 exist only in the manuscript:** Turing, Rice, Kleene, Dickson, Higman and Lawvere.

  Firestore `math_processes` is empty. The deployed `process-index.json` stores `nodes: 0,
  edges: 0` for the proof-graph entries.
- **Conjecture:** None. This is a state-of-the-record finding.
- **Status:** Recorded. Gary's decision (2026-11-29) is that the repo archive
  `data/atlas/legacy/` (PR #3) is the legacy record, and that nothing is written back to GCS or
  Firestore.
- **Validation plan:** None needed for the atlas, which uses only new encodings. If the live
  database is ever cleaned up, that is a separate Core-lane task.
- **Related artifacts:** PR #3 `data/atlas/legacy/README.md` (findings L1, L2, L4) and
  `MANIFEST.md`.

## L-011 — Table 1 counts differ from the stored graphs; the Gödel copies diverge

- **Question:** Do the published node and edge counts (manuscript Table 1) describe the graphs
  that are actually stored?
- **Origin:** Core-lane legacy archive, atap PR #3, 2026-11-29.
- **Evidence already seen:**
  - **Five entries do not match.** These are the inherited ones: Euclid Book I (Table 1
    41/48; stored 43/59), Pythagorean (33/39 vs 38/48), Infinitely Many Primes (14/17 vs 22/24),
    FTA (27/34 vs 46/49) and Cantor (42/50 vs 63/66). Counts are from PR #3's counter.
  - **The Gödel First Incompleteness copies diverge.** The HTML page and Figure 9 give 15/17,
    which matches Table 1; this is designated the primary legacy record. The JSON and its
    Firestore mirror, updated 2026-08-23, give 14/13; this is designated a divergent copy.
  - **The other entries match:** Goodstein, Gödel Completeness and the six manuscript-only
    entries.
- **Conjecture:** None. The original counting method is undocumented; helper charts may have
  been counted.
- **Status:** `unresolved`. Manuscript revision is deferred to Gary. Neither the manuscript nor
  the stored graphs are changed.
- **Validation plan:** If Gary revises Table 1, recount from the archived files with a
  documented method. For the atlas, all counts come from the new JSON encodings, so this does
  not block encoding.
- **Related artifacts:** PR #3 `data/atlas/legacy/README.md` (findings L3, L5) and `MANIFEST.md`;
  `proof-graphs.md` Table 1; L-008.

## L-012 — P5 may be essentially P6

- **Question:** Is Cantor's own proof that the rationals are countable a separate argument, or a
  special case of his 1874 result on the real algebraic numbers?
- **Origin:** Gary's planning conversation, relayed 2026-11-29.
- **Evidence already seen:** In Cantor 1874 (*J. reine angew. Math.* 77, pp. 258–262), the
  countability of the rationals follows as a special case of the algebraic-numbers result,
  because rationals are the algebraic numbers of degree 1. That makes it P6's argument rather
  than a separate zigzag argument. This is as relayed from the planning dialogue; it has not yet
  been checked against the text in the repo.
- **Conjecture:** If Cantor's own form is the 1874 special case, P5 and P6 may not be distinct
  arguments. P5 would then be P6 restricted to degree 1, or a scope on P6's encoding.
- **Status:** `exploratory`. It bears on L-009 (P5's source) and on whether P5 stays a separate
  row in category A.
  - **2026-11-30 (Gary):** in the published 1874 paper, the rationals appear only within the
    height enumeration of the algebraic numbers (P6). Cantor's own 1873 proof is in his letters to
    Dedekind. This supports the conjecture *for Cantor's published form*.
  - **P5 stays a separate row** because it now encodes the textbook zigzag enumeration (Hammack,
    Theorem 14.4), which is a different argument from P6's height ordering. The P5/P6 overlap
    therefore no longer arises in Phase 1.
- **Validation plan:** Resolve L-009 first. Read Cantor 1874 and any later Cantor text that
  treats the rationals on their own. If no separate argument exists, Gary decides whether P5
  becomes a scope on P6's encoding or is dropped from category A.
- **Related artifacts:** `INVENTORY.md` rows 4–5 (P5, P6); L-009.

## L-013 — The waist test is an exploratory case series, not a confirmatory test

- **Question:** Can the Phase 1 waist test (category A) confirm or refute the hypotheses, given
  how many of its arguments the hypothesis developers have already seen?
- **Origin:** Gary's review of the inventory and ledger, 2026-11-30.
- **Evidence already seen:** Category A has 11 arguments.
  - **5 have legacy graphs** (P1, P5, P7b, P10, P11), so the hypothesis developers have seen
    them.
  - **6 are independent:** P2, P4-lemma, P6, P7a, P8 and P9.
  - **Only 3 of the 6 discriminate** between the hypotheses: **P2, P8 and P9**.
- **Conjecture:** None. This is a design decision.
- **Status:** Decided (Gary, 2026-11-30). The waist test is a **pre-registered exploratory case
  series**. Its results are reported as exploratory and are not claimed as a confirmatory test.
  - **2026-11-30, pilot growth (Gary):** four rows are added, G1–G4, none with a legacy graph.
    - G1 is the Baire-category uncountability proof and G2 is Fourier's proof that e is
      irrational: *refutes, not diagonal*.
    - G3 is Löb's theorem and G4 is the λ-calculus fixed-point theorem: *constructs, diagonal*.

    Category A now has **15 arguments**: 5 with a legacy graph; **10 independent**; **7
    discriminating** (P2, P8, P9, G1–G4). The framing is unchanged: still an exploratory case
    series.
- **Validation plan:**
  - **Phase 2: a confirmatory replication on unseen proofs,** starting with
    Cantor–Schröder–Bernstein, which is held out of Phase 1 for this purpose.
  - **Phase 1 pilot growth:** a search for unseen discriminating proofs (no legacy graph;
    reflexive fixed-point proofs or non-diagonal refutations) is allowed, capped at about 5
    additions. See the open task in `INVENTORY.md`.
  - **The W1′ pre-registration** (pending, `docs/preregistration/`) should state this framing.
    - **2026-12-24:** stated in `docs/preregistration/W1PRIME_PREREGISTRATION.md` §1.
- **Related artifacts:** `INVENTORY.md` category A and its open task; L-003; L-012 (P5 may fold
  into P6, which would change the counts).

## L-014 — Induction proofs show no binding W1′ waist

- **Question:** Does the binding W1′ definition systematically find no waist in proofs by
  induction?
- **Origin:** The profile tool (`scripts/atlas/atlas_profile.py`, atap PR #6), run on the
  schema's induction example on 2026-11-30. This is a definition-level observation, not atlas
  data.
- **Evidence already seen:**
  - In the example, the base case and the inductive step enter G_N independently. Each has only
    root inputs: premises and the induction hypothesis, which is an Assumption and therefore a
    structural root.
  - They meet only at the final inference, so t has no derived dominator.
  - The induction-shaped test fixture `induction_local_waist` reproduces this.
- **Interpretation:** At the top level, an induction is a conjunction of independent subproofs.
  This matches a concern relayed from the ChatGPT review: that W1′ favors branching refutations
  over proofs built from independent parts.
- **Status:** `exploratory`.
- **Response (Gary, 2026-11-30):**
  - The binding definition is unchanged.
  - A **local waist profile** is added as an exploratory measure: the W1′ analysis repeated with
    each derived node as the target, on its ancestors. It is reported in a separate
    "exploratory" section of each profile and never changes the binding result.
  - On the fixture, the binding result is "no waist", while the inductive step's conclusion has
    a local W1′ waist.
- **Affects:** Euler's formula by edge induction (`INVENTORY.md` row 16) and the fundamental
  theorem of arithmetic (row 26). Both are expected to show no binding waist for this structural
  reason.
- **Validation plan:** When those encodings exist, report the binding and local results side by
  side. Check whether any non-induction argument shows the same pattern of independent
  conjunctive subproofs.
- **Related artifacts:** `scripts/atlas/atlas_profile.py` (`local_waist_profile`);
  `scripts/atlas/fixtures/induction_local_waist.json`; `scripts/atlas/examples/example_induction.json`;
  L-003.

## L-015 — A public repo makes blinding a retrieval question

- **Question:** What does "blind encoder" mean when the repo holding the hypotheses, earlier
  encodings and results is publicly readable?
- **Origin:** Codex's cross-review of atap PR #7 (2026-11-30), blocking finding.
- **Evidence already seen:**
  - The first blinding rule excluded only partners *with repo access*.
  - A fresh session with no checkout and no credentials can still reach ATAP material through
    web search, raw GitHub URLs, PRs or Issues, because the repo is public.
- **Conjecture:** None. This is a design gap.
- **Status:** Resolved in the rules (Gary, 2026-11-30); see `AGENTS.md` "Blinding (hard rule)"
  and `ENCODING_PROTOCOL.md` §1a.
  - A blind encoder runs with search, browsing and file retrieval disabled, and gets only the
    protocol and the cited source.
  - If retrieval cannot be disabled, lookups beyond the source are forbidden and every
    retrieval is listed.
  - The encoder declares any exposure to ATAP material.
  - An exposed or unclear encoding is recorded `blind: false`. It does not count in the waist
    test and is replaced by a fresh blind encoding.
- **Validation plan:** Each blind encoding's record carries the encoder's declaration and, where
  relevant, its retrieval list. The PI-informed and blinded reviews check that the declaration is
  present before an encoding counts in the waist test.
- **Related artifacts:** `AGENTS.md`; `docs/atlas/ENCODING_PROTOCOL.md` §1a; atap PR #7 (Codex
  review); L-013.
  - **2026-12-01:** §1a moved to `docs/atlas/OPERATOR_GUIDE.md` §1, unchanged in substance.
    The encoder now receives `ENCODER_PACKET.md` rather than the protocol. See L-016.

## L-016 — Blinding needs a self-contained encoder packet and memory-off sessions

- **Question:** Can a blind encoder actually be given "only the protocol and the source", and
  can that input avoid revealing the research questions?
- **Origin:** Claude (chat) review, 2026-12-01.
- **Evidence already seen:**
  - **The protocol was not self-contained.** `ENCODING_PROTOCOL.md` referred encoders to
    `SCHEMA.md` for the output format, but the blinding rule (L-015) gave encoders only the
    protocol and the source.
  - **The protocol leaked the research questions.** Its operator section (§1a) mentioned the
    waist test, and its scope section named an inventory label. It also pointed to the legacy
    graphs and the manuscript. An encoder reading the protocol would learn what is being
    measured.
  - **Memory carries context.** A chat session with memory on, or with project instructions, can
    carry knowledge of this project into the encoder even when retrieval is off.
- **Conjecture:** None. This is a design gap.
- **Status:** Resolved in the documents (2026-12-01; atap PR introducing this entry).
  - **`ENCODER_PACKET.md`** is everything an encoder receives besides the source: the encoding
    rules, the exact output format, a template with one node of each role, a self-check, and
    the closing declaration and lookup list. It names no research question.
    `scripts/atlas/test_encoder_packet.py` checks that it contains none of the forbidden terms,
    and that its template is a valid bundle.
  - **`OPERATOR_GUIDE.md`** holds the former §1a and the session rules: Claude incognito or a
    ChatGPT temporary chat, with memory and web search off; only the packet and the source
    text; record the session type, model and date; save the raw output unedited before any
    conversion.
  - **`ENCODING_PROTOCOL.md`** stays the maintainers' reference, unchanged in substance, and
    points to both.
- **Validation plan:** The first dry runs, on rehearsal proofs that are not atlas data, should
  show whether:
  - the packet alone yields valid bundles;
  - encoders declare no exposure;
  - the "unclear instructions" answers point to gaps in the packet.

  Record the outcomes in the research dialogue, and revise the packet's version when it
  changes.
- **Related artifacts:** `docs/atlas/ENCODER_PACKET.md`; `docs/atlas/OPERATOR_GUIDE.md`;
  `docs/atlas/ENCODING_PROTOCOL.md`; `scripts/atlas/test_encoder_packet.py`; L-015.

## L-017 — Dry run 1 (√2): packet gaps found; encoder judgment on re-chosen objects can move a structural feature

- **Question:** Does `ENCODER_PACKET.md` 0.1.0 let a fresh encoder produce a usable encoding,
  and where does it leave the encoder to guess?
- **Origin:** Dry run 1, a rehearsal and not atlas data. It used Hammack, *Book of Proof*,
  Edition 3.4, §6.1 (√2 is irrational), run in a Claude incognito chat by Gary on 2026-12-02.
  The raw output is in `data/atlas/raw/dry-runs/2026-12-02-sqrt2-claude-incognito.md`.
- **Evidence already seen:**
  - **The encoding is structurally valid.** `check_bundle` reports no errors. It has 20 nodes
    and 26 edges, one assumption, no capsule, and one scope on the conclusion.
  - **It fails the schema in one place:** `source.public_domain` is missing. The encoder lacked
    the information and said so.
  - **The run was not clean.** The chat was not fresh: an earlier exchange showed the packet's
    GitHub URL. The account's personal preferences were visible to the encoder; they contain no
    ATAP content. The encoder reported no lookups.
  - **The encoder listed eleven unclear points:**
    1. discharge by an inference node versus by the conclusion;
    2. unstated background facts;
    3. a cited result used twice;
    4. a chain of equalities;
    5. re-chosen variables;
    6. public-domain status, and missing pages or URL;
    7. who fills the encoder fields;
    8. exercises versus lemmas;
    9. empty notes;
    10. packet delivery;
    11. text-extraction artifacts.
  - **Re-chosen objects.** The source re-chooses a and b ("let this fraction be fully reduced").
    - **The encoder's judgment:** it encoded that step as an assertion (`n_s3`) and drew the
      squaring step (`n_s4`) from the original equation (`n_s2`) only. With that choice, `n_s3`
      feeds only `n_s8`.
    - **Under the rule now added** (later steps that use re-chosen objects depend on the
      re-choice node), `n_s4` and the steps after it would also depend on `n_s3`. So the edges
      into the main chain of the proof depend on this one judgment.
- **Conjecture:** None.
- **Status:** Packet gaps addressed (2026-12-02, atap PR #13).
  - **Packet 0.2.0 and protocol 0.2.0** add the mirrored rules on: conclusion discharge for a
    negated theorem; unstated background facts; reused cited results; one node per inference
    as presented; re-chosen objects; exercises and lemmas; omitting empty notes; repairing
    extraction artifacts; operator-filled metadata; exactly one scope; and the id syntax.
  - **`OPERATOR_GUIDE.md`** now requires a brand-new chat per encoding, with the packet and
    source in one message and never a URL alone, a fuller session log, and operator-filled
    metadata.
  - **`atlas_profile.py`** refuses dry-run inputs.
- **Validation plan:** Repeat the rehearsal under packet 0.2.0 in a brand-new memory-off chat.
  Compare the unclear-points list with this one.
- **Related artifacts:** `data/atlas/raw/dry-runs/2026-12-02-sqrt2-claude-incognito.md`;
  `docs/atlas/ENCODER_PACKET.md`; `docs/atlas/ENCODING_PROTOCOL.md`;
  `docs/atlas/OPERATOR_GUIDE.md`; L-016.

## L-018 — Two dry-run encodings of the same proof differ in definition premises and in whether the opening construction qualifies as a W1′ waist

*Retitled 2026-12-02 (Codex review of PR #14, accepted by Gary). The entry records an observed
contrast. The causal claim, that the premise convention alone decides the result, awaits the
paired calibration check below. The two dry runs also differ in encoder, packet version and
other parts of the graph.*

- **Question:** Does an encoding convention, here whether a definition the proof relies on gets
  its own Premise node, decide whether the opening construction of a proof qualifies as a waist?
- **Origin:** Hand trace by Claude (chat) of the two dry-run graphs of the √2 proof, 2026-12-02.
  These are dry runs, rehearsals and not atlas data:
  - dry run 1, Claude incognito, packet 0.1.0;
  - dry run 2, ChatGPT temporary chat, packet 0.2.0.
- **Evidence already seen** (relayed from the hand trace; one part checked in the repo):
  - **Dry run 1 (Claude):** definition premises fed the opening construction "√2 = a/b", giving
    it two converging inputs. Checked against
    `data/atlas/raw/dry-runs/2026-12-02-sqrt2-claude-incognito.md`: node `n_s2` has exactly two
    inputs, `n_s1` and the definition premise `n_p1` (definition of rational).
  - **Dry run 2 (ChatGPT):** following packet 0.2.0 rule 2b (an unstated fact gets a premise node
    only if the source states or cites it), it had one input there. **Checked 2026-12-02**
    against `data/atlas/raw/dry-runs/2026-12-02-sqrt2-chatgpt-temporary.md`:
    - the opening construction `n2` ("sqrt(2) = a/b") has exactly one input, `n1` (the
      assumption);
    - the graph has no definition premises; its only premise is the imported lemma `n7`;
    - the encoder's notes say it treated the definitions of rationality, evenness and oddness
      as implicit background.
- **Conjecture:** None stated beyond the question.
- **Status:** `exploratory`, an observed contrast only. The dry runs differ in more than the
  premise convention (encoder, packet version, and other nodes and edges), so they do not show
  that the convention is the cause. That claim is tested only by the paired calibration check
  below, on calibration encodings, not on dry runs, which the profiler refuses.
- **Response (Gary, 2026-12-02):** rule 2b is rewritten in packet and protocol 0.3.0. **Every
  definition a step relies on gets a Premise node** (`premise_subtype` definition), even when the
  source does not state it. Other unstated background facts stay in notes. The convention is
  thereby fixed for every encoder.
  - **Sharpened in 0.3.1:** a step relies on a definition when it uses the definition to move
    from a claim to its defining conditions. Mere use of a defined term does not create a
    premise.
- **Planned response in calibration (Gary, 2026-12-02):**
  - **A paired sensitivity check.** For each calibration encoding, run the same graph with and
    without each definition premise through the real pipeline:
    - `scripts/atlas/moves.py` `remove_premise` produces the "without" derived record, and
      `restore_premise` is its exact inverse (node, edges with metadata, scope memberships and
      capsule references all return to their original positions);
    - for every W1′ candidate, `scripts/atlas/atlas_profile.py` reports one maximum witness
      each way: the converging inputs (the root and entry of each disjoint path counted for C)
      and the first node of each diverging path counted for V. Witnesses need not be unique, so
      a displayed root shows only that a qualifying route through it exists. **Whether a
      premise changes the result is established by the controlled remove-and-rerun
      comparison**, not by the witness alone.
  - **Reporting rule, decided in advance:**
    - the **primary result uses the definitions convention**;
    - **any flip under the paired check is reported alongside it as a known sensitivity**.
  - **A toy demonstration exists:**
    `test_removing_definition_premise_flips_w1prime_and_report_names_cause` in
    `scripts/atlas/test_profile.py`.
- **Related artifacts:** `docs/atlas/ENCODER_PACKET.md` §2; `docs/atlas/ENCODING_PROTOCOL.md`
  §2; the two dry-run files; L-017; L-003.

## L-019 — A ChatGPT temporary-chat encoder reported prior project context

*Retitled 2026-12-02 (Codex review of PR #14, accepted by Gary): the title states the observed
exposure. How the context reached the session is unverified.*

- **Question:** Does a ChatGPT temporary chat keep the encoder blind?
- **Origin:** Dry run 2 (√2, ChatGPT temporary chat, packet 0.2.0), run by Gary on 2026-12-02.
  It is a rehearsal, not atlas data.
- **Evidence already seen:**
  - **The encoding was valid, but the session was not blind:** the encoder reported prior
    project context in its session.
  - **The exposure mechanism is unverified.** Gary used a temporary chat; whether it was
    personalized was not checked. A personalized temporary chat is one possible route (OpenAI's
    temporary chats are non-personalized by default but can be personalized); the record does
    not establish it.
  - **The encoder set `blind: true`** because packet 0.2.0 required it.
  - **Checked 2026-12-02** against
    `data/atlas/raw/dry-runs/2026-12-02-sqrt2-chatgpt-temporary.md`, which holds the raw output,
    saved unedited:
    - in its answer to question 1, the encoder reports that prior conversation context about
      the project was available in the session, including discussions of graph reduction,
      assumption discharge and the proposed pilot inventory;
    - it says it did not consult that context, and reports no lookups;
    - it states that it set `blind` to `true` because the packet required it, not as a
      certification of blindness;
    - the encoding is structurally valid (`check_bundle` reports no errors; 15 nodes, 18
      edges).
- **Conjecture:** None.
- **Status:** Resolved in the rules (Gary, 2026-12-02):
  - **OPERATOR_GUIDE §2:** ChatGPT encodings use a **non-personalized** temporary chat, checked
    before pasting; Claude encodings use incognito; the choice and how personalization was
    checked go in the session log.
  - **Packet and protocol 0.3.0:** the encoder leaves `blind` empty, and the operator sets it
    after reading the exposure declaration.
- **Validation plan:** Repeat the ChatGPT rehearsal under packet 0.3.0 in a non-personalized
  temporary chat, and check that the exposure declaration reports no project context.
- **Related artifacts:** `docs/atlas/OPERATOR_GUIDE.md` §§2–3; `docs/atlas/ENCODER_PACKET.md`
  §7; L-016; L-017.

## L-020 — Calibration encoders split on the waist over arrows into assumptions and single definition edges; assumptions made structural roots

*2026-12-24. Decided by Gary after seeing the calibration results, before the W1′
pre-registration is frozen. This entry says so plainly.*

- **Question:** Do two blind encoders, following the same packet, agree on whether a proof has a
  W1′ waist?
- **Origin:** Calibration, 2026-12-24. Eleven valid encodings: √2 (Hammack 6.1), Euclid IX.20
  (Joyce online edition) and Banach's fixed-point theorem (Lebl 7.6.2), one Claude and one ChatGPT
  encoding each under packet 0.3.1; then √2 and Euclid again under the first 0.4.0 draft (`0.4.0-draft1`, without the assumption rule below) (ChatGPT once
  each, Claude twice on √2 and once on Euclid). Every encoding was made in a new incognito chat and
  declared no exposure and no lookups. Records and scoring notes: `data/atlas/calibration/2026-12-24/`.
- **Evidence already seen:**
  - Under both packets the encoders agree on the overall shape of each proof but not always on
    the waist. Each disagreement comes down to one edge:
    - √2 under 0.4.0: ChatGPT drew the definition of irrational into the assumption node, which
      made the assumption a derived step with one input. Claude (two runs, which match each other)
      did not.
    - Euclid: ChatGPT drew the definition of measurement into the construction of DE (C=2);
      Claude did not (C=1).
  - Edges into assumption nodes appear in 5 of the 11 graphs, from both encoders (corrected
    after Codex's review of PR #21; the first count missed ChatGPT's 0.4.0-draft1 √2 graph). The packet
    said nothing about them. The pipeline already treated an assumption as a structural root
    (L-014, 2026-11-30); such an edge breaks that.
  - Banach shows no waist in either encoding, under any variant (the control).
  - With all definition premises removed, no graph has a waist.
- **Response (Gary, 2026-12-24):**
  - **Packet 0.4.0, section 5:** an `assumption` node has no incoming edges; edges for the
    objects or definitions it mentions go into the first step that uses it. Added to the
    section 8 checklist.
  - **Pipeline 0.2.0, step 1b:** the profiler ignores any edge into an `assumption` node and
    records each one in `provenance`, so older or non-conforming encodings are read the same way.
  - The W1′ definition itself is unchanged.
  - **Reporting (Gary, 2026-12-24):** every waist result is reported with definition premises
    (primary, per L-018) and with all definition premises removed.
- **Effect on calibration (pipeline 0.2.0):**
  - √2: waist in all five encodings (three Claude, two ChatGPT; corrected from "six" after
    Codex's review). C=3 in every Claude graph; C=2 in both ChatGPT graphs, which flip off without
    the definition of rational.
  - Euclid: no waist in the three encodings with case assumptions (both 0.4.0 runs and Claude
    0.3.1). The cases meet only at the conclusion, the pattern L-014 recorded for induction.
    ChatGPT's 0.3.1 encoding, which had no case assumptions, keeps a waist at DE.
  - Banach: no waist.
  - On the five 0.4.0 encodings the two encoders now agree on every proof.
  - With all definition premises removed: no waist in any of the 11 graphs.
- **Status:** `exploratory` for the calibration results. The rule and the pipeline step are
  binding from packet 0.4.0 and pipeline 0.2.0.
- **Caveats:**
  - The rule was chosen after seeing that it produces agreement. Its stated reason is the
    pipeline's earlier design (L-014) and the reading of a supposition as assumed, not derived.
  - It makes proofs by cases, like inductions, unlikely to show a top-level waist, which
    narrows what W1′ can detect.
  - In these calibration proofs every waist depends on definition premises: W1′ marks the step
    where an assumption meets the definitions that unpack it.
  - **Retrospective deletion is not prospective re-encoding** (Codex's review of PR #21). The
    profiler deletes an edge into an assumption; the packet tells encoders to draw it into the
    first step that uses the assumption instead. These can differ. On ChatGPT's 0.4.0-draft1 √2
    graph, deletion gives W1′ at n7 with C=2, which flips off without the definition of rational;
    redirecting the edge n1→n6 to n1→n7 gives C=3, which survives that removal. The primary result
    (waist present) is the same; the sensitivity is not. So the calibration results above show
    how pipeline 0.2.0 reads these graphs, not how encoders following the final packet would
    encode them. No encoder has yet been run on the final 0.4.0 packet.
  - The test set, encoded under the frozen packet, is the real test.
- **Related artifacts:** L-014, L-017, L-018, L-019; `ENCODER_PACKET.md` §5 and §8;
  `scripts/atlas/atlas_profile.py` step 1b; `test_profile.py` `AssumptionsAreRoots`.

## L-021 — W1′ test set, seven counting cases: the pattern favors H-D, 5 to 2

*2026-12-27. Written after all seven counting cases had been profiled and read, and revised the
same day after a second review (Dot, ChatGPT). The verdict is the one the frozen pre-registration
(§6d) defines, with the encodings that §6c counts. The observations under **Conjecture** were made
after seeing the results.*

- **Question:** On the seven counting cases, does a W1′ waist track the proof's logical role
  (H-R, refuting a correspondence) or its method (H-D, the diagonal pattern)?
- **Origin:** The W1′ pre-registration (`docs/preregistration/W1PRIME_PREREGISTRATION.md`,
  frozen at `92f6f6d`, 2026-12-24). Runs on 2026-12-24 and 2026-12-27, one Claude and one ChatGPT
  encoding per case under packet 0.4.0, profiled with pipeline 0.2.0. Records, closing answers,
  profiles, session logs and file hashes: `data/atlas/test-set/w1prime/`.
- **Evidence already seen:** the calibration (L-020) and the legacy graphs; none of the seven
  counting cases had been encoded before these runs.
- **Result (primary, with definition premises):**
  - **Agreed waist:** P2, G2 (both *refutes, not diagonal*); P9, G3, G4 (all *constructs,
    diagonal*).
  - **Agreed no waist:** P8, G1 (both *refutes, not diagonal*).
  - **Splits:** none.
  - **Matches:** H-D 5 (P8, G1, P9, G3, G4), H-R 2 (P2, G2). Under §6d rule 3 the pattern is
    described as **favoring H-D**. No significance test (n = 7).
  - **Without definition premises** (reported beside, does not vote): G2 loses its waist in both
    encodings, so H-D 6, H-R 1.
- **The series as conducted** (reported beside the verdict, never in its place): during the runs
  the first G4 ChatGPT run, made signed out, was excluded on a ground that §6b and §6c do not list,
  and a rerun counted. With the rerun, G4 is a split and the totals are H-D 4, H-R 2 (without
  definitions 5 to 1). The split has a one-edge reason: the rerun feeds the node that introduces g
  from a `theorem_condition` premise, which makes it a derived step with C=1 that every path
  passes through. Gary chose on 2026-12-27, after all results had been read, to apply §6c as
  frozen (Amendment 1, item 1). Both selections favor H-D.
- **Conjecture:** None adopted. Post hoc, the *refutes, not diagonal* cell divides by proof shape:
  the waist appears where the whole proof runs through one opening construction (P2's first nested
  interval, G2's writing e as a/b) and is absent where the last step joins two independently
  proved lines of argument (P8's two lemmas; G1's Baire theorem and the facts about singletons).
  Both encoders found local waists in P8 and G1 despite no binding waist; in P8 they lie one in
  each lemma, in G1 both lie inside the proof of Baire's theorem. In the *constructs, diagonal*
  cell every case has an agreed waist at the diagonal construction.
- **Status:** `exploratory`, as L-013 frames the whole series.
- **Validation plan:**
  - Run the eight non-counting cases (P6, P7a, P4-lemma, P1, P7b, P5, P10, P11) and report them
    case by case (§6d); their matches count for neither hypothesis.
  - The proof-shape observation above is a new conjecture. These data suggested it, so they cannot
    test it; Phase 2 (L-013) is where it could be tested on unseen proofs.
- **Caveats:**
  - Seven cases, two encoder families, one counting encoding each per case. The cases are not
    independent trials: P2, P8 and G1 are three proofs of the same theorem (§1).
  - The departures in Amendment 1: session types, one exclusion withdrawn and one confirmed,
    edition and excerpt choices, invisible characters removed from two Claude copies, encoders'
    own text repairs, and records that are transcriptions. No saved graph was edited and nothing
    was rescored under a changed instrument; item 1 changes which G4 encoding counts.
  - The verdict is conditional on Gary's judgment that P9's ChatGPT encoding is eligible on the
    evidence recorded at the time (Amendment 1, item 3). A stricter reader would treat P9 as
    missing and withhold the verdict under §6e, not count it as a negative.
  - G2's waist depends on the definition of rational in both encodings.
  - The calibration showed that one edge can decide a waist (L-018, L-020); the G4 rerun is such a
    case.
- **Related artifacts:** L-013, L-014, L-018, L-020; the pre-registration §§5, 6c, 6d, 10
  (Amendment 1); `data/atlas/test-set/w1prime/RESULTS.md`.

## L-022 — W1′ test set, eight non-counting cases: no refutes-diagonal case has an agreed binding waist

*2026-12-28. Written after all eight non-counting cases had been profiled and read. These cases
count for neither hypothesis (§6d), and nothing here changes the verdict of L-021. This entry is
also the ledger record of Amendment 3 (§9), written after the same results had been read. The
observations under **Conjecture** were made after seeing the results.*

- **Question:** What do the eight arguments outside the verdict (P6, P4-lemma, P7b, P10, P7a, P1,
  P5, P11) show, case by case?
- **Origin:** The W1′ pre-registration §6d and Amendment 2 (§10). Runs on 2026-12-28 with the
  command-line tools, one Claude-family and one ChatGPT-family encoding per case, packet 0.4.0,
  pipeline 0.2.0. Records, raw output, closing answers, profiles, session logs and file hashes:
  `data/atlas/test-set/w1prime/`.
- **Evidence already seen:** the seven counting cases (L-021), the calibration (L-020) and the
  legacy graphs of P1, P5, P7b, P10 and P11.
- **Result (primary, with definition premises):**
  - **Agreed waist:** P11 (*constructs, diagonal*), at the choice of an index for the
    diagonalized function, in both encodings.
  - **Agreed no waist:** P6 (*constructs, not diagonal*); P4-lemma, P7b and P1 (*refutes,
    diagonal*); P5 (*constructs, diagonal*).
  - **Splits:** P7a (*refutes, diagonal*; Claude has a waist at the general lemma) and P10
    (*constructs, diagonal*; Claude has a waist at the step that takes ḡ).
  - **Without definition premises:** P10 becomes an agreed waist; P6 becomes a split (Claude
    gains a waist); the rest are unchanged.
  - All sixteen runs were valid and judged blind on the §6b test; none was repaired or
    excluded. What the set-up enforced and what it did not is in Amendment 3.
- **Conjecture:** None adopted. Post hoc: in the *refutes, diagonal* cell, where both hypotheses
  predict a waist, none of the four cases has an agreed binding waist: three are agreed no waist
  and one is a split, which is not four agreed no waists. It says nothing about local waists:
  P7b has a local waist in both encodings (at the step after the countability assumption), and
  P1 and P7a have local waists in at least one. In P4-lemma and P7b neither graph
  has a derived step that every path to the target passes through; in P1 the only such step in
  each graph is a set-up step with one input; in P7a ChatGPT's graph reaches the contradiction by
  a second path that bypasses the general lemma. In the counting *constructs, diagonal* cases
  (L-021) and in P11 the waist sits at the diagonal construction; P5 is an agreed no waist and P10
  a split.
  For the two splits, a sufficient structural difference in the encoded graphs (not
  necessarily the only one, and not evidence that the proofs differ) is of a different kind in
  each: in P10, one definition premise (the diagonal map), the calibration's pattern (L-020); in
  P7a, whether the listing supposed to exhaust M is a step of its own.
- **Status:** `exploratory`, as L-013 frames the whole series.
- **Validation plan:**
  - The refutes-diagonal observation came from these data, so they cannot test it; Phase 2 (L-013)
    is where it could be tested on unseen proofs.
  - Two packet gaps that encoders raised independently, for a later packet version: how far a
    lemma-only scope bounds the graph (both P4-lemma encoders), and how to encode a proof worked
    on one example and then declared general (both P1 encoders).
  - The optional reliability rerun of the seven counting cases (Amendment 2) runs only on Gary's
    word, and stays a separate series.
- **Caveats:**
  - Eight cases, two encoder families, one encoding each. Five have legacy graphs, so even their
    blind encodings are exploratory (§1). They are not independent: P1 and P7a come from the
    same 1891 paper of Cantor's, and P7b proves the same theorem as the counting cases P2, P8 and
    G1. Neither the eight nor all fifteen are independent trials.
  - These runs used command-line tools and settings that differ from the counting cases' chat
    sessions (Amendment 2); the two sets are not one series. The ChatGPT-family effort setting is
    the closest available match, not an exact one.
  - Each Claude-family encoder saw its run folder's name and an empty memory folder path, and in
    P5 the account email address; none is project material. Blindness rests on the recorded
    absence of lookups, not on an enforced file boundary (Amendment 3).
- **Related artifacts:** L-013, L-020, L-021; the pre-registration §§1, 4, 6d, 9, 10 (Amendments 2
  and 3);
  `data/atlas/test-set/w1prime/RESULTS.md`.
