# W1′ test set: results

The seven counting cases and the §6d verdict come first. The eight non-counting cases, which
count for neither hypothesis, are reported case by case in the last section.

Pre-registration: `docs/preregistration/W1PRIME_PREREGISTRATION.md` (frozen at `92f6f6d`;
Amendments 1 to 3 in §10). Ledger: L-021 (the seven counting cases and the verdict) and L-022
(the eight non-counting cases).
Instruments: packet 0.4.0 (blob `caec2149…`) and pipeline 0.2.0; each profile in `profiles/`
records the blobs it used and the Python, NetworkX and jsonschema versions (§3a). Departures from
§§3–6, with when each was decided and what had been read by then, are in Amendment 1 (§10);
ledger entry L-021.

**Which encodings count.** §6c counts the first eligible (blind and valid) encoding per model
family. For G4 that is the first ChatGPT run, made signed out; a rerun made after it was
excluded does not count under §6c and is reported below as the series as conducted (Amendment 1,
item 1; Gary, 2026-12-27, after all results had been read).

## Case by case (primary result: with definition premises)

| Case | Cell | Claude encoding | ChatGPT encoding | Outcome | Without definitions (Claude / ChatGPT) | Single removals that flip the result |
|---|---|---|---|---|---|---|
| P2 | refutes, not diagonal | waist: n4 "first inner interval" (merged with n5, the iterated intervals), C=2, V=4 | waist: n7 "first selected interval", C=3, V=3 | agreed waist | waist (C=2) / waist (C=2) | none |
| P8 | refutes, not diagonal | no waist: no derived dominator of the target | no waist: no derived dominator of the target | agreed no waist | no / no | none |
| P9 | constructs, diagonal | waist: n7 "choose Diag_T", C=2, V=2 | waist: n4 "choose a capturing formula", C=2, V=2 | agreed waist | waist / waist | none |
| G1 | refutes, not diagonal | no waist: no derived dominator of the target | no waist: no derived dominator of the target | agreed no waist | no / no | none |
| G2 | refutes, not diagonal | waist: s1 "write e as a/b", C=2, V=4 | waist: n6 "positive integer representation", C=2, V=5 | agreed waist | no / no | the definition of rational, in both |
| G3 | constructs, diagonal | waist: c_wff (merged with c_gamma), C=3, V=2 | waist: f1 (merged with d1, n2), C=4, V=2 | agreed waist | waist (C=3) / waist (C=3) | none |
| G4 | constructs, diagonal | waist: n3 "auxiliary term l", C=2, V=2 | waist: n3 "auxiliary term l", C=2, V=2 (first run, signed out) | agreed waist | waist / waist | none |

Node ids are local to each encoding; agreement is on presence alone (§6d).

## Verdict (§6d), on the primary result

| Case | Cell | Outcome | Matches H-R | Matches H-D | Without definitions |
|---|---|---|---|---|---|
| P2 | refutes, not diagonal | agreed waist | yes | no | agreed waist (matches H-R) |
| P8 | refutes, not diagonal | agreed no waist | no | yes | agreed no waist (matches H-D) |
| G1 | refutes, not diagonal | agreed no waist | no | yes | agreed no waist (matches H-D) |
| G2 | refutes, not diagonal | agreed waist | yes | no | agreed no waist (matches H-D) |
| P9 | constructs, diagonal | agreed waist | no | yes | agreed waist (matches H-D) |
| G3 | constructs, diagonal | agreed waist | no | yes | agreed waist (matches H-D) |
| G4 | constructs, diagonal | agreed waist | no | yes | agreed waist (matches H-D) |

- **Splits:** none, so rule 2 does not apply.
- **Matches over the 7 agreed cases:** H-D 5 (P8, G1, P9, G3, G4), H-R 2 (P2, G2).
- **Rule 3:** the pattern is described as **favoring H-D**.
- **Rule 4:** with n = 7, no significance test is run or claimed. The column without definitions
  (H-D 6, H-R 1) is reported beside the verdict and does not vote.
- **Not independent observations:** P2, P8 and G1 are three proofs of the same theorem by
  related developers (§1), so the seven cases are not seven independent trials.
- **Conditional on P9's eligibility:** the verdict counts P9's ChatGPT encoding on the evidence
  recorded at the time (Amendment 1, item 3), which Gary judged sufficient. A reader who judges
  that evidence insufficient would treat P9 as missing and withhold the seven-case verdict under
  §6e; it would not count as a negative.

