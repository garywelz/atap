# Encoder packet (version 0.4.0)

You will be given this packet and **one source text** containing a proof, in the same message.
Your task is to turn that proof into a **dependency graph** in the JSON format below. Everything
you need is in this packet and the source. Use nothing else.

---

## 1. Ground rules

- **Work only from the source text you were given,** at the level of detail it uses.
- **Do not look anything up:** no web search, no browsing, no other files, no other proofs or
  encodings of this result.
- **Write statements in your own words.** Do not copy sentences from the source.
- **Record every judgment call** in a `notes` field, either on the node concerned or in the
  encoding's `notes` for decisions that affect the whole graph.
- **Omit the notes field on nodes with no judgment call.**
- **Repair text-extraction artifacts in the source (for example, a symbol rendered as a stray
  letter) and record each repair in the encoding's notes.**

## 2. Roles

The theorem being proved is **not a graph node**. Its statement goes in the `theorem` record.
Every graph node has **exactly one** of these eight roles:

| Role (JSON value) | Use it for |
|---|---|
| `premise` | An established fact or background requirement the proof uses: an axiom, a definition, an imported theorem or lemma, a background fact, or one of the theorem's own conditions. It is never discharged. |
| `assumption` | A temporary assumption, such as the one made for a proof by contradiction or the inductive assumption in a proof by induction. It has a recorded scope and is discharged. |
| `construction` | An object explicitly constructed or introduced in the proof. |
| `assertion` | A claim that follows from earlier steps, including algebraic and computational steps. |
| `inference` | A step whose main job is a rule of reasoning rather than a calculation: discharging an assumption, combining cases, or generalizing from an arbitrary object. |
| `algorithm_capsule` | An embedded procedure: a self-contained procedural substructure with its own inputs and outputs, not merely a sequence of construction steps. |
| `contradiction` | The point where a contradiction is reached. |
| `conclusion` | The final conclusion that establishes the theorem. |

**Premise subtypes.** Give each premise a `premise_subtype` where it is clear: `axiom`,
`definition`, `imported_theorem`, `imported_lemma`, `background_fact` or `theorem_condition`. Use it
only on premise nodes.

- **The theorem's own conditions (for example, "the group G is abelian", "f is continuous") are premise
  nodes with premise_subtype theorem_condition, grouped as the statement groups them.**

- **Exercises and lemmas cited from elsewhere are imported_lemma; named theorems, and numbered propositions or theorems cited from elsewhere (for example "by Proposition 4.2"), are imported_theorem. If the source gives only the reference, state the result as the step uses it and say so in the node's notes.**
- **Every definition a step relies on gets a premise node (premise_subtype definition), even when the source does not state the definition. A step relies on a definition when it moves between a claim and its defining conditions, in either direction (for example, from "the matrix M is symmetric" to "M equals its transpose", or back); mere use of a defined term does not create a premise. Test: if the step would not follow without unpacking or packing the defined term, it relies on the definition. Other background facts get a premise node only if the source states them as facts or cites them; a fact that appears only inside a displayed step stays in that step; record all others in notes, never as premise nodes.**
- **A cited result used more than once is one node, with an edge to every step that uses it,
  even where the source does not re-cite it; note the uncited uses.**

**When a step could take two roles,** choose the one that captures its main job in the proof:

- A step that constructs an object and states a property of it is a `construction` if the
  proof needs the object to exist, and an `assertion` if the proof needs the property.
- A step that draws the final inference establishing the theorem is the `conclusion`, not an
  `inference`.
- **Objects the proof introduces as given or arbitrary ("let a and b be the given integers", "pick any element s of S") are construction nodes. A supposition made to prove a claim about every such object ("let u and v be roots of the polynomial", "suppose n is odd") is an assumption; an inference node that states the general claim discharges it.**
- Record each such choice in that node's `notes`.

## 3. Edges

- An edge `{"from": "A", "to": "B"}` means **B depends on, follows from, or uses A**.
- Leave `dependency_type` out (it defaults to `"AND"`). Use `"OR"` only when a step genuinely
  needs just one of several alternatives, and say why in the edge's `notes`.
