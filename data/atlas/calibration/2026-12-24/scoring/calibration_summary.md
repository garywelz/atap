# ATAP calibration: six blind encodings, packet 0.3.1 — summary, 2026-12-24

Encoders: Claude (claude.ai incognito, Opus 5.6) and ChatGPT (signed out, Chrome incognito,
default model). Same message to both per proof. Details: pair1_sqrt2_scoring.md,
pair2_euclid_scoring.md, pair3_banach_scoring.md; raw outputs in raw/; profiles in profiles/.
Invalid runs kept as records: Claude Euclid x2 (saw ChatGPT's graph; web search), Claude Banach x1
(same chat as Euclid).

## Results
| Proof | Nodes C / G | Definition premises C / G | Key step (dominator) | W1' waist C / G |
|---|---|---|---|---|
| sqrt 2 | 24 / 16 | 5 / 2 | fraction a/b (both) | yes / yes |
| Euclid IX.20 | 18 / 18 | 1 / 2 | DE, the least common measure (both) | no / yes |
| Banach | 23 / 28 | 6 / 5 | none (both) | no / no |

All six graphs passed the validator (one needed an operator field filled: the Euclid edition).

## What it means
1. The two encoders agree on the skeleton of every proof: the same main line, the same key step
   (or the same absence of one), the same discharge pattern for the reductio.
2. They disagree on level of detail (up to 50% more nodes), role choices, and above all on how
   many definitions get premise nodes, even under the 0.3.1 definitions rule.
3. Whether the key step counts as a W1' waist depends on those definition premises. sqrt 2
   (ChatGPT): the waist goes without the definition of rational. Euclid: ChatGPT's waist rests on
   the definition of "measure"; Claude attached no definition to DE, so it has none. This answers
   L-018's question on calibration data: the definitions convention decides W1' status. Banach,
   with no key step, is unaffected.
4. Claude's closing answers listed 5, 8 and 7 unclear points; ChatGPT's said "none" each time,
   though it broke the background-fact rule twice (Euclid, Banach). Claude's questionnaire is the
   useful one for packet repair.

## Proposed encoding rules for packet 0.4.0 (the planned correction round, for Gary's decision)
1. Definitions: say the rule applies in both directions (claim to defining condition, and
   condition to claim), and give a short test with examples. Keep L-018's reporting rule: the
   primary result uses the definitions convention, and every flip under the paired check is
   reported beside it.
2. Proof by cases: case hypotheses are assumption nodes, discharged together at the step that
   combines the cases, with an edge from the "either ... or" node.
3. Arbitrary objects and suppositions for a general claim ("let A, B, C be the assigned primes",
   "let x and y be fixed points"): one rule for construction vs assumption, and for what
   discharges a supposition.
4. Theorem hypotheses: a premise subtype (e.g. "hypothesis") or an explicit rule.
5. Inference vs assertion: an algebraic or computational step is an assertion; inference is kept
   for rule steps such as discharge and generalization.
6. Chains: equations and inequalities joined by "so", "hence" or displayed in one line count as
   one inference; separate sentences are separate steps.
7. Cited results: a numbered proposition (e.g. Elements VII.31) is imported_theorem (or lemma: pick
   one), and its statement may be inferred from use, with a note.
8. Background facts: restate that unstated facts go in notes, never as premise nodes; facts shown
   inside a displayed chain stay in that step.
9. Implicit induction ("repeating n times"): one assertion node with a note.

## Operator guide changes
- Name the edition separately in every message.
- Clean page residue but keep citations (Euclid's "java applet or imageVII.31").
- Claude incognito in this version has no web-search switch; rely on the packet's ban and the
  declaration. Signed-out ChatGPT in a private window is an accepted session type.
- One encoding per brand-new chat, never a second message in an encoder's chat.

## Still open
- Session times, the Claude personal-preferences status, and the ChatGPT model names are not
  recorded.
- The raw outputs are not yet in the atap repo (data/atlas/raw/); that needs a PR.
- Next in the plan: the correction round (packet 0.4.0), then freeze the W1' pre-registration.
