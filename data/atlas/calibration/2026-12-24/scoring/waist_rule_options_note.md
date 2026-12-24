# The waist rule before freezing packet 0.4.0: options

*Prepared 2026-12-24 for Gary. Nothing has been changed; this note only sets out choices.
Numbers come from the 11 valid calibration graphs (six under 0.3.1, five under 0.4.0) and the
scripts in the repo (atlas_profile.py, moves.py), run on a local copy that accepts theorem_condition.*

## What calibration found

1. **The encoders agree on the shape of each proof** but not, every time, on whether it has a waist.
2. **Each disagreement comes down to one arrow.**
   - √2 under 0.4.0: ChatGPT drew the definition of *irrational* into the assumption. Claude
     (two clean runs) gave that step its own node. ChatGPT: no waist; Claude: waist.
   - Euclid: ChatGPT drew the definition of *measurement* into DE; Claude did not. ChatGPT: waist
     at DE; Claude: none.
3. **Arrows into assumption nodes** now appear in 4 of the 11 graphs [erratum, PR #21 review: 5 of the 11] (both encoders). The packet
   says nothing about them. The profiler, though, was built on the view that an assumption is a
   starting point (a "structural root"): ledger entry L-014 (Nov 30) says so for the induction
   assumption. An arrow into an assumption turns it into a derived step, and that changes which
   steps everything passes through.
4. **No waist survives with all definition premises removed**, in any of the 11 graphs. In √2 the
   waist is the step where the assumption meets the definitions used to unpack it, so without the
   definitions that step has a single input.

## Effect of treating assumptions as starting points (arrows into them ignored)

| Graph | As encoded | Arrows into assumptions ignored |
|---|---|---|
| √2, all six (0.3.1 and 0.4.0, both encoders) | waist in 5, not in ChatGPT 0.4.0 | **waist in all 6** |
| Euclid, the three with case assumptions (Claude 0.3.1, both 0.4.0) | waist in ChatGPT 0.4.0 only | **no waist in any** (no single step everything passes through) |
| Euclid, ChatGPT 0.3.1 (no case assumptions) | waist | waist |
| Banach, both | no waist | no waist |

*Erratum (Codex's review of PR #21, 2026-12-24): there are five √2 encodings, not six (three Claude, two ChatGPT). As encoded, four have a waist; with arrows into assumptions ignored, all five do. The other rows are correct. The corrected figures are in ledger entry L-020.*

So on the 0.4.0 graphs, the encoders would agree on every proof. In Euclid, once the case
assumptions are starting points, the two cases are independent branches that meet only at the
conclusion, which is the same pattern L-014 already recorded for induction.

## Options

**A. Assumptions are starting points.** Add a packet rule ("an assumption node takes no incoming
edges; the objects it mentions are shown by edges into the steps that use it") and have the
profiler ignore any such arrow in its preparation steps, recording each one, as it already does
for relays.
- *For:* it follows the profiler's existing design (L-014, written before calibration) and the
  usual logic of a supposition, which is assumed, not derived. Applied in the profiler, it works on
  every encoding without new runs. It removes the split on both √2 and Euclid in the 0.4.0 graphs.
- *Against:* it is chosen after seeing the data, and it happens to produce agreement; the ledger
  entry has to say so plainly. It also means proofs by cases, like induction, usually show no top
  waist, which narrows what W1′ can find.

**B. Arrows into assumptions allowed from the objects they mention, not from definitions.**
- *For:* closer to how Claude reads a case split ("suppose EF is prime" is about EF), and it keeps
  DE as the step everything passes through in Euclid.
- *Against:* more rules to state and check. It fixes √2 but leaves the Euclid split, which then
  rests on whether DE "relies on" the definition of measurement. (Under the 0.3.1 wording, "mere
  use of a defined term does not create a premise", Claude's reading looks right, so a worked
  example would be needed.)

**C. Change nothing.** Freeze 0.4.0 as drafted and report the splits as the calibration finding,
with the with-and-without-definitions results.
- *For:* no rule is chosen after seeing the data.
- *Against:* the test set would start with a known gap that already flips results, and a reviewer
  would ask why it was left open.

## On the "without definitions" column (all options)

It will read "no waist" for every calibration proof under A, B or C. That is a result to state,
not a problem to fix: in these proofs W1′ marks the step where an assumption meets the
definitions that unpack it. One could instead change the waist measure so definitions don't count
as inputs, but that would remove every waist found so far and would be a change to the hypothesis
itself, made after seeing data. I don't suggest it.

## My suggestion

Option A, applied in the profiler as a recorded preparation step and stated as a packet rule, with
a new ledger entry that says it was decided after calibration and cites L-014 as the reason. Keep
the waist measure unchanged and report both columns as you decided. The test set, encoded under
the frozen packet, is then the real test.