## The series as conducted (reported beside the verdict, never in its place)

During the runs the first G4 ChatGPT encoding was excluded and a rerun counted in its place
(Amendment 1, item 1). With the rerun:

- **G4 is a split.** Claude: waist at n3 "auxiliary term l", C=2, V=2. ChatGPT rerun: no waist;
  the only dominator, n4 "arbitrary g", has C=1, V=2. A sufficient structural reason in the rerun
  graph: a `theorem_condition` premise ("g is a lambda term") feeds n4, so n4 is a derived step
  with one input that every path to the conclusion passes through, and its direct edge to the
  conclusion lets every path bypass l. It is not necessarily the only difference between the
  graphs.
- **Totals:** H-D 4, H-R 2, one split; without definitions H-D 5, H-R 1. Also favoring H-D.

## Sensitivity and local results (§4; reported, never voting)

From each profile's `primary_sensitivity` and the exploratory local waist profile:

| Case | Transitive-reduction variant (Claude / ChatGPT) | Original W1 | Local waists (Claude; ChatGPT) |
|---|---|---|---|
| P2 | n4 / n7 | no dominator of t, both | n4; n7, n11 |
| P8 | none / none | no dominator of t, both | as_b_in, con_Ik; n1, n15 |
| P9 | n7 / n4 | Claude: no dominator of t; ChatGPT: ok | n7; n4 |
| G1 | none / none | no dominator of t, both | b_next_point, b_sequence; b5, b8 |
| G2 | s1 / n6 | no dominator of t, both | s1; n6 |
| G3 | c_wff / f1 | no dominator of t, both | c_wff; f1 |
| G4 | n3 / none (first run) | no dominator of t, both | n3; n3 |

P8 and G1 have no binding waist, but both encoders found local waists in each. In P8 the two
local waists of each encoding lie one in each independently proved lemma (the cover of the
countable set; the point b in the Heine–Borel argument), the pattern the pre-registration lists
as a known limit (branches that meet only at the target). In G1 both local waists of each
encoding lie inside the nested-ball construction of Baire's theorem, not one per branch. The G4
rerun has no transitive-reduction waist and a local waist at n4.

## Excluded run

- **P8, ChatGPT, personalized temporary chat** (`records/p8.chatgpt.personalized.EXCLUDED.json`):
  `blind: false` under §6b, because exposure cannot be ruled out. It was excluded before any P8
  result was read and was not profiled.

## The eight non-counting cases (reported case by case; never voting)

Run on 2026-12-28 with the command-line tools (Amendment 2): Claude Code with `claude-opus-5-6`,
and Codex with `gpt-6.3-astra`. Every run was valid and judged blind on the §6b test (no lookup
recorded, no project material declared); none needed a repair, and none was excluded. What the
run set-up enforced and what it did not is in Amendment 3. These cases count for neither hypothesis (§6d): P6, P4-lemma and P7a sit in cells where
the hypotheses agree, and P1, P7b, P5, P10 and P11 have legacy graphs (§1). The "agrees with"
column says which hypothesis the outcome happens to match; it does not vote.

