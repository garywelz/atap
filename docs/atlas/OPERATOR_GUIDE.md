# Operator guide: running a blind encoding

This guide is for **whoever runs an encoder** (Gary, or a partner acting for him). It is **not
given to the encoder**. The encoder receives only [`ENCODER_PACKET.md`](ENCODER_PACKET.md) and
the source text.

The rules in §1 moved here unchanged from `ENCODING_PROTOCOL.md` §1a (2026-12-01). §2 and §3
add the session rules from ledger L-016.

## 1. Blinding and exposure (formerly protocol §1a)

This repo is public, so blinding is a question of retrieval, not only of repo access (ledger
L-015; Gary, 2026-11-30).

- **No partner with repo access may be a blind encoder.** Use a fresh session.
- **Disable retrieval.** Run the encoder session with web search, browsing and file retrieval
  disabled.
- **Inputs.** Give it only the encoder packet and the cited source, as a file or one named URL.
- **If retrieval cannot be disabled,** the brief must forbid any lookup beyond the cited source,
  and the encoder must list every retrieval it made.
- **Declaration.** At the end, the encoder states whether it saw any ATAP material: the repo,
  prior encodings, hypotheses or discussion. The packet's closing section asks for this.
- **Exposure rule.** If exposure occurred or cannot be ruled out:
  - record the encoding with `blind: false` and a note in `notes` saying what was seen;
  - it may still enter the atlas as exploratory data, but **it does not count in the waist
    test**;
  - make a fresh blind encoding to replace it.

## 2. Setting up the session (ledger L-016)

- **Use a memory-off session,** so no memory of this project reaches the encoder:
  - **Claude:** an **incognito** chat;
  - **ChatGPT:** a **temporary chat**;
  - in both cases, **memory off and web search off**.

  Do not use a project, workspace, or custom instructions that mention this work.
- **Give it only two things:** `ENCODER_PACKET.md`, pasted or attached as it stands in the repo,
  and the **source text**.
  - Source text means the proof from the cited edition and pages, or one named URL if the
    session cannot take the text.
  - Add the theorem statement, citation and any designated lemma target, in neutral words.
  - Add nothing about the research, the other arguments, or what the results are expected to
    show.
- **For double encoding,** run the second encoder in a different model family, with the same
  inputs and the same setup.

## 3. Recording the session

- **Record:**
  - the **session type** (Claude incognito, or ChatGPT temporary chat);
  - the **model** (exact name and version, if shown);
  - the **date**;
  - whether memory and web search were confirmed off;
  - the packet version (`ENCODER_PACKET 0.1.0`);
  - exactly what source text or URL was given.
- **Save the raw output unedited, before any conversion:** the full response, including the JSON
  and the three closing answers. Keep it exactly as returned (Gary, 2026-12-02):
  - **Encodings** go in **`data/atlas/raw/`**, named `<encoding_id>.<YYYY-MM-DD>.txt` (see
    [`data/atlas/raw/README.md`](../../data/atlas/raw/README.md)).
  - **Dry runs** go in **`data/atlas/raw/dry-runs/`**. They are rehearsals, **not atlas data**,
    and must **never be profiled as atlas data** (see
    [`data/atlas/raw/dry-runs/README.md`](../../data/atlas/raw/dry-runs/README.md)).
- **Then convert:**
  1. Copy the JSON into an atlas file.
  2. Complete the `encoder` block (model family, model, `prompt_version`, `date`) from your
     session record.
  3. Set `blind` from the encoder's declaration and the exposure rule (§1).
  4. Run `python scripts/atlas/gen_mermaid.py FILE.json`, which validates before rendering.

  If the JSON fails validation, record the failure. Ask the same encoder to fix it in the same
  session if possible, and keep both raw outputs. Never repair the graph's content yourself;
  only obvious syntax fixes are allowed, and note them.
- **Reviews** are added later, as `pi_informed_review` and `blinded_independent_review`.
