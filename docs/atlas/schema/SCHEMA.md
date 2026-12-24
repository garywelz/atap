# Atlas data format (schema 0.1.0)

`atlas.schema.json` (JSON Schema, draft 2020-12) defines the records of the ATAP proof-graph
atlas. JSON is the master format. Mermaid is generated from it by
`scripts/atlas/gen_mermaid.py` and is never edited by hand.

Decisions behind this format were approved by Gary on 2026-11-29:

- a nine-role vocabulary;
- Source recorded as metadata outside the graph;
- proof-level acyclicity, with induction kept acyclic through assumption discharge;
- JSON as the master format;
- a four-unit data model;
- fresh encoding of every atlas graph, with the old Mermaid graphs archived unchanged as
  legacy records.

How to encode is set out in [`../ENCODING_PROTOCOL.md`](../ENCODING_PROTOCOL.md).

## Files

An atlas file is one JSON object with `atlas_schema_version: "0.1.0"` and a `record_type`. It
takes one of two forms:

- **a single record**: `record_type` is `theorem`, `argument`, `encoding`, `scope` or `derived`,
  and the record's fields sit at the top level; or
- **a bundle**: `record_type: "bundle"` with arrays `theorems`, `arguments`, `encodings`,
  `scopes`, `derived` (all optional). Inside a bundle, cross-references are checked.

The worked example is `scripts/atlas/examples/example_induction.json`. It illustrates the
format and is not atlas data.

## The four units (plus derived records)

```
theorem 1──* argument 1──* encoding 1──* scope
                               │
                               └──* derived (transformed copies; source never modified)
```

### theorem — what is proved

| field | required | meaning |
|---|---|---|
| `theorem_id` | yes | stable id |
| `statement` | yes | the exact statement, including any version fixed for the atlas |
| `domain` | yes | mathematical area |
| `background_assumptions` | no | ambient framework shared by every argument (e.g. ZFC, classical logic) |
| `notes` | no | |

The theorem record holds what the manuscript called the **Source** node. Source is never a
graph node.

### argument — one proof, or one variant of a proof, from one source

| field | required | meaning |
|---|---|---|
| `argument_id` | yes | stable id |
| `theorem_id` | yes | the theorem it proves |
| `variant_id` | no | variant label, e.g. `P7a`, `P7b`; `null` if none |
| `method` | yes | short description of the method |
| `source` | yes | `citation`, `edition` (exact edition or printing), `pages`, `public_domain`, optional `url` |
| `text_policy` | yes | `citation-only` or `public-domain-text` |
| `source_text` | no | allowed **only** when `text_policy` is `public-domain-text`, which in turn requires `source.public_domain: true` |

In-copyright sources are always `citation-only`.

**Source-access principle** (Gary, 2026-11-30). Blind encoders must be able to read the source,
so prefer a source that is freely readable online and record where in `source.url`.

- `text_policy` stays `citation-only` for in-copyright sources, even when they are freely
  readable. Only public-domain sources may carry `source_text`.
- Where a source that is not freely readable is chosen because no open source is rigorous
  enough, say so in the argument's `notes`.
- Adaptations of a source's argument, such as Cauchy's polyhedral proof of Euler's formula
  encoded in plane-graph form, are recorded the same way, as a judgment call in `notes`.

See `ENCODING_PROTOCOL.md` §1.

### encoding — one encoder's graph of one argument

| field | required | meaning |
|---|---|---|
| `encoding_id` | yes | stable id |
| `provenance` | yes | `new` or `legacy` |
| `argument_id` | new only | the argument encoded |
| `argument_ids` | legacy only | the argument(s) a legacy graph covers. A legacy graph may cover several arguments, e.g. the Pythagorean hybrid. |
| `encoder` | new only | `model_family`, `model`, `prompt_version`, `date` |
| `blind` | new only | true if the encoder had seen no other encoding (legacy or new) of this argument |
| `status` | yes | `planned`, `in_progress`, `encoded`, `in_review`, `validated`, `rejected`, `superseded`, `archived` (legacy only), or `example` |
| `pi_informed_review` | yes (may be `null`) | review by the PI, who knows the hypotheses: `reviewer`, `date`, `outcome`, `notes` |
| `blinded_independent_review` | yes (may be `null`) | review by someone blind to the hypotheses and to other encodings; same fields |
| `graph` | new only | the proof graph (below) |
| `legacy_archive_path` | legacy only | must start with `data/atlas/legacy/` |
| `notes` | no | the encoder's judgment calls |

The two validation records are separate fields and are never merged into one review.

**Legacy encodings** carry no graph. They point to the unchanged archived Mermaid file and are
**never analyzed as atlas data**. `gen_mermaid.py` refuses to render them.

### scope — what an encoding is measured up to

