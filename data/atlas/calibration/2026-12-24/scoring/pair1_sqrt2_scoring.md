# Calibration pair 1: sqrt 2 (Hammack, Book of Proof 3.4, s.6.1) — scoring, 2026-12-24

Raw outputs: raw/claude_enc1.json (+ closing answers), raw/chatgpt_enc2.json (+ closing answers).
Saved from Gary's paste in the calibration task thread (message of 2026-12-24 12:37 UTC). The
Claude JSON's whitespace was normalised when saving; content is identical. The exact text is in
that thread message for the repo's raw .txt files.

## Session record (operator)
- Encoding 1: Claude, claude.ai incognito chat (confirmed by screenshot), model shown Opus 5.6
  (Medium), no project, no web-search switch in this version (not available to turn off).
  Personal preferences: NOT YET RECORDED (cleared or not, and content).
- Encoding 2: ChatGPT, Chrome incognito window, signed OUT of ChatGPT, web search off. No
  temporary-chat option offered. Deviation from OPERATOR_GUIDE s.2 (non-personalized temporary
  chat); signed-out has no account memory or custom instructions, so exposure risk is lower, but
  the model is unknown. Record as a fallback.
- Same message both times: atap-calibration/encodings_1_and_2_sqrt2_message_FILLED.txt
  (packet 0.3.1 + Gary's PDF-extracted proof text). Times sent: NOT YET RECORDED.

## Validation (gen_mermaid.py on scratch copies with operator fields filled)
- Both valid (exit 0). Mermaid renders saved as raw/*.mmd.

## Exposure declarations
- Claude: "No"; notes general system instructions and tool listings in its session.
- ChatGPT: "No". Lookups: none for both.

## Comparison
| Measure | Claude | ChatGPT |
|---|---|---|
| Nodes / edges | 24 / 31 | 16 / 20 |
| Definition premises | 5: irrational, rational, sqrt 2, fully reduced, even | 2: rational, even |
| Imported lemma (Ex. 1, p.136) | 1 node, used twice | 1 node, used twice |
| Assumption | "sqrt 2 is not irrational" (source wording) + step to "rational" | "sqrt 2 is rational" (skips the step) |
| Opening objects | a,b construction; re-choice construction; "not both even" separate assertion | a,b existence assertion; reduced-form construction with "not both even" folded in |
| Squaring to 6.2 | 2 steps | 1 step |
| Substitution chain | 3 steps (substitute, expand, halve) | 1 step |
| Role for algebra steps | assertion | inference (squaring, b odd, substitution) |
| Definition edges for "is even" | even-def feeds a^2 even, b^2 even, c intro, not-both-even | even-def feeds c intro only |
| Unclear points listed | 5 | none |
| Discharge | conclusion discharges directly, edge from assumption | same |

Agreement: the main line is the same in both (assume, fraction, reduce, square, a^2 even, a even,
b odd, c, b^2 = 2c^2, b^2 even, b even, contradiction, conclusion), one lemma reused, no capsule,
the conclusion discharging the assumption. Disagreement is in level of detail, role of algebraic
steps, and how many definition premises the 0.3.1 rule produces.

## W1' waist and paired definition-premise check (run 2026-12-24, Gary's yes to install networkx)
Profiler atlas_profile.py 0.1.0 and moves.remove_premise on scratch copies (profiles/,
pair1_sqrt2_paired_check.json, script pair_check_script.py).
- Both encodings: one W1' waist, at the opening step (sqrt 2 written as a fraction a/b, merged with
  the reduced choice). It is the only dominator of the conclusion. Claude C=3 (irrational def,
  rational def, assumption), V=2; ChatGPT C=2 (rational def, assumption), V=2.
- Paired check, one definition removed at a time:
  - Claude: the waist survives the removal of any single definition (C falls to 2 at worst).
  - ChatGPT: removing the definition of rational flips the waist off (C=1). Removing even: no change.
- All definition premises removed: no waist in either encoding (C=1).
- Reporting rule (L-018, decided Dec 2): primary result = waist at the opening step in both
  encodings; known sensitivity = it rests on definition premises (in ChatGPT's encoding on one,
  the definition of rational; in Claude's on at least one of two). This is the first calibration
  evidence on L-018's question: on this proof the definitions convention decides W1' status.

## Provisional points for the encoding rules (to settle after all six)
1. "Inference" vs "assertion" for algebraic steps needs a sharper rule.
2. Section 6's "chain of equalities" needs to say whether equations joined by "so"/"hence" are one chain.
3. The assumption should follow the source's own wording ("not irrational"), or the packet should say.
4. Definition rule: say whether the rule applies in both directions (claim to defining condition and back).
5. Whether "let it be fully reduced" is a re-choice or an added condition.
6. L-018's contrast in definition premises (5 vs 2) appears again under packet 0.3.1.
