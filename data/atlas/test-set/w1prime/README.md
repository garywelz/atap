# W1′ test-set encodings (category A), December 2026

These are the test-set encodings that the W1′ pre-registration
(`docs/preregistration/W1PRIME_PREREGISTRATION.md`, frozen at `92f6f6d`) calls for: two blind
encodings of each argument, one Claude and one ChatGPT, under packet 0.4.0, profiled with
pipeline 0.2.0. This folder holds the **seven counting cases** (P2, P8, P9, G1–G4), run on
2026-12-24 and 2026-12-27, and the **eight non-counting cases** (P6, P4-lemma, P7b, P10, P7a, P1,
P5, P11), run on 2026-12-28. The eight count for neither hypothesis (§6d) and are reported case
by case.

Results and the §6d verdict: [`RESULTS.md`](RESULTS.md). Departures from the pre-registration
during the runs: Amendments 1 to 3 in §10 of the pre-registration, and ledger entries L-021 and
L-022.

## How the runs were made

The seven counting cases were run in chat apps, as the bullets below describe. The eight
non-counting cases were run with the command-line tools under Amendment 2; that method is
described in its own section after them.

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

## How the eight non-counting cases were run (Amendment 2)

- **Tools.** Claude family: Claude Code 2.1.358 in print mode, `claude-opus-5-6` at medium
  effort, with no tools (`--tools ""`) and no MCP servers (`--strict-mcp-config`). ChatGPT
  family: Codex CLI 0.180.0, `codex exec` with `gpt-6.3-astra` at low effort (the closest
  setting to the chats' light setting, not an exact match), web search disabled, a read-only
  sandbox, memories off, and its own settings folder holding no project files. Set-up and every
  check: `session-logs/SESSION_LOG_CLI_SETUP.md`.
- **One fresh run per encoding,** each in a new folder outside any repository that held only the
  message file. The message was passed from the file unchanged, so both encoders of a pair
  received the same bytes; Gary checked each copy's hash before the runs.
- **Raw output kept as written.** The tools' own output files are in `raw-cli/`, and each record
  was made from them, not from a paste. Claude: `<case>.claude.out.json` (the tool's JSON result,
  including the model used, the token counts and the web request counts) and the error stream.
  Codex: `<case>.chatgpt.answer.txt` (the final answer), `<case>.chatgpt.events.jsonl` (the
  event log; each holds one answer message and no tool or command item) and the error stream,
  which in every run holds only Codex's notice that it cannot ask for approvals.
- **Blindness** is judged on the §6b test: the closing answers and these files record no tool,
  lookup or web request in any run, and no encoder declared project material. Each Claude run
  said its context showed its folder name and an empty memory folder path; in P5 it also said it
  saw the account email address. None of these is project material, and the address does not
  appear in the output. The set-up did not enforce a file boundary for Codex, whose read-only
  sandbox can read outside the run folder; what was and was not enforced, and the check of
  instruction files and memory, are in Amendment 3.
- **Operator fields, validation and profiling** as for the counting cases. No encoding needed a
  repair and none was excluded.

## Folders

- **`records/`:** the atlas records. `<case>.<family>.json` are the counting encodings under
  §6c (the first eligible encoding per family) for P2, P8, P9 and G1–G4, and the one encoding per
  family for each of the eight non-counting cases. `g4.chatgpt.rerun.NOT-COUNTED.json` is the G4
  ChatGPT rerun, which does not count under §6c and is reported as the series as conducted.
  `p8.chatgpt.personalized.EXCLUDED.json` is a run with `blind: false` (exposure could not be
  ruled out), excluded before P8 was read.
- **`closing-answers/`:** each encoder's answers to the packet's three closing questions
  (exposure, look-ups, unclear instructions). The `blind` field rests on the first two.
- **`profiles/`:** pipeline 0.2.0 output for each counting encoding, the G4 rerun and all
  sixteen non-counting encodings: the primary result, the result without definition premises, single removals, the
  environment, and the full profile.
- **`session-logs/`:** one log per case, written as the runs happened: the session set-up, send
  and result times, validation, the exposure declaration and every exclusion, each logged before
  that case was profiled. The logs refer to working files (`messages/…`, `raw/…`) that are not
  stored here.
- **`raw-cli/`:** the command-line tools' raw output for the eight non-counting cases, byte
  for byte as written (see above).
- **`sources/`:** the public-domain excerpts, each transcribed by hand from a scan: P2 and P6
  from the 1874 printing of Cantor's paper, P7a and P1 from the 1891 printing of his diagonal
  paper (Jahresbericht der DMV 1).
- **`PROVENANCE.md`:** SHA-256 hashes of the working files that are not stored here (each
  message as built, each reply as pasted, the source files as received), so that a holder of
  those files can check them against these records.

## Known limits of these records

The first four points below concern the counting cases, which were pasted from chats. The eight
non-counting cases have raw output and identical input bytes, so those points do not apply to
them; their own limits are listed last.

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
  paths differ); the counts C and V do not change. The eight non-counting profiles were
  regenerated the same way on 2026-12-28, with the same results as during the runs.
- **The non-counting cases used other tools and settings** than the counting cases (Amendment 2),
  so the two sets are not one series. The ChatGPT-family effort setting is the closest match to
  the chats', not an exact one, and the Codex event log does not name the model; the model was
  set on the command line and in the settings file, and the only model named in Codex's saved
  session files was `gpt-6.3-astra`.
- **Folder names were visible to the encoders.** Claude Code shows its working folder and memory
  folder path in its context, so each Claude encoder saw a folder name such as `P6-claude`.
- **Byte-identical input is not exact source fidelity.** Each pair received the same bytes, but
  the excerpts are not exact copies of their sources in every case: P10, P11, P5 and the three
  Cantor excerpts were transcribed by hand from page images; in P5 the drawn path through the
  second array was replaced by a bracketed description written by the operator and approved
  before the runs, which matters when comparing graph shapes; P7b's text comes from a text
  conversion and keeps its conversion artifacts (flattened subscripts, broken fractions, a
  ligature) and the source's own typo ("finite" for infinite), and its footnote is numbered 164 in
  this edition where the inventory says 163; P4's excerpt keeps the extraction damage logged in
  its session log. Each case's session log records these choices.
- **The failed P6 launch is not an encoding.** The first P6 Claude launch stopped at sign-in and
  never reached the model (zero input tokens); its output was kept on Gary's PC, outside the run
  folder. The encoding that counts for P6 is the next launch, the first that reached the model.
