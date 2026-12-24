# Calibration encodings, 2026-12-24

Calibration is the planned check of the encoding rules before the W1′ pre-registration is
frozen (ATAP plan, 2026-12-22). **These records are calibration data, not atlas test data.** They
test the encoder packet; none of these proofs is in the test set. Findings and the rule changes
that followed are in ledger entry **L-020**.

**Proofs** (one Claude and one ChatGPT encoder each; every encoding in a new Claude incognito
chat or a signed-out ChatGPT window in Chrome incognito, web search off where the tool allowed):

| Proof | Source given to the encoder |
|---|---|
| √2 is irrational | Hammack, *Book of Proof*, Edition 3.4, Section 6.1 |
| Euclid IX.20 (infinitely many primes) | Euclid, *Elements* IX.20, D. E. Joyce online edition |
| Banach fixed-point theorem | Lebl, *Basic Analysis I*, Theorem 7.6.2 (online edition) |

## Folders

- **`packet-0.3.1/`:** the six calibration encodings under packet 0.3.1, plus one Claude Banach
  encoding that is **not blind** (`blind: false`; its chat had seen the Euclid message and
  encoding). It is kept as exploratory data and does not count. Its blind replacement is
  `banach.claude.json`.
- **`packet-0.4.0-draft1/`:** five reruns of √2 and Euclid under the first draft of packet
  0.4.0, which is saved here as `ENCODER_PACKET-0.4.0-draft1.md`. That draft is the 0.4.0 packet
  **without** the assumption rule that L-020 then added. Claude was run twice on √2 (two new
  chats); the second run was meant for Euclid but received the √2 file, so it is a clean
  same-encoder repeat. `prompt_version` is `ENCODER_PACKET 0.4.0-draft1`.
- **`scoring/`:** the working notes written while scoring (pair by pair, then the reruns), the
  options note on the waist rule, and `pipeline_0.2.0_all_calibration_results.json` (all 11
  valid encodings through pipeline 0.2.0, with the paired definition-premise check).

## Known limits of these records (stated, not worked around)

- **Not byte-for-byte raw output.** Each encoder's reply was pasted by Gary into a chat with
  Claude, which saved the JSON with whitespace normalized and the closing answers in separate
  `.closing-answers.txt` files. The operator fields (encoder, date, pages, URL, public-domain
  status, text policy, `blind`) are filled in. Graph contents (nodes, edges, statements, notes,
  assumptions) were not changed. `data/atlas/raw/README.md` asks for unedited raw files; these
  are not that, which is why they sit here and not under `data/atlas/raw/`.
- **The Claude Banach (blind) closing answers** are summarized in
  `scoring/pair3_banach_scoring.md`; no separate file was saved.
- **Model names were not recorded** (ChatGPT signed out, default model; Claude incognito,
  default model). Send times, and whether Gary's Claude personal preferences were cleared, were
  not recorded either. Two Claude encoders mention "general system instructions" in their
  sessions.
- **One operator fill differs:** for ChatGPT's 0.3.1 Euclid encoding the message gave no
  separate edition, so the encoder left `edition` empty; the operator filled it.
- **Encoding ids repeat across folders** (for example Claude's √2 under 0.3.1 and 0.4.0-draft1
  have the same `encoding_id`). The file names keep them apart.
