# W1′ test-set encodings (category A), December 2026

These are the test-set encodings that the W1′ pre-registration
(`docs/preregistration/W1PRIME_PREREGISTRATION.md`, frozen at `92f6f6d`) calls for: two blind
encodings of each argument, one Claude and one ChatGPT, under packet 0.4.0, profiled with
pipeline 0.2.0. This folder holds the **seven counting cases** (P2, P8, P9, G1–G4). The eight
non-counting cases have not been run yet.

Results and the §6d verdict: [`RESULTS.md`](RESULTS.md). Departures from the pre-registration
during the runs: Amendment 1 in §10 of the pre-registration, and ledger entry L-021.

## How the runs were made

- **One encoding per brand-new chat.** Claude: a claude.ai incognito chat, no project. ChatGPT:
  a brand-new chatgpt.com chat. Session types varied: temporary chats, ordinary signed-in chats,
  and one signed-out chat (the counting G4 run). How each was shown to be free of memory and
  personalization also varies, from settings screenshots (P8 rerun, G1, P2) to Gary's word at
  the time (G2, G3, P9); the personalized P8 run could not rule exposure out and does not count.
  See Amendment 1, items 1 to 3.
- **Each pair was sent the same message:** the packet (`docs/atlas/ENCODER_PACKET.md`, blob
  `caec2149…`), the operator's statement and scope target, the citation and edition, and the
  source excerpt Gary chose for that case before the runs. The excerpts are not stored here,
  because every source but Cantor's is in copyright; the citation in each record, the session
  log and INVENTORY identify them. Cantor's excerpt (P2, public domain) is in `sources/`.
- **Gary pasted each reply back to Claude,** who saved it, filled in the operator fields
  (encoder, date, pages, URL, public-domain status, text policy, `blind`), validated it with
  `scripts/atlas/gen_mermaid.py`, wrote the session log and any exclusion, and only then
  profiled it (§6c). No reply needed a repair.

## Folders

- **`records/`:** the atlas records. `<case>.<family>.json` are the counting encodings under
  §6c (the first eligible encoding per family). `g4.chatgpt.rerun.NOT-COUNTED.json` is the G4
  ChatGPT rerun, which does not count under §6c and is reported as the series as conducted.
  `p8.chatgpt.personalized.EXCLUDED.json` is a run with `blind: false` (exposure could not be
  ruled out), excluded before P8 was read.
- **`closing-answers/`:** each encoder's answers to the packet's three closing questions
  (exposure, look-ups, unclear instructions). The `blind` field rests on the first two.
- **`profiles/`:** pipeline 0.2.0 output for each counting encoding and for the G4 rerun: the primary result, the result without definition premises, single removals, the
  environment, and the full profile.
- **`session-logs/`:** one log per case, written as the runs happened: the session set-up, send
  and result times, validation, the exposure declaration and every exclusion, each logged before
  that case was profiled. The logs refer to working files (`messages/…`, `raw/…`) that are not
  stored here.
- **`sources/`:** the P2 excerpt, transcribed by hand from a scan of the 1874 printing.
- **`PROVENANCE.md`:** SHA-256 hashes of the working files that are not stored here (each
  message as built, each reply as pasted, the source files as received), so that a holder of
  those files can check them against these records.

## Known limits of these records

- **Not byte-for-byte raw output.** Each reply was pasted into a chat and transcribed; layout and
  whitespace were regenerated, and the graph contents were not changed. That is why these files
  sit here and not under `data/atlas/raw/`, as with the calibration records.
- **Encoding ids can repeat** (the two G1 encodings chose the same id). The file names keep them
  apart.
- **ChatGPT session type changed during the series** (Amendment 1, item 3).
- **Intended identical input, not always identical as received.** Each pair was sent the same
  message, but in P8 and G1 claude.ai removed invisible characters from the Claude copy
  (Amendment 1, item 5). Several encoders repaired text-extraction damage in their source under
  the packet's repair rule (G1, G2, G4, P8, P9; each repair is listed in the encoding's notes).
  The excerpts themselves are not stored, so those repairs can be checked only by a holder of the
  working files.
- **Profiles were regenerated from these copies** on 2026-12-27, so that each names its record
  by a path in this folder. Every result, count and candidate is the same as in the profiles
  first computed during the runs. One field is not stable between runs of the frozen profiler:
  the witness paths it lists for V (in P2's Claude profile two of the listed
  paths differ); the counts C and V do not change.
