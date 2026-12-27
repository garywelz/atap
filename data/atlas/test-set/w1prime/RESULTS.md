# W1′ test set: results on the seven counting cases

Pre-registration: `docs/preregistration/W1PRIME_PREREGISTRATION.md` (frozen at `92f6f6d`).
Instruments: packet 0.4.0 (blob `caec2149…`) and pipeline 0.2.0; each profile in `profiles/`
records the blobs it used and the Python, NetworkX and jsonschema versions (§3a). Departures from
§§3–6 during the runs are listed in Amendment 1 (§10); ledger entry L-021.

## Case by case (primary result: with definition premises)

| Case | Cell | Claude encoding | ChatGPT encoding | Outcome | Without definitions (Claude / ChatGPT) | Single removals that flip the result |
|---|---|---|---|---|---|---|
| P2 | refutes, not diagonal | waist: n4 "first inner interval" (merged with n5, the iterated intervals), C=2, V=4 | waist: n7 "first selected interval", C=3, V=3 | agreed waist | waist (C=2) / waist (C=2) | none |
| P8 | refutes, not diagonal | no waist: no derived dominator of the target | no waist: no derived dominator of the target | agreed no waist | no / no | none |
| P9 | constructs, diagonal | waist: n7 "choose Diag_T", C=2, V=2 | waist: n4 "choose a capturing formula", C=2, V=2 | agreed waist | waist / waist | none |
| G1 | refutes, not diagonal | no waist: no derived dominator of the target | no waist: no derived dominator of the target | agreed no waist | no / no | none |
| G2 | refutes, not diagonal | waist: s1 "write e as a/b", C=2, V=4 | waist: n6 "positive integer representation", C=2, V=5 | agreed waist | no / no | the definition of rational, in both |
| G3 | constructs, diagonal | waist: c_wff (merged with c_gamma), C=3, V=2 | waist: f1 (merged with d1, n2), C=4, V=2 | agreed waist | waist (C=3) / waist (C=3) | none |
| G4 | constructs, diagonal | waist: n3 "auxiliary term l", C=2, V=2 | no waist: the only dominator, n4 "arbitrary g", has C=1 | split | waist / no | none |

Node ids are local to each encoding; agreement is on presence alone (§6d).

**Notes on single cases**

- **P2:** in both graphs every step (both cases, the footnote's contradiction, the combining steps)
  depends on the first nested interval, built from the given sequence and the given interval.
- **P8:** Axler's proof joins two independent lemmas (countable sets have outer measure 0; the
  outer measure of [a, b] is b − a) only at the last step, so no single derived step lies on every
  path to the conclusion.
- **G1:** part (b) of Baire's theorem is a bottleneck for part (a), but the last step joins part (a)
  with facts about real singletons that do not pass through it.
- **G4 split, one-edge reason:** the counting ChatGPT encoding adds a `theorem_condition` premise
  ("g is a lambda term") that feeds the node introducing g. That node becomes a derived step with
  C=1, it dominates the conclusion, and its direct edge to the conclusion lets every path bypass l.
  In the Claude encoding g is a root, and l (fed by g and the diagonal term) is the waist.

## Excluded runs (reported separately; they do not count)

- **G4, ChatGPT, signed out** (`records/g4.chatgpt.signed-out.EXCLUDED.json`): excluded before any
  G4 result was computed. Profiled afterwards for the record: waist at n3 "auxiliary term l", C=2,
  V=2. Had it counted, G4 would be an agreed waist.
- **P8, ChatGPT, personalized temporary chat** (`records/p8.chatgpt.personalized.EXCLUDED.json`):
  excluded before any P8 result was computed. Not profiled.

## Verdict (§6d), on the primary result

| Case | Cell | Outcome | Matches H-R | Matches H-D | Without definitions |
|---|---|---|---|---|---|
| P2 | refutes, not diagonal | agreed waist | yes | no | agreed waist (matches H-R) |
| P8 | refutes, not diagonal | agreed no waist | no | yes | agreed no waist (matches H-D) |
| G1 | refutes, not diagonal | agreed no waist | no | yes | agreed no waist (matches H-D) |
| G2 | refutes, not diagonal | agreed waist | yes | no | agreed no waist (matches H-D) |
| P9 | constructs, diagonal | agreed waist | no | yes | agreed waist (matches H-D) |
| G3 | constructs, diagonal | agreed waist | no | yes | agreed waist (matches H-D) |
| G4 | constructs, diagonal | split | – | – | split |

- **Splits:** 1 of 7, fewer than four, so rule 2 does not apply.
- **Matches over the 6 agreed cases:** H-D 4 (P8, G1, P9, G3), H-R 2 (P2, G2).
- **Rule 3:** the pattern is described as **favoring H-D**.
- **Rule 4:** with n = 7, no significance test is run or claimed. The column without definitions
  (H-D 5, H-R 1) is reported beside the verdict and does not vote.

The eight non-counting cases (P6, P7a, P4-lemma, P1, P7b, P5, P10, P11) have not been run yet.
