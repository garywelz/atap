<!--
DRY RUN: NOT ATLAS DATA. Never profile this as atlas data (see ../README.md and ./README.md).

Session record:
- Date: 2026-12-02. Operator: Gary.
- Session: ChatGPT temporary chat.
- Proof: Hammack, Book of Proof, Edition 3.4, §6.1, proposition that √2 is irrational.
- Packet: ENCODER_PACKET.md version 0.2.0, attached.

Exposure notes (the run is NOT blind, so it is a rehearsal only):
- The session was exposed to prior project context. The encoder reports prior conversation
  context about the project, including discussions of graph reduction, assumption discharge
  and the pilot inventory. The exposure mechanism is unverified: Gary used a temporary chat,
  and whether it was personalized was not checked. (OpenAI's temporary chats are
  non-personalized by default but can be personalized.)
- The encoder set "blind": true because packet 0.2.0 required it, not as a certification of
  blindness. It says so in its answer to question 1. Packet 0.3.0 has the encoder leave
  `blind` empty for the operator to set.

Provenance of the text below:
- It is the encoder's full response, as pasted by Gary on 2026-12-02 (the JSON and the
  post-encoding questionnaire), saved without edits below the separator line.
- Gary also pasted the JSON alone. Parsed, it is identical to the JSON in this response
  (checked 2026-12-02), so it is not saved separately.
-->

----- RAW ENCODER OUTPUT (unedited) -----

```
{
  "atlas_schema_version": "0.1.0",
  "record_type": "bundle",
  "theorems": [
    {
      "theorem_id": "sqrt2-irrational",
      "statement": "The square root of 2 is not a rational number.",
      "domain": "number theory",
      "background_assumptions": [
        "Classical logic",
        "Elementary integer arithmetic",
        "Elementary algebra",
        "Parity of integers"
      ],
      "notes": ""
    }
  ],
  "arguments": [
    {
      "argument_id": "sqrt2-irrational.contradiction",
      "theorem_id": "sqrt2-irrational",
      "variant_id": null,
      "method": "Proof by contradiction using a reduced rational representation and parity.",
      "source": {
        "citation": "Hammack, Book of Proof, Edition 3.4, Section 6.1",
        "edition": "3.4",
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
      "encoding_id": "sqrt2-irrational.contradiction.enc1",
      "argument_id": "sqrt2-irrational.contradiction",
      "provenance": "new",
      "status": "encoded",
      "blind": true,
      "encoder": {
        "model_family": "",
        "model": "",
        "prompt_version": "",
        "date": ""
      },
      "pi_informed_review": null,
      "blinded_independent_review": null,
      "notes": "Repaired every occurrence of the extraction artifact consisting of a stray p followed by 2 to mean the square root of 2. Reconstructed vertically separated numerators and denominators as fractions. Reconstructed displaced exponent 2 characters as squared expressions. Normalized line breaks within mathematical expressions. Treated unstated definitions of rationality, evenness and oddness, the existence of reduced fractional representations, the mutual exclusivity of even and odd parity, and elementary algebraic rules as implicit background rather than separate premise nodes. Represented the explicit explanation of why a reduced fraction cannot have two even terms within the corresponding assertion rather than as a separate hypothetical argument. Treated the reduced representation as a re-choice of the initially introduced integers. All subsequent uses of those integers depend directly or transitively on that re-choice. Preserved the source's sentence-level algebraic chains as single nodes. No algorithm capsule is present: reducing a fraction is requested, but no self-contained reduction procedure is specified. No designated lemma was requested, so the measurement scope targets the conclusion. The source ends at the contradiction; the final conclusion has been supplied to discharge the initial assumption.",
      "graph": {
        "nodes": [
          {
            "id": "n1",
            "role": "assumption",
            "label": "Assume rationality",
            "statement": "Suppose that the square root of 2 is rational.",
            "notes": "Combined the initial negation of irrationality and its immediate restatement as rationality into the assumption node. They express the same temporary hypothesis."
          },
          {
            "id": "n2",
            "role": "construction",
            "label": "Rational representation",
            "statement": "Introduce integers a and b such that sqrt(2) = a/b, with b nonzero.",
            "notes": "Classified this as a construction because the subsequent argument requires the integer representatives. The nonzero denominator is implicit in the fractional notation."
          },
          {
            "id": "n3",
            "role": "construction",
            "label": "Choose reduced fraction",
            "statement": "Choose the representation a/b in fully reduced form.",
            "notes": "Treated reduction as a re-choice of the representatives introduced in n2, rather than as an algorithm or merely an assertion about the original representatives."
          },
          {
            "id": "n4",
            "role": "assertion",
            "label": "Exclude simultaneous evenness",
            "statement": "The chosen integers a and b cannot both be even, since a common factor of 2 would permit further cancellation.",
            "notes": "Separated the parity property from the construction of the reduced representation because the property is used independently later. Included the source's parenthetical justification within this node."
          },
          {
            "id": "n5",
            "role": "assertion",
            "label": "Square the representation",
            "statement": "Squaring sqrt(2) = a/b and clearing the denominator yields a^2 = 2b^2.",
            "notes": "Kept squaring and clearing the denominator together because the source presents them as one algebraic chain."
          },
          {
            "id": "n6",
            "role": "assertion",
            "label": "Square of a is even",
            "statement": "The integer a^2 is divisible by 2."
          },
          {
            "id": "n7",
            "role": "premise",
            "premise_subtype": "imported_lemma",
            "label": "Even square implies even integer",
            "statement": "An integer whose square is even must itself be even.",
            "notes": "The source explicitly cites Exercise 1 on page 136. The lemma is also used for b without a second explicit citation."
          },
          {
            "id": "n8",
            "role": "assertion",
            "label": "a is even",
            "statement": "The integer a is even."
          },
          {
            "id": "n9",
            "role": "assertion",
            "label": "b is odd",
            "statement": "Since a is even and the reduced representatives cannot both be even, b must be odd."
          },
          {
            "id": "n10",
            "role": "construction",
            "label": "Introduce integer c",
            "statement": "Choose an integer c satisfying a = 2c.",
            "notes": "Classified this as a construction because the subsequent substitution requires the existence of c. The definition of evenness is implicit background."
          },
          {
            "id": "n11",
            "role": "assertion",
            "label": "Substitute and simplify",
            "statement": "Substituting a = 2c into a^2 = 2b^2 and simplifying gives b^2 = 2c^2.",
            "notes": "Kept the substitution and subsequent equalities in one node, following the source's presentation of them as a single algebraic chain."
          },
          {
            "id": "n12",
            "role": "assertion",
            "label": "Square of b is even",
            "statement": "The integer b^2 is divisible by 2."
          },
          {
            "id": "n13",
            "role": "assertion",
            "label": "b is even",
            "statement": "The integer b is even.",
            "notes": "Uses the imported lemma n7 again, although the source does not explicitly repeat its citation. Separated this assertion from n12 because the source makes two logically distinct parity claims."
          },
          {
            "id": "n14",
            "role": "contradiction",
            "label": "Conflicting parity of b",
            "statement": "The same integer b has been shown to be both odd and even.",
            "notes": "The source's reminder of the previously established oddness of b is represented by a dependency on n9, not by a duplicate assertion node."
          },
          {
            "id": "n15",
            "role": "conclusion",
            "label": "Irrationality established",
            "statement": "The rationality assumption is untenable; therefore sqrt(2) is irrational.",
            "notes": "Supplied the implicit final inference because the source stops at the contradiction. This conclusion directly discharges n1, which is the negation of the theorem."
          }
        ],
        "edges": [
          {
            "from": "n1",
            "to": "n2"
          },
          {
            "from": "n2",
            "to": "n3"
          },
          {
            "from": "n3",
            "to": "n4"
          },
          {
            "from": "n3",
            "to": "n5"
          },
          {
            "from": "n5",
            "to": "n6"
          },
          {
            "from": "n6",
            "to": "n8"
          },
          {
            "from": "n7",
            "to": "n8"
          },
          {
            "from": "n4",
            "to": "n9"
          },
          {
            "from": "n8",
            "to": "n9"
          },
          {
            "from": "n8",
            "to": "n10"
          },
          {
            "from": "n5",
            "to": "n11"
          },
          {
            "from": "n10",
            "to": "n11"
          },
          {
            "from": "n11",
            "to": "n12"
          },
          {
            "from": "n12",
            "to": "n13"
          },
          {
            "from": "n7",
            "to": "n13"
          },
          {
            "from": "n9",
            "to": "n14"
          },
          {
            "from": "n13",
            "to": "n14"
          },
          {
            "from": "n14",
            "to": "n15"
          }
        ],
        "capsules": [],
        "assumptions": [
          {
            "assumption_node_id": "n1",
            "scope_node_ids": [
              "n2",
              "n3",
              "n4",
              "n5",
              "n6",
              "n8",
              "n9",
              "n10",
              "n11",
              "n12",
              "n13",
              "n14"
            ],
            "discharged_by_node_id": "n15"
          }
        ]
      }
    }
  ],
  "scopes": [
    {
      "scope_id": "sqrt2-irrational.contradiction.enc1.main",
      "encoding_id": "sqrt2-irrational.contradiction.enc1",
      "target_node_id": "n15",
      "target_kind": "conclusion",
      "description": "The complete dependency graph establishing the irrationality of the square root of 2."
    }
  ]
}
```

