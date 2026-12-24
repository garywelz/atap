# Calibration pair 3: Banach fixed point (Lebl, Basic Analysis I, Thm 7.6.2, online HTML) — 2026-12-24

Message: encodings_5_and_6_banach_message_FILLED.txt (packet 0.3.1; theorem + proof to "The theorem
is proved."; the remark citing Exercise 7.6.6 and the closing "constructive" paragraph left out;
citation and edition named separately).

## Encoding 6, ChatGPT (signed out, Chrome incognito) — VALID, blind
- raw/chatgpt_enc6_banach.json. 28 nodes / 35 edges, 0 assumptions. 9 premises: 5 definitions
  (metric, completeness, contraction, Cauchy, fixed point) and 4 background facts as nodes
  (nonempty X, geometric series, shifted limit, Lipschitz implies continuous). Packet rule 2 says
  unstated background facts go in notes unless the source states or cites them: so 3-4 of these
  break the rule (geometric series is displayed in the source; arguable).
- Uniqueness: "two arbitrary fixed points" as a construction.
- Exposure: no; lookups: none; unclear: none.

## Encoding 5, Claude — exploratory only, NOT blind
- Run in the same incognito chat as the clean Euclid encoding. Claude declared "Yes": it had seen
  the Euclid message and its own Euclid encoding (no encoding of this theorem). Under OPERATOR_GUIDE
  s.1 this is blind: false and does not count in the waist test; a fresh run replaces it.
- raw/claude_banach_exploratory_not_blind.json (graph complete; long notes kept in the thread
  message of 13:18 UTC). 22 nodes / 36 edges. Hypotheses as premises with no subtype; 6 definitions
  (contraction, metric, Cauchy, completeness, Lipschitz, fixed point); background facts in notes.
  Uniqueness: "suppose x and y are fixed points" as an assumption discharged at the conclusion.
- 6 unclear points: hypotheses as nodes; suppositions for a general claim; implicit induction
  ("repeating n times"); chains mixing inequalities; displayed background facts; direction of
  definition use.

## Waist
- Neither graph has a dominator of the conclusion (existence and uniqueness branches meet only at
  the conclusion), so no W1' waist in either, and no definition removal changes that.
- Banach is the negative control: both encoders agree there is no waist, and it is robust.

## Comparison (with the exploratory Claude graph)
| | Claude (exploratory) | ChatGPT |
|---|---|---|
| Nodes / edges | 22 / 36 | 28 / 35 |
| Theorem hypotheses | 2 premises, no subtype | folded into definitions + "nonempty" as background fact |
| Definitions | 6 | 5 |
| Background-fact premises | 0 (notes) | 4 |
| Uniqueness supposition | assumption | construction |
| Telescoping + geometric | 1 step | 2 steps |
| W1' | none | none |

## Encoding 5, Claude — fresh incognito chat, VALID, blind (2026-12-24 13:25 UTC)
- raw/claude_enc5_banach.json. 23 nodes / 45 edges. Two hypotheses as premises (no subtype); 6
  definitions; background facts in notes; "take two fixed points" as an assumption discharged by a
  supplied inference ("at most one fixed point"), then the conclusion.
- No dominator of the conclusion, no W1' waist; no definition removal changes that. Agrees with
  ChatGPT (encoding 6): Banach is the no-waist control.
- 7 unclear points (hypotheses; arbitrary objects and their discharge; definitions used in
  reverse; facts shown only inside a displayed chain; implicit induction; chains with
  inequalities; source quirks that aren't extraction errors).