| Case | Cell | Claude encoding | ChatGPT encoding | Outcome | Agrees with | Without definitions (Claude / ChatGPT) | Single removals that flip the result |
|---|---|---|---|---|---|---|---|
| P6 | constructs, not diagonal | no waist: the only dominator, c_equation "take an integer equation for ω", C=1, V=3 | no waist: no derived dominator of the target | agreed no waist | both (each predicts none) | waist: s_equation_determined "the equation is completely determined", C=2, V=2 / no | Claude: the definition of real algebraic number |
| P4-lemma | refutes, diagonal | no waist: no derived dominator of the target | no waist: no derived dominator of the target | agreed no waist | neither (each predicts a waist) | no / no | none |
| P7b (legacy) | refutes, diagonal | no waist: no derived dominator of the target | no waist: no derived dominator of the target | agreed no waist | neither | no / no | none |
| P7a | refutes, diagonal | waist: n13 "for any series there is an element of M that differs from every member", C=2, V=2 | no waist: the only dominator, n2 "take symbols m and w", C=1, V=2 | split | — | waist (C=2) / no | none |
| P1 (legacy) | refutes, diagonal | no waist: the only dominator, n4 "let M be the set of 0–1 functions on L", C=1, V=2 | no waist: the only dominator, n2 "fix an arbitrary set L", C=1, V=4 | agreed no waist | neither | no / no | none |
| P5 (legacy) | constructs, diagonal | no waist: the only dominator, n6 "place the reduced fractions under each heading", C=1, V=2 | no waist: the only dominator, n6 "label the columns 0, 1, −1, 2, …", C=1, V=2 | agreed no waist | H-R | no / no | none |
| P10 (legacy) | constructs, diagonal | waist: s1 "take ḡ with λ-transform g", C=3, V=2 | no waist: no derived dominator of the target | split | — | waist: s1, C=2 / waist: n7 "take ḡ corresponding to g", C=2 | ChatGPT: the definition of the diagonal map |
| P11 (legacy) | constructs, diagonal | waist: n4 "choose an index a of z, x ↦ f(S(z, z), x)", C=3, V=2 | waist: n4, the same choice of index, C=3, V=2 | agreed waist | H-D | waist (C=2) / waist (C=2) | none |

Node ids are local to each encoding.

- **Tally, for the record only:** P6 matches both hypotheses. Of the other seven, P11 matches
  H-D, P5 matches H-R, P4-lemma, P7b and P1 match neither, and P7a and P10 are splits.
- **None of the four refutes-diagonal cases has an agreed binding waist.** Both hypotheses
  predict a waist there. Three are agreed no waist (P4-lemma, P7b, P1) and one is a split (P7a);
  that is not four agreed no waists. It concerns the binding result only: local waists appear in
  three of the four (below). In P1 and P5 each graph's only dominator is a set-up step with a
  single input.
- **A sufficient structural difference behind each split,** in the encoded graphs (not
  necessarily the only one, and not evidence that the proofs themselves differ). In P10,
  ChatGPT gave the diagonal map its own definition premise (n6), which enters downstream at
  n10 and n11 and so bypasses the step that takes ḡ (n7); removing n6 alone gives a waist at n7
  (C=3, V=2), and without definitions both graphs have a waist at that step, the calibration's
  pattern (L-020). In P7a the difference is not a definition: after supposing M can be listed,
  ChatGPT made "take a list that exhausts M" a step of its own (n20), whose inputs are all roots,
  so it starts a second path to the contradiction (through n22 and n23) that bypasses the general
  lemma (n18 in its graph). Claude folded the list into its supposition, and its lemma n13 is a
  waist. The P7a split survives removing definitions.
- **P4-lemma's target.** Both encoders noted that the packet does not say how far a lemma-only
  scope bounds the graph; both encoded the whole proof and set the lemma ("c differs from every
  real f in V") as the target.
- **Sensitivity (§4):** the transitive-reduction variant finds a waist in P6 (Claude, at
  c_equation), P10 (Claude, s1), P11 (Claude, n4) and P5 (ChatGPT, n6); none in the rest. The
  original W1 finds a dominator of the target only in P1's Claude encoding (n15, Cantor's worked
  example), and none in the other fifteen. No encoding has a binding capsule waist.
- **Local waists (§4, exploratory):** each derived node in turn taken as the target, on its
  ancestors. They never change the binding result.

| Case | Claude | ChatGPT |
|---|---|---|
| P6 | none | none |
| P4-lemma | none | none |
| P7b | n11 "(0,1) is denumerable" (under the countability assumption) | n11 with n12 "the infinitude of I" (under the countability assumption) |
| P7a | n13, the general lemma | none |
| P1 | n10 "M represented by a single-valued function" | n13 "a one-to-one correspondence"; n9 "form the subset S" |
| P5 | none | n6 with n7, labelling the columns |
| P10 | s1, the step that takes ḡ | none |
| P11 | n4, the choice of index | n4, the choice of index |

  P7b has a local waist in both encodings, at the step that follows the countability assumption,
  not at the diagonal construction; it qualifies the refutes-diagonal observation above.
- **Not independent cases:** P1 and P7a come from the same 1891 paper of Cantor's, and P7b proves
  the same theorem (`reals-uncountable`) as the counting cases P2, P8 and G1.

Records, raw output, closing answers, profiles and session logs for all eight are in this folder.
