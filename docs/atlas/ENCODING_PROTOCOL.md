# ATAP atlas encoding protocol (version 0.3.1)

This protocol is the **maintainers' reference** for how one cited argument becomes one atlas
encoding. The data format is in [`schema/SCHEMA.md`](schema/SCHEMA.md). Record the protocol (or
packet) version used in `encoder.prompt_version`.

**What encoders and operators receive (2026-12-01; ledger L-016):**

- **Encoders** do not receive this file. They receive only
  [`ENCODER_PACKET.md`](ENCODER_PACKET.md) and the source text. The packet restates these rules
  self-containedly, with the output format and a template, and leaves out anything about the
  research questions.
- **Operators**, meaning whoever runs an encoder, follow
  [`OPERATOR_GUIDE.md`](OPERATOR_GUIDE.md). It covers blinding, the exposure rule, memory-off
  sessions, and recording and saving output.
- **Keep the three in step.** When a rule here changes, change the packet to match. A test
  (`scripts/atlas/test_encoder_packet.py`) checks that the packet contains no forbidden terms.

The protocol deliberately states no hypotheses about what encoded proofs will show. It also
defines no structural measures. Encoders apply the rules below and record their judgment calls.

## 1. Work from the cited source

- Encode from the source cited in the argument record: its exact edition and pages.
- **Never look at a legacy graph** (the archived Mermaid graphs under `data/atlas/legacy/`, the
  figures in the manuscript, or the Mathematics Database entry pages) before or while encoding.
- When an argument is double-encoded, the two encoders work blind to each other and to every
  other encoding of the argument. The operator sets `blind: true` only if that held, after
  reading the encoder's exposure declaration. The encoder leaves `blind` empty (v0.3.0).
- **Source-access principle** (Gary, 2026-11-30). Blind encoders must be able to read the
  source.
  - When choosing a source, prefer one that is **freely readable online**: a public-domain
    scan, an open-access book, or freely distributed lecture notes. Record where it can be
    read in `source.url`.
  - Free to read is not the same as free to copy. `text_policy` stays `citation-only` for
    every in-copyright source, however freely readable (see §7).
  - Use a source that is not freely readable only when no open source is rigorous enough.
    Record that judgment in the argument's `notes`.

## 1a. Running a blind encoding

**Moved to [`OPERATOR_GUIDE.md`](OPERATOR_GUIDE.md) §1 (2026-12-01), unchanged in substance.**
It covers blinding as a retrieval question, the encoder's inputs, the exposure declaration, and
the exposure rule. It is addressed to the operator, not the encoder.

## 2. The nine roles

Eight role definitions are copied verbatim from `proof-graphs.md` §3.3. The ninth, Premise, is
new.

| Role | Definition |
|---|---|
| Source | The theorem, proposition, or claim being proved |
| Premise | An established mathematical fact or background requirement the argument uses (axiom, definition, imported theorem or lemma, background fact) |
| Assumption | A temporary assumption (e.g., for contradiction or induction) |
| Construction | An object explicitly constructed in the proof |
| Assertion | A claim that follows from prior steps |
| Inference | A logical inference rule or proof step |
| Algorithm Capsule | An embedded algorithmic substructure within the proof |
| Contradiction | A contradiction reached (in proof by contradiction) |
| Conclusion | The final conclusion establishing the theorem |

- **Source is not a graph node.** It is the theorem record (`theorem.statement`). Do not draw a
  node for the claim being proved.
- **Premise vs Assumption.** A Premise is established and never discharged. An Assumption is
  temporary, has a recorded scope, and is discharged. Give each Premise a `premise_subtype`
  where it is clear: `axiom`, `definition`, `imported_theorem`, `imported_lemma` or
  `background_fact`.
- **Rules added after dry run 1 (2026-12-02; ledger L-017).** These are mirrored word for word in
  `ENCODER_PACKET.md`.
  - **Exercises and lemmas cited from elsewhere are imported_lemma; named theorems are
    imported_theorem.**
  - **Every definition a step relies on gets a premise node (premise_subtype definition), even when the source does not state the definition. A step relies on a definition when it uses the definition to move from a claim to its defining conditions (for example, from "the matrix M is symmetric" to "M equals its transpose"); mere use of a defined term does not create a premise. Other unstated background facts get a premise node only if the source states or cites them; otherwise record them in notes.**
  - **A cited result used more than once is one node, with an edge to every step that uses it,
    even where the source does not re-cite it; note the uncited uses.**

## 3. Nodes and edges

- **Edge direction.** In the words of `proof-graphs.md` §3.3: "an edge from A to B means B follows
  from, depends on, or uses A." In JSON this is `{"from": "A", "to": "B"}`.
- **One role per node.** Each node has exactly one role. For ambiguous steps, apply the decision
  rule of `proof-graphs.md` §3.3, quoted verbatim:

  > The decision rule applied in the Mathematics Database is to assign the role that best
  > captures the step's primary proof-theoretic function. A step that constructs an object and
  > asserts a property of it in the same move is classified as a Construction if the object's
  > existence is what the proof requires, and as an Assertion if the property is what the proof
  > requires. A step that draws a final inference is classified as a Conclusion rather than an
  > Inference if it directly establishes the theorem being proved.

  Record each such decision in the node's `notes`.
- **AND / OR.** Leave `dependency_type` at its default `AND`. Use `OR` only when a step
  genuinely needs just one of several alternatives, and say why in the edge's `notes`.
- **Statements.** `label` is a short display label and `statement` a short paraphrase in your own
  words.
- **When a step re-chooses objects (for example, "choose the smallest such n instead"), a later step has a direct edge from the re-choice node only if the step itself uses the re-chosen objects; otherwise its dependence may be transitive.**
- **Omit the notes field on nodes with no judgment call.**

