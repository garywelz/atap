<!--
DRY RUN: NOT ATLAS DATA. Never profile this as atlas data (see ../README.md and ./README.md).

Session record:
- Date: 2026-12-02. Operator: Gary.
- Session: Claude, incognito chat.
- Proof: Hammack, Book of Proof, Edition 3.4, §6.1, proposition that √2 is irrational. Supplied as
  PDF-extracted text, which renders √ as "p".
- Packet: ENCODER_PACKET.md version 0.1.0 (atap PR #13 branch), attached as a document.

Exposure notes (the run is not clean, so it is a rehearsal only):
- The chat was NOT fresh. An earlier exchange in it showed the packet's GitHub URL, which names
  the repository and branch.
- The account's personal preferences were visible to the encoder. They contain no ATAP content.
- The encoder reports that it opened none of these and made no lookups.

Provenance of the text below:
- It is the encoder's full response, as pasted by Gary on 2026-12-02 (the JSON, its section 8
  self-check, and its three closing answers), saved without edits below the separator line.
- Gary also pasted the JSON alone. Parsed, it is identical to the JSON in this response (checked
  2026-12-02), so it is not saved separately.
-->

----- RAW ENCODER OUTPUT (unedited) -----

```json
{
  "atlas_schema_version": "0.1.0",
  "record_type": "bundle",
  "theorems": [
    {
      "theorem_id": "sqrt2-irrational",
      "statement": "The square root of 2 cannot be written as a ratio of two integers, i.e., it is an irrational number.",
      "domain": "number theory",
      "background_assumptions": [
        "classical logic (proof by contradiction is valid)",
        "basic arithmetic of the integers and of fractions"
      ],
      "notes": "The source text arrived via PDF extraction and renders the square root sign as 'p' followed by 2; I read every occurrence of 'p 2' as the square root of 2."
    }
  ],
  "arguments": [
    {
      "argument_id": "sqrt2-irrational.contradiction-parity",
      "theorem_id": "sqrt2-irrational",
      "variant_id": null,
      "method": "Proof by contradiction: write the square root of 2 as a fully reduced fraction a/b and show that b must be both even and odd.",
      "source": {
        "citation": "Hammack, Book of Proof",
        "edition": "Edition 3.4",
        "pages": "Not supplied by the operator; the source text labels its equations 6.1 and 6.2 and cites Exercise 1 on page 136."
      },
      "text_policy": "citation-only",
      "notes": "public_domain is set to false: the operator describes the book as a free PDF, but free to download does not mean public domain. No URL was given, so url is left out."
    }
  ],
  "encodings": [
    {
      "encoding_id": "sqrt2-irrational.contradiction-parity.enc1",
      "argument_id": "sqrt2-irrational.contradiction-parity",
      "provenance": "new",
      "encoder": {
        "model_family": "Claude",
        "model": "Claude Opus 5.5",
        "prompt_version": "ENCODER_PACKET 0.1.0",
        "date": "2026-12-02"
      },
      "blind": true,
      "status": "encoded",
      "pi_informed_review": null,
      "blinded_independent_review": null,
      "notes": "Global judgment calls: (1) The source stops at the contradiction, so I supplied the discharging inference n_i1 (section 5). Because the assumption is exactly the negation of the theorem, n_i1 and the conclusion n_c1 say nearly the same thing; I kept both to follow the template's pattern. (2) The source uses two parity facts without stating them: an integer that is not even is odd, and no integer is both even and odd. I did not add premise nodes for these, because the source never states them as steps; they are recorded in the notes of n_s8 and n_x1 instead. (3) Exercise 1 is cited once but used twice (for a, explicitly; for b, implicitly in 'so b is even also'). It is one premise node with two outgoing edges. (4) No algorithm capsule: the parenthetical about reducing a fraction by cancelling factors of 2 justifies a property and is not a procedure the proof runs, so it is folded into premise n_p2.",
      "graph": {
        "nodes": [
          {"id": "n_p1", "role": "premise", "premise_subtype": "definition", "label": "Definition of rational", "statement": "A real number is rational when it equals a/b for some integers a and b, with b nonzero."},
          {"id": "n_p2", "role": "premise", "premise_subtype": "background_fact", "label": "Fractions reduce to lowest terms", "statement": "Any fraction of integers can be fully reduced; a fully reduced fraction cannot have both numerator and denominator even, since a common factor of 2 could otherwise be cancelled.", "notes": "The source's parenthetical justification is included here rather than given a node of its own."},
          {"id": "n_p3", "role": "premise", "premise_subtype": "definition", "label": "Definition of even", "statement": "An integer n is even exactly when n = 2k for some integer k."},
          {"id": "n_p4", "role": "premise", "premise_subtype": "imported_lemma", "label": "Square even implies even (Exercise 1)", "statement": "For any integer x, if x squared is even then x is even (proved earlier in the book, Exercise 1, p. 136).", "notes": "The source cites this without proving it, so it is a single premise. I chose imported_lemma rather than imported_theorem because it is a textbook exercise."},
          {"id": "n_a1", "role": "assumption", "label": "Assume root 2 not irrational", "statement": "For contradiction, suppose the square root of 2 is not irrational."},
          {"id": "n_s1", "role": "assertion", "label": "Root 2 is rational", "statement": "Then the square root of 2 is rational."},
          {"id": "n_s2", "role": "construction", "label": "Integers a, b (Eq. 6.1)", "statement": "There are integers a and b with the square root of 2 equal to a/b."},
          {"id": "n_s3", "role": "assertion", "label": "a, b not both even", "statement": "Take a/b fully reduced, so a and b are not both even.", "notes": "'Let this fraction be fully reduced' could be read as a construction (choosing a new representative). I chose assertion because later steps need the property 'not both even', not the existence of a new object."},
          {"id": "n_s4", "role": "assertion", "label": "Square both sides", "statement": "Squaring Equation 6.1 gives 2 = a^2 / b^2.", "notes": "Here a and b denote the reduced pair from n_s3. I drew the edge from n_s2 only, because this step uses the equation, not the 'not both even' property."},
          {"id": "n_s5", "role": "assertion", "label": "a^2 = 2b^2 (Eq. 6.2)", "statement": "Clearing the denominator gives a^2 = 2b^2."},
          {"id": "n_s6", "role": "assertion", "label": "a^2 is even", "statement": "Since a^2 is twice an integer, a^2 is even."},
          {"id": "n_s7", "role": "assertion", "label": "a is even", "statement": "By Exercise 1, a is even."},
          {"id": "n_s8", "role": "assertion", "label": "b is odd", "statement": "Since a is even and a, b are not both even, b is odd.", "notes": "This uses the unstated fact that an integer that is not even is odd; see the encoding notes."},
          {"id": "n_s9", "role": "construction", "label": "Integer c with a = 2c", "statement": "Because a is even, there is an integer c with a = 2c."},
          {"id": "n_s10", "role": "assertion", "label": "b^2 = 2c^2", "statement": "Substituting a = 2c into Equation 6.2 gives 4c^2 = 2b^2, hence b^2 = 2c^2.", "notes": "The source gives the chain (2c)^2 = 2b^2, then 4c^2 = 2b^2, then b^2 = 2c^2 in one sentence. I kept it as one node."},
          {"id": "n_s11", "role": "assertion", "label": "b^2 is even", "statement": "Since b^2 is twice an integer, b^2 is even."},
          {"id": "n_s12", "role": "assertion", "label": "b is even", "statement": "Hence b is even as well.", "notes": "The source does not repeat the citation, but this step uses Exercise 1 again, so there is an edge from n_p4."},
          {"id": "n_x1", "role": "contradiction", "label": "b both even and odd", "statement": "b would be both even and odd, which is impossible.", "notes": "This relies on the unstated fact that no integer is both even and odd; see the encoding notes."},
          {"id": "n_i1", "role": "inference", "label": "Discharge assumption", "statement": "So the assumption that the square root of 2 is not irrational is false.", "notes": "Supplied by the encoder. The source stops at the contradiction and does not state this step."},
          {"id": "n_c1", "role": "conclusion", "label": "Root 2 is irrational", "statement": "Therefore the square root of 2 is irrational."}
        ],
        "edges": [
          {"from": "n_a1", "to": "n_s1"},
          {"from": "n_s1", "to": "n_s2"},
          {"from": "n_p1", "to": "n_s2"},
          {"from": "n_s2", "to": "n_s3"},
          {"from": "n_p2", "to": "n_s3"},
          {"from": "n_s2", "to": "n_s4"},
          {"from": "n_s4", "to": "n_s5"},
          {"from": "n_s5", "to": "n_s6"},
          {"from": "n_p3", "to": "n_s6"},
          {"from": "n_s6", "to": "n_s7"},
          {"from": "n_p4", "to": "n_s7"},
          {"from": "n_s7", "to": "n_s8"},
          {"from": "n_s3", "to": "n_s8"},
          {"from": "n_s7", "to": "n_s9"},
          {"from": "n_p3", "to": "n_s9"},
          {"from": "n_s9", "to": "n_s10"},
          {"from": "n_s5", "to": "n_s10"},
          {"from": "n_s10", "to": "n_s11"},
          {"from": "n_p3", "to": "n_s11"},
          {"from": "n_s11", "to": "n_s12"},
          {"from": "n_p4", "to": "n_s12"},
          {"from": "n_s12", "to": "n_x1"},
          {"from": "n_s8", "to": "n_x1"},
          {"from": "n_x1", "to": "n_i1"},
          {"from": "n_a1", "to": "n_i1"},
          {"from": "n_i1", "to": "n_c1"}
        ],
        "capsules": [],
        "assumptions": [
          {
            "assumption_node_id": "n_a1",
            "scope_node_ids": ["n_s1", "n_s2", "n_s3", "n_s4", "n_s5", "n_s6", "n_s7", "n_s8", "n_s9", "n_s10", "n_s11", "n_s12", "n_x1"],
            "discharged_by_node_id": "n_i1"
          }
        ]
      }
    }
  ],
  "scopes": [
    {
      "scope_id": "sqrt2-irrational.contradiction-parity.enc1.main",
      "encoding_id": "sqrt2-irrational.contradiction-parity.enc1",
      "target_node_id": "n_c1",
      "target_kind": "conclusion",
      "description": "The whole proof, from the assumption for contradiction to the conclusion that the square root of 2 is irrational."
    }
  ]
}
```