## **Post-encoding questionnaire**

**1. Did you see any material from this project beyond this packet and the source text?**

Yes. Prior conversation context concerning the mathematical dependency-graph research project was available in this session, including discussions of graph reduction, assumption discharge, and the proposed pilot inventory. I did not consult those materials to construct this encoding. Nevertheless, this session cannot qualify as a strictly blind encoding environment. The `blind` field was set to `true` as expressly required by the packet, rather than as a certification of actual blindness. The operator should treat this output as a rehearsal only.

**2. List every lookup you made (searches, pages, files), or write "none".**

None. The encoder packet was supplied as an attachment whose contents were automatically presented in the conversation. No additional files, web searches, external sources, or previous encodings were retrieved.

**3. Which instructions in this packet were unclear?**

The packet was sufficiently clear to complete the encoding. However, the following points could benefit from clarification before formal data collection:

- **Direct versus transitive dependencies after re-choice.** Section 3 could mean that every subsequent use of re-chosen objects requires a direct edge from the re-choice node. I interpreted transitive dependence as sufficient. This distinction could materially affect graph measurements.
- **Sentence boundaries versus inference boundaries.** Section 6 specifies one node per inference and prohibits splitting steps presented together. The source sometimes expresses two logically distinct inferences within one sentence, particularly when establishing that the square of b is even and consequently that b is even. I separated those claims but retained algebraic equality chains as single nodes.
- **Assumption discharge edges.** The checklist says that the discharging node depends on the assumption. The template illustrates indirect dependence through the contradiction. I followed the template and did not add a direct edge from the assumption to the conclusion.
- **Default measurement scope.** The packet requires the operator to name the target node, but no explicit target was supplied. I selected the conclusion.
- **Blindness metadata.** The packet mandates `blind: true` while also asking the encoder to disclose exposure to other project material. A procedure for handling actual or potential contamination would resolve this conflict.

All these decisions affecting the mathematical graph have been recorded in the encoding's notes or the relevant node notes.