- **No cycles.** If A leads to B, B must not lead back to A. The only exception is inside an
  algorithm capsule (section 4).
- **When a step re-chooses objects (for example, "choose the smallest such n instead"), a later step has a direct edge from the re-choice node only if the step itself uses the re-chosen objects; otherwise its dependence may be transitive.**

## 4. Algorithm capsules

- Mark a capsule only where the source's argument contains a **self-contained procedure with
  its own inputs and outputs**, not merely a sequence of construction steps.
- **How to record it:**
  - The procedure's steps are ordinary nodes, each carrying the same `capsule_id`. Each step
    takes whatever role fits; a one-step procedure is a single `algorithm_capsule` node.
  - Add a capsule record listing those nodes (`member_node_ids`) and the procedure's `inputs`
    and `outputs`.
  - Loops or repetition inside the procedure stay among its member nodes. These are the only
    place a cycle may appear.
- If the proof contains no such procedure, leave `capsules` empty. That is a normal outcome.

## 5. Assumptions, contradiction and induction

For **every** `assumption` node, add a record to `assumptions` with:

- `assumption_node_id`;
- `scope_node_ids`: every node derived while the assumption is in force;
- `discharged_by_node_id`: the step that ends the assumption. It lies **outside** the scope.

No node outside the scope may depend on the assumption except through the discharging node.

**An `assumption` node has no incoming edges: it is supposed, not derived. If the assumption mentions
objects introduced earlier, or a definition is needed to restate it, draw those edges into the first
step that uses the assumption, not into the assumption itself.**

**Proof by contradiction:**

- The assumption made for contradiction is an `assumption` node.
- Its scope includes every node derived under it, including the `contradiction` node.
- It is discharged at the step that concludes from the contradiction, typically an
  `inference` such as "so the assumption is false".
- **When the assumption is exactly the negation of the theorem, the conclusion node discharges it directly; do not add a separate inference node.** **The discharging node always has a direct edge from the assumption it discharges.**
- If the source stops at the contradiction without stating the discharging step, add the step
  your graph needs (by the rule above, usually the `conclusion`), and record in `notes` that
  you supplied it.

**Proof by induction:**

- The base case and the inductive step are separate parts of the graph.
- The inductive assumption P(n) is an `assumption` node. Its scope is the inductive step.
- It is discharged by the node that concludes "P(n) implies P(n+1) for every n" (or the
  strong or structural analogue).
- The induction principle is a `premise` (usually `axiom` or `imported_theorem`).
- The `conclusion` depends on the base case, the discharging node and the induction-principle
  premise.
- Do **not** draw an edge from the inductive step back to the inductive assumption.
- **A step the source gives as "applying this repeatedly", or as "by induction" with no base case or inductive step, is one assertion node; record in its notes that it is an implicit induction.**

**Proof by cases:**

- **The step that states the cases ("either n is even or n is odd") is an assertion node.**
- **Each case (for example "suppose n is even") is an assumption node. Its scope is every node derived in that case, including any assumption made inside the case and that assumption's scope.**
- **The step that combines the cases discharges every case assumption: an inference, or the conclusion when the conclusion itself combines them. It has a direct edge from each case assumption, from each case's result and from the step that states the cases.**

## 6. Level of detail

- **One node per inference, even within one sentence; a chain of equalities or inequalities displayed as one expression, or joined in one sentence by "so", "hence" or "and therefore", counts as one inference; steps in separate sentences are separate nodes.** Do not split a step the source gives as one, and do not merge steps it gives
  separately.