I ran the section 8 checks before finishing:
- All edges point between existing nodes, and the graph has no cycles.
- There is one assumption record. Its discharging node n_i1 is outside the scope and depends on n_a1.
- Nothing outside the scope uses n_a1 except n_i1.
- There is exactly one conclusion node, and a scope targets it.
- `premise_subtype` appears only on premise nodes.
- There are no capsules.

**1. Did you see any material from this project beyond this packet and the source text?**
Yes, though nothing that bears on the encoding:
- This chat is not fresh. It contains an earlier exchange in which the packet slot was an unfilled placeholder, and I replied.
- That placeholder showed the packet's GitHub URL, which includes the repository and branch names.
- My context also contained your profile preferences, which list your Hugging Face spaces.

I opened none of these, and saw no other proofs or encodings.

**2. Lookups:** none.

**3. Unclear instructions:**
- **Inference vs. conclusion.** When the assumption is exactly the negation of the theorem, the discharging inference and the conclusion state the same thing. The packet doesn't say whether to keep both nodes or let the conclusion discharge the assumption.
- **Unstated background facts.** Section 6 says to encode at the source's level of detail, but the proof silently uses "not even means odd" and "nothing is both even and odd." The packet doesn't say whether facts like these get premise nodes or only notes.
- **A cited result used twice.** Exercise 1 is cited once and used again without a citation. The packet doesn't confirm that one node with two outgoing edges is right, or whether an edge is needed when the source doesn't cite the result.
- **Chained equalities.** It is unclear whether "X, so Y, and hence Z" in one sentence is one step or three.
- **Re-chosen variables.** "Let this fraction be fully reduced" swaps in a new a and b. The packet doesn't say whether later steps should depend on that node.
- **`public_domain`.** The packet doesn't say how to handle sources that are free but copyrighted. It also doesn't say what to do when the operator supplies no pages or URL.
- **`encoder` field.** The packet says the operator completes the other fields, but the template shows `prompt_version` and `date` filled in. I filled them; who owns these fields should be stated.
- **Exercises.** There is no guidance on choosing between `imported_lemma` and `imported_theorem` for a textbook exercise.
- **Empty notes.** It is unclear whether nodes with no judgment call should carry `"notes": ""` or omit the field. I omitted it.
- **Packet delivery.** In your message the "(1) ENCODER PACKET:" slot was empty, and the packet arrived as an attached document instead. A run that is strict about "use only this message" could stop there.
- **Extraction artifacts.** The PDF text renders √2 as "p 2." A line in the packet telling the encoder to repair and note such artifacts would help.