| field | required | meaning |
|---|---|---|
| `scope_id` | yes | stable id |
| `encoding_id` | yes | the encoding |
| `target_node_id` | yes | a node in that encoding's graph |
| `target_kind` | yes | `conclusion` (the target must have role `conclusion`) or `designated_lemma` (any node named as the target, e.g. P4's generic-real lemma) |
| `description` | yes | |

### derived — transformed copies

Every transformation of a graph produces a separate `derived` record. Examples are subdivision,
relay reduction and re-granularization. The record has these fields:

- `derived_id`
- `source_encoding_id`
- `transform`: `name`, `version`, optional `parameters`
- `created`: the date
- `graph`
- optional `notes`

**Original encodings are never modified.** A derived graph meets the same graph constraints as an
encoding.

## The graph

```json
"graph": {
  "nodes":       [ { "id", "role", "premise_subtype"?, "label", "statement", "capsule_id"?, "notes"? } ],
  "edges":       [ { "from", "to", "dependency_type"?, "notes"? } ],
  "capsules":    [ { "capsule_id", "description"?, "member_node_ids", "inputs", "outputs" } ],
  "assumptions": [ { "assumption_node_id", "scope_node_ids", "discharged_by_node_id" } ]
}
```

- **Roles.** A node's `role` is one of `premise`, `assumption`, `construction`, `assertion`,
  `inference`, `algorithm_capsule`, `contradiction`, `conclusion`. These eight graph roles, plus
  Source as theorem metadata, make up the nine-role vocabulary. `source` is not a legal node role.
- **`premise_subtype`** is optional, allowed only on Premise nodes, and takes one of `axiom`,
  `definition`, `imported_theorem`, `imported_lemma`, `background_fact`, `theorem_condition` (the theorem's own conditions; added with packet 0.4.0).
- **`statement`** is the encoder's short paraphrase. It is never copied text from an
  in-copyright source.
- **Edges.** `{from: A, to: B}` means **B depends on, follows from, or uses A**.
  `dependency_type` is reserved and defaults to `AND`. Use `OR` only for genuine alternatives,
  where B needs just one of the OR-sources.
- **Capsules** have a single storage form (Gary, 2026-11-29). The capsule's steps are ordinary
  graph nodes, each carrying the `capsule_id`. The capsule record lists them in
  `member_node_ids` and gives the procedure's `inputs` and `outputs`, as graph node ids or short
  descriptions. Cycles among a capsule's members are allowed. Members are rendered as a Mermaid
  subgraph.
  - Member steps take whatever role fits. A node with role `algorithm_capsule` must belong to a
    capsule record. A one-step capsule is a single `algorithm_capsule` node listed as the
    capsule's only member.
  - *Reserved, not accepted:* a nested `internal_graph` form, where a capsule's steps sit inside
    the capsule record. The schema does not allow it, and `gen_mermaid.py` rejects it with an
    explicit message. One form means the same structure is never encoded two ways.
- **Assumptions.** Each Assumption node has exactly one record. The record gives the nodes that
  lie within its scope and the node at which it is discharged.

## Constraints

JSON Schema enforces the shape: enums, required fields, the legacy/new split, and the text
policy. `gen_mermaid.check_bundle()` enforces the rest. A graph that fails these checks is not
rendered.

1. **Proof-level acyclicity.** Each capsule is collapsed to one vertex, and the resulting graph
   must be acyclic.
2. **Cycles only inside capsules.** Cycles may appear among the members of a capsule and
   nowhere else. An induction back-edge (inductive step → hypothesis) is therefore rejected.
3. **No Source node in the graph.**
4. **Each scope target exists.** A `conclusion`-kind target must have role `conclusion`.
5. **References resolve.** Every edge endpoint, capsule member, assumption,
   scope node and discharging node exists. Inside a bundle, theorem, argument and encoding ids
   resolve too.
6. **Assumption discharge (strict).** The discharging node depends on the assumption. It lies
   outside the scope. Every node that depends on the assumption without passing through the
   discharging node is listed in the scope. As in natural deduction, anything derived while an
   assumption is open lies within its scope.

   The check **stops at the discharging node**. A step that depends on the assumption only
   through the discharging step is outside the scope and is not flagged. A step that also uses
   the open assumption directly is still in scope. Both cases are tested.
7. **Capsule records are complete.** Each capsule lists its members. Every node carrying a
   `capsule_id` is a listed member. Every `algorithm_capsule` node belongs to a capsule.

## Tooling

```
python scripts/atlas/gen_mermaid.py FILE.json [--encoding ID] [-o OUT.mmd]
python -m pytest scripts/atlas
```

The tooling needs only the standard library. If `jsonschema` is installed, the file is also
validated against `atlas.schema.json`, and the schema tests run instead of being skipped.

## Versioning

`atlas_schema_version` is `0.1.0`. A change that invalidates existing records bumps the minor
version until 1.0. Records are never rewritten to a new version in place. A migration produces
`derived`-style new records, and the originals stay unchanged.