## 4. Algorithm capsules

The capsule criterion, verbatim from `proof-graphs.md` §6.1:

> a capsule is a self-contained procedural substructure with its own input/output logic, not
> merely a sequence of construction steps.

- Mark a capsule only where the source's argument meets this criterion. Do not mark one because
  the theorem or its subject matter is expected to have one.
- Record each capsule in one form only. Its steps are ordinary graph nodes carrying the
  `capsule_id`, each with whatever role fits. The capsule record lists them and gives the
  procedure's `inputs` and `outputs`. A one-step capsule is a single `algorithm_capsule` node.
  Do not use a nested internal graph: it is reserved and rejected.
- **Iteration in an algorithm goes inside a capsule.** Loops and recursion within a procedure
  are internal to the capsule. They never appear at proof level.

## 5. Acyclicity: induction and contradiction

The proof-level graph is acyclic. Cycles may appear only inside capsules.

**Induction.**

- The base case and the inductive step are separate subgraphs.
- The induction hypothesis P(n) is an **Assumption**. Its scope is the inductive step, and the
  step discharges it: the discharging node concludes "P(n) implies P(n+1) for every n" (or the
  strong-induction or structural-induction analogue).
- The induction principle (ordinary, strong, well-founded, structural, transfinite) is a
  **Premise**, normally `premise_subtype: axiom` or `imported_theorem`.
- The Conclusion depends on the base case, the discharging node, and the induction-principle
  Premise.
- **No back-edges at proof level.** Do not draw an edge from the inductive step back to the
  hypothesis. That convention in `proof-graphs.md` §4.2 is superseded for atlas encodings.

**Contradiction.**

- Introduce the reductio assumption as an Assumption node.
- Record its scope: every node derived under it, including the Contradiction node.
- It is discharged at the step that concludes from the Contradiction node, typically an
  Inference ("so the assumption is false"). That step lies outside the scope.
- **When the assumption is exactly the negation of the theorem, the conclusion node discharges it directly; do not add a separate inference node.** **The discharging node always has a direct edge from the assumption it discharges.**

For every Assumption, `assumptions[]` records `assumption_node_id`, `scope_node_ids` and
`discharged_by_node_id`. The checker rejects any node that uses an assumption outside its
recorded scope without passing through the discharge.

## 6. Granularity

- **One inference per node, at the level the source states it.** Do not split a step that the
  source treats as one, and do not merge steps that it gives separately.
- **One node per inference, even within one sentence; a chain of equalities counts as one inference.**
- **Repair text-extraction artifacts in the source (for example, a symbol rendered as a stray
  letter) and record each repair in the encoding's notes.**
- Imported results the source cites stay as single Premise nodes. Do not expand their proofs.
- Where the source is ambiguous about the level of a step, choose and **record the judgment
  call in `notes`**: the node's notes for a local decision, the encoding's notes for a global one.

## 7. Copyright

- Sources still in copyright are **citation-only** (`text_policy: "citation-only"`). Store the
  citation (exact edition and pages) and your own paraphrased statements. Store no quoted text
  from the source.
- Text may be stored (`source_text`) only for public-domain sources.

## 8. Scope

**Record exactly one scope, targeting the node the operator names: the conclusion, or a designated lemma when the operator requests a lemma-only scope.** **The operator always names the scope target; if none is named, the default is the conclusion.** In the lemma-only case the
scope targets that lemma node with `target_kind: "designated_lemma"`, and no conclusion scope is
required.

- **Changed 2026-12-02 (Codex review of PR #13).** The encoder records exactly one scope.
  Maintainers may add further scope records later.
- **The encoding still has exactly one Conclusion node,** whatever the scope targets.

## 9. After encoding

- Run `python scripts/atlas/gen_mermaid.py FILE.json`. It runs the checks before rendering. Fix
  every error it reports; never edit the generated Mermaid.
- An encoding is never modified once accepted. Corrections create a new encoding; the old one
  is marked `superseded`. Transformations create `derived` records.
- Reviews are recorded separately: `pi_informed_review` and `blinded_independent_review`.

## 10. Encoder output fields

These are the field names an encoder's output uses. The full definitions are in `SCHEMA.md`.

- **Every id (theorem, argument, encoding, scope, node and capsule) uses ASCII characters only:
  it starts with an ASCII letter or digit and continues with ASCII letters, digits, '.', '_' or
  '-'.**
- **Leave the encoder fields, the date, the pages, the URL, the public-domain status, the text policy and the blind field empty; the operator fills them in after the run, setting blind after reading your exposure declaration.** See `OPERATOR_GUIDE.md` §3. The
  encoder uses `""` for empty text, and `null` for the public-domain status and `blind`. The
block below must be **identical** in `ENCODER_PACKET.md` §7, and so must the role list in §2
(names and order, with Source excluded from the packet because it is not a node).
`scripts/atlas/test_encoder_packet.py` fails if either differs, or if a field is missing from
the schema.

```fields
theorems: theorem_id, statement, domain, background_assumptions, notes
arguments: argument_id, theorem_id, variant_id, method, source, text_policy, notes
source: citation, edition, pages, public_domain, url
encodings: encoding_id, argument_id, provenance, status, blind, encoder, pi_informed_review, blinded_independent_review, notes, graph
encoder: model_family, model, prompt_version, date
scopes: scope_id, encoding_id, target_node_id, target_kind, description
nodes: id, role, premise_subtype, label, statement, capsule_id, notes
edges: from, to, dependency_type, notes
capsules: capsule_id, member_node_ids, inputs, outputs, description
assumptions: assumption_node_id, scope_node_ids, discharged_by_node_id
```
