# Reruns under packet 0.4.0 (draft) — scoring, 2026-12-24

Operator fills in scratch copies (/home/claude/calib040/): blind true; encoder gpt / unknown
(signed out, default model) / "ENCODER_PACKET 0.4.0 (draft)" / 2026-12-24; pages; public_domain
false; text_policy citation-only. Schema and profiler checked against a local copy with
theorem_condition added to the premise enum (the repo schema doesn't have it yet). Both valid.

## ChatGPT, Euclid IX.20 (received 13:50 UTC)
- 20 nodes / 37 edges (0.3.1: 18 / 29). Followed the new rules: assigned primes as
  theorem_condition; two case assumptions discharged at the conclusion; background facts moved to
  notes (0.3.1 had 2 background-fact premises). Still 2 definitions (prime, measurement).
- VII.31 still dropped: the source text keeps the page residue "java applet or imageVII.31".
  Same text is kept for Claude's run so the two stay comparable.
- Waist: unchanged. W1' at DE (n4), C=2 (assigned primes + measurement definition). Flips off
  without the measurement definition; no waist with all definitions removed.

## ChatGPT, sqrt 2 (received 13:50 UTC)
- 19 nodes / 25 edges (0.3.1: 16). Definitions 4 (irrational, rational, reduced fraction, even)
  vs 2 in 0.3.1, plus Exercise 1 as imported_lemma. The two-way definitions rule added nodes.
- Waist: CHANGED. With definitions: no waist (0.3.1: waist at the fraction step). Reason: the
  encoder drew an edge from the definition of irrational INTO the assumption node, so the
  assumption became the only dominator, with one input (C=1). Removing that one definition
  brings the waist back at the fraction step (C=2: rational definition + assumption). No waist
  with all definitions removed (same as 0.3.1).
- New rule gap: the packet doesn't say whether an assumption node may have incoming edges. In
  0.3.1 neither encoder drew any. Claude's 0.3.1 Euclid attempt 2 listed "edges into
  assumptions" as unclear. Open question for Gary, to settle before freezing, ideally decided on
  grounds of what an assumption is, not on what it does to the waist.

## Claude, sqrt 2 (received 14:01 UTC) — TWO encodings pasted
- A: 21 nodes / 28 edges; B: 22 nodes / 30 edges. Both valid. Both say no exposure, no lookups.
  B also says the session had "general system instructions unrelated to this project" (likely
  his Claude personal preferences). Asked Gary whether each came from its own new chat, and which
  came first; if both are clean they give a first same-encoder repeat.
- Definitions: 5 each (irrational, rational, fully reduced, square root of 2, even), plus Exercise 1
  as imported_lemma. No edge into the assumption: the irrational definition goes into a separate
  "the root is rational" step.
- Waist: both have W1' at "the root is rational" (A n2, B n8), C=3 (assumption + irrational def +
  rational def). Survives removing any single definition; gone with all definitions removed.
  Same pattern as Claude's 0.3.1 run (C=3 at the opening step).

## Where sqrt 2 stands under 0.4.0
- Claude (both runs): waist. ChatGPT: no waist, only because its irrational definition points into
  the assumption. Without that one edge ChatGPT's graph has the waist at the fraction step.
- With all definitions removed: no waist in any sqrt 2 graph (0.3.1 or 0.4.0), and none in
  ChatGPT's Euclid. So far every waist found depends on definition premises. This is what the
  "without definitions" column will show unless the Claude Euclid run differs.


- Gary 14:05 UTC: both from new incognito chats, A first. B was meant for Euclid but got the sqrt 2 file, so B is a clean same-encoder repeat. Claude Euclid still to run.

## Claude, Euclid IX.20 (received 14:10 UTC, new incognito chat)
- 18 nodes / 32 edges. Valid. No exposure, no lookups.
- Assigned primes as a construction (ChatGPT: theorem_condition): rules 2 and 5 overlap here.
- VII.31 kept, now as imported_theorem (0.3.1: imported_lemma). One definition (number).
- Drew edges INTO assumptions from the nodes that supply their objects (and said so).
- Waist: none. Dominator DE (n2) with one input, the assigned primes (C=1). Same as 0.3.1.

## Summary of the 0.4.0 reruns
| Proof | ChatGPT waist | Claude waist | Without all definitions |
|---|---|---|---|
| sqrt 2 | no (definition points into the assumption) | yes, both runs, C=3 | no waist in any graph |
| Euclid | yes at DE, C=2 (measurement definition) | no, DE has C=1 | no waist in any graph |
- The encoders still split on both proofs, each time over where one definition premise points.
- Both encoders now draw edges into assumption nodes (ChatGPT from a definition, Claude from
  object nodes). The packet is silent on this.
- Across all 0.3.1 and 0.4.0 calibration graphs (11 valid: six 0.3.1, five 0.4.0), no waist survives removing all
  definition premises. Banach has no waist either way.
- What the encoders do agree on: Euclid's dominator is DE in all four graphs; in sqrt 2 the
  dominator sits at the opening of the contradiction (adjacent steps, not the same node).
- Same-encoder repeat (Claude sqrt 2, runs A and B): same definitions, same waist step, C=3 both.