- **A sentence that only repeats a fact from an earlier step, or only announces what will be shown ("I say that ..."), is not a node; steps that use the fact get an edge from the step that first gave it.**
- A result the source cites without proving it (for example "as shown earlier" or "by Exercise
  1") is a single `premise` node. Do not expand its proof.
- Where the level of a step is unclear, choose, and record the choice in `notes`.

## 7. Output format

Produce **one JSON object**, a bundle, in exactly this shape. The field names and allowed values
are fixed.

**Ids.** **Every id (theorem, argument, encoding, scope, node and capsule) uses ASCII characters
only: it starts with an ASCII letter or digit and continues with ASCII letters, digits, '.', '_'
or '-'.**

**What you fill and what you leave empty.** **Leave the encoder fields, the date, the pages, the URL, the public-domain status, the text policy and the blind field empty; the operator fills them in after the run, setting blind after reading your exposure declaration.**

- Use `""` for empty text, and `null` for the empty public-domain status and the empty `blind`
  field.
- Copy the citation and edition exactly as the operator gives them.

**Records:**

- **`theorems`** (one record):
  - `theorem_id`: as given by the operator, or a short id you choose;
  - `statement`: the exact statement proved, in your words;
  - `domain`: mathematical area;
  - `background_assumptions`: an optional list;
  - `notes`.
- **`arguments`** (one record):
  - `argument_id`, `theorem_id`;
  - `variant_id`: `null`;
  - `method`: one line;
  - `source`:
    - `citation` and `edition`, as given by the operator;
    - `pages`: `""`; `public_domain`: `null`; `url`: `""`;
  - `text_policy`: `""`;
  - `notes`.
- **`encodings`** (one record):
  - `encoding_id`, `argument_id`;
  - `provenance`: `"new"`;
  - `status`: `"encoded"`;
  - `blind`: `null` (the operator sets it after reading your answer to question 1 in section 9);
  - `encoder`: all four fields `""`;
  - `pi_informed_review` and `blinded_independent_review`: both `null`;
  - `notes`: your global judgment calls;
  - `graph` (below).
- **`scopes`**: **Record exactly one scope, targeting the node the operator names: the conclusion, or a designated lemma when the operator requests a lemma-only scope.** **The operator always names the scope target; if none is named, the default is the conclusion.** It has:
  - `scope_id`, `encoding_id`;
  - `target_node_id`;
  - `target_kind`: `"conclusion"` or `"designated_lemma"`;
  - `description`.

**`graph`:**

- **`nodes`:** each has `id`, `role` (one of the eight values in section 2), `label` (a few
  words), `statement` (a short paraphrase), and optionally `premise_subtype`, `capsule_id` and
  `notes`.
- **`edges`:** each has `from` and `to`, and optionally `dependency_type` and `notes`.
- **`capsules`:** each has `capsule_id`, `member_node_ids`, `inputs` and `outputs`, and
  optionally `description`.
- **`assumptions`:** each has `assumption_node_id`, `scope_node_ids` and `discharged_by_node_id`.

**All field names, by record.** These are the only field names to use:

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

**Template.** It shows one node of each role, in a made-up proof by contradiction. The
assumption is exactly the negation of the theorem, so the conclusion discharges it. Replace
every value marked `EXAMPLE`, keep the structure, leave the operator's fields empty, and delete
roles your proof does not use.

```json
{
  "atlas_schema_version": "0.1.0",
  "record_type": "bundle",
  "theorems": [
    {
      "theorem_id": "EXAMPLE-theorem",
      "statement": "EXAMPLE: the exact statement proved, in your words.",
      "domain": "EXAMPLE: number theory",
      "background_assumptions": ["EXAMPLE: classical logic"],
      "notes": ""
    }
  ],
  "arguments": [
    {
      "argument_id": "EXAMPLE-theorem.EXAMPLE-method",
      "theorem_id": "EXAMPLE-theorem",
      "variant_id": null,
      "method": "EXAMPLE: proof by contradiction",
      "source": {
        "citation": "EXAMPLE: copied from the operator",
        "edition": "EXAMPLE: copied from the operator",
        "pages": "",
        "public_domain": null,
        "url": ""
      },
      "text_policy": "",
      "notes": ""
    }
  ],
  "encodings": [
    {
      "encoding_id": "EXAMPLE-theorem.EXAMPLE-method.enc1",
      "argument_id": "EXAMPLE-theorem.EXAMPLE-method",
      "provenance": "new",
      "encoder": {
        "model_family": "",
        "model": "",
        "prompt_version": "",
        "date": ""
      },
      "blind": null,
      "status": "encoded",
      "pi_informed_review": null,
      "blinded_independent_review": null,
      "notes": "EXAMPLE: global judgment calls.",
      "graph": {
        "nodes": [
          {"id": "n1", "role": "premise", "premise_subtype": "definition", "label": "EXAMPLE definition", "statement": "EXAMPLE: a definition the proof uses."},
          {"id": "n2", "role": "assumption", "label": "EXAMPLE assume the opposite", "statement": "EXAMPLE: suppose, for contradiction, that the theorem fails."},
          {"id": "n3", "role": "construction", "label": "EXAMPLE object", "statement": "EXAMPLE: an object introduced under the assumption."},
          {"id": "n4", "role": "algorithm_capsule", "capsule_id": "c1", "label": "EXAMPLE procedure", "statement": "EXAMPLE: a self-contained procedure applied to the object."},
          {"id": "n5", "role": "inference", "label": "EXAMPLE apply the definition", "statement": "EXAMPLE: apply the definition to the procedure's output."},
          {"id": "n6", "role": "assertion", "label": "EXAMPLE property", "statement": "EXAMPLE: the output has a certain property."},
          {"id": "n7", "role": "contradiction", "label": "EXAMPLE contradiction", "statement": "EXAMPLE: the property conflicts with the assumption."},
          {"id": "n8", "role": "conclusion", "label": "EXAMPLE theorem", "statement": "EXAMPLE: so the assumption is false, and the theorem holds."}
        ],
        "edges": [
          {"from": "n2", "to": "n3"},
          {"from": "n3", "to": "n4"},
          {"from": "n4", "to": "n5"},
          {"from": "n1", "to": "n5"},
          {"from": "n5", "to": "n6"},
          {"from": "n6", "to": "n7"},
          {"from": "n2", "to": "n7"},
          {"from": "n7", "to": "n8"},
          {"from": "n2", "to": "n8"}
        ],
        "capsules": [
          {"capsule_id": "c1", "member_node_ids": ["n4"], "inputs": ["n3"], "outputs": ["n5"], "description": "EXAMPLE: what the procedure does."}
        ],
        "assumptions": [
          {"assumption_node_id": "n2", "scope_node_ids": ["n3", "n4", "n5", "n6", "n7"], "discharged_by_node_id": "n8"}
        ]
      }
    }
  ],
  "scopes": [
    {
      "scope_id": "EXAMPLE-theorem.EXAMPLE-method.enc1.main",
      "encoding_id": "EXAMPLE-theorem.EXAMPLE-method.enc1",
      "target_node_id": "n8",
      "target_kind": "conclusion",
      "description": "EXAMPLE: the whole proof, up to its conclusion."
    }
  ]
}
```

## 8. Check before you finish

- Every edge points from a node that exists to a node that exists, and there are no cycles
  outside a capsule.
- Every `assumption` node has exactly one record in `assumptions`. Its discharging node is
  outside its scope and has a direct edge from it.
- No node outside an assumption's scope uses that assumption except through its discharging
  node.
- **No edge points into an `assumption` node.**
- Exactly one node is the `conclusion`.
- There is exactly one scope. It targets the node the operator named: the `conclusion`, or the
  designated lemma if the operator asked for a lemma-only scope. If the operator named none,
  it targets the `conclusion`.
- Every definition a step relies on has a `premise` node with `premise_subtype` `definition`.
- `premise_subtype` appears only on `premise` nodes.
- Every node in a capsule carries its `capsule_id` and is listed in that capsule's
  `member_node_ids`.
- Every id follows the id rule in section 7.
- The operator's fields are left empty: the encoder fields, pages, URL, public-domain status,
  text policy and `blind`.

## 9. At the end

After the JSON, answer in plain text:

1. **Did you see any material from this project beyond this packet and the source text?** Say
   yes or no, and if yes, what.
2. **List every lookup you made** (searches, pages, files), or write "none".
3. **Which instructions in this packet were unclear?**
