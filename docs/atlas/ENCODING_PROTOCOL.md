# ATAP atlas encoding protocol (version 0.1.0)

This protocol tells an encoder how to turn one cited argument into one atlas encoding. The
data format is in [`schema/SCHEMA.md`](schema/SCHEMA.md). Record the protocol version you used
in `encoder.prompt_version`.

The protocol deliberately states no hypotheses about what encoded proofs will show. It also
defines no structural measures. Encoders apply the rules below and record their judgment calls.

## 1. Work from the cited source

- Encode from the source cited in the argument record: its exact edition and pages.
- **Never look at a legacy graph** (the archived Mermaid graphs under `data/atlas/legacy/`, the
  figures in the manuscript, or the Mathematics Database entry pages) before or while encoding.
- When an argument is double-encoded, the two encoders work blind to each other and to every
  other encoding of the argument. Set `blind: true` only if that held.
- **Source-access principle** (Gary, 2026-11-30). Blind encoders must be able to read the
  source.
  - When choosing a source, prefer one that is **freely readable online**: a public-domain
    scan, an open-access book, or freely distributed lecture notes. Record where it can be
    read in `source.url`.
  - Free to read is not the same as free to copy. `text_policy` stays `citation-only` for
    every in-copyright source, however freely readable (see §7).
  - Use a source that is not freely readable only when no open source is rigorous enough.
    Record that judgment in the argument's `notes`.

## 1a. Running a blind encoding (for the person who runs the encoder)

This repo is public, so blinding is a question of retrieval, not only of repo access (ledger
L-015; Gary, 2026-11-30).

- **No partner with repo access may be a blind encoder.** Use a fresh session.
- **Disable retrieval.** Run the encoder session with web search, browsing and file retrieval
  disabled.
- **Inputs.** Give it only this protocol and the cited source, as a file or one named URL.
- **If retrieval cannot be disabled,** the brief must forbid any lookup beyond the cited source,
  and the encoder must list every retrieval it made.
- **Declaration.** At the end, the encoder states whether it saw any ATAP material: the repo,
  prior encodings, hypotheses or discussion.
- **Exposure rule.** If exposure occurred or cannot be ruled out:
  - record the encoding with `blind: false` and a note in `notes` saying what was seen;
  - it may still enter the atlas as exploratory data, but **it does not count in the waist
    test**;
  - make a fresh blind encoding to replace it.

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

For every Assumption, `assumptions[]` records `assumption_node_id`, `scope_node_ids` and
`discharged_by_node_id`. The checker rejects any node that uses an assumption outside its
recorded scope without passing through the discharge.

## 6. Granularity

- **One inference per node, at the level the source states it.** Do not split a step that the
  source treats as one, and do not merge steps that it gives separately.
- Imported results the source cites stay as single Premise nodes. Do not expand their proofs.
- Where the source is ambiguous about the level of a step, choose and **record the judgment
  call in `notes`**: the node's notes for a local decision, the encoding's notes for a global one.

## 7. Copyright

- Sources still in copyright are **citation-only** (`text_policy: "citation-only"`). Store the
  citation (exact edition and pages) and your own paraphrased statements. Store no quoted text
  from the source.
- Text may be stored (`source_text`) only for public-domain sources.

## 8. Scope

Record at least one scope per encoding. Its target is usually the Conclusion node. Where the
inventory says "scope only" (e.g. P4's generic-real lemma), the scope targets that designated
lemma node with `target_kind: "designated_lemma"`.

## 9. After encoding

- Run `python scripts/atlas/gen_mermaid.py FILE.json`. It runs the checks before rendering. Fix
  every error it reports; never edit the generated Mermaid.
- An encoding is never modified once accepted. Corrections create a new encoding; the old one
  is marked `superseded`. Transformations create `derived` records.
- Reviews are recorded separately: `pi_informed_review` and `blinded_independent_review`.
