# Operator guide: running a blind encoding

This guide is for **whoever runs an encoder** (Gary, or a partner acting for him). It is **not
given to the encoder**. The encoder receives only [`ENCODER_PACKET.md`](ENCODER_PACKET.md) and
the source text.

**History of this guide:**

- **2026-12-01:** §1 moved here from `ENCODING_PROTOCOL.md` §1a, and §2 and §3 were added for
  the session rules (ledger L-016).
- **2026-12-24:** packet 0.4.0; two operator rules added after calibration (ledger L-020).
- **2026-12-02:** updated after dry run 1 and Codex's review of PR #13 (ledger L-017):
  - the source is never a URL alone;
  - every encoding starts in a brand-new chat, and repairs are made in that same chat;
  - the session log has fuller fields;
  - the operator fills the metadata after the run.

## 1. Blinding and exposure (formerly protocol §1a)

This repo is public, so blinding is a question of retrieval, not only of repo access (ledger
L-015; Gary, 2026-11-30).

- **No partner with repo access may be a blind encoder.** Use a fresh session (§2).
- **Disable retrieval.** Run the encoder session with web search, browsing and file retrieval
  disabled.
- **Inputs.** Give it only the encoder packet and the cited source.
  - The source is **always pasted text or an attached file, in the same message as the
    packet**, never a URL alone.
  - A URL cannot be read with retrieval disabled, and the packet forbids look-ups (Codex
    review of PR #13, 2026-12-02).
- **If retrieval cannot be disabled,** the brief must forbid any lookup beyond the source text
  supplied, and the encoder must list every retrieval it made.
- **Declaration.** At the end, the encoder states whether it saw any ATAP material: the repo,
  prior encodings, hypotheses or discussion. The packet's closing section asks for this.
- **Exposure rule.** If exposure occurred or cannot be ruled out:
  - record the encoding with `blind: false` and a note in `notes` saying what was seen;
  - it may still enter the atlas as exploratory data, but **it does not count in the waist
    test**;
  - make a fresh blind encoding to replace it.

## 2. Setting up the session (ledgers L-016, L-017)

- **Each encoding starts in a brand-new chat.**
  - Never start an encoding in a chat that has been used before, whether for another encoding
    or for anything else. Dry run 1 ran in a reused chat, and its earlier exchange showed the
    packet's GitHub URL.
  - **Repairs stay in the same chat.** If the encoder's output needs a repair (for example, it
    fails validation), the repair request is made **in that same chat**, and the session log
    records it (§3).
  - **Restarting.** Starting the whole encoding over is a new encoding, and it begins in another
    brand-new chat.
- **Use a memory-off session,** so no memory of this project reaches the encoder:
  - **Claude:** an **incognito** chat;
  - **ChatGPT:** a **non-personalized temporary chat.** Temporary chats are non-personalized by
    default but can be personalized. **Check that personalization is off before pasting.** In dry
    run 2, run in a temporary chat, the encoder reported prior project context (ledger L-019).
    Whether that chat was personalized was not checked, so how the context reached it is
    unverified; this check closes one possible route.
  - in both cases, **memory off, and web search, browsing and file retrieval off**;
  - **record the choice in the session log:** incognito, or non-personalized temporary chat,
    and how personalization was checked.

  Do not use a project, workspace, or custom instructions that mention this work.
- **Account personal preferences and custom instructions** can still reach the encoder; in dry
  run 1, the account's personal preferences were visible. Check what they contain before the
  run. Record them in the session log (§3), and remove anything about this project.
- **One message, two parts:**
  - the full text of `ENCODER_PACKET.md`, pasted inline as it stands in the repo;
  - the **source text** (the proof from the cited edition and pages), pasted or attached.

  Add only, in neutral words:
  - the theorem statement;
  - the citation and edition;
  - the scope target. That is the conclusion, unless you request a lemma-only scope; then name
    the designated lemma.

  Add nothing about the research, the other arguments, or what the results are expected to
  show.
- **Name the citation and the edition on separate lines (2026-12-24, calibration).** An encoder
  left `edition` empty when the message gave only a combined citation, and the record failed the
  schema.
- **One brand-new chat per encoding (2026-12-24, calibration).** Never reuse a chat, even for the
  same proof, and check that the right file is pasted: in calibration, a reused chat exposed the
  encoder to another encoding, and once the √2 file went into the chat meant for Euclid.
- **For double encoding,** run the second encoder in a different model family, with the same
  inputs and the same setup.

## 3. Recording the session and finishing the record

- **Session log.** Record, for every run:
  - session type (Claude incognito, or ChatGPT non-personalized temporary chat), and how
    personalization was checked;
  - model (exact name and version, if shown);
  - date;
  - memory setting;
  - web search and browsing setting;
  - file-retrieval setting;
  - whether **account personal preferences or custom instructions** were visible to the
    encoder, and **what they contain**;
  - packet version (`ENCODER_PACKET 0.4.0`);
  - exactly what source text was given;
  - any fallback used. For example: retrieval could not be disabled, so the brief forbade
    look-ups;
  - **every repair request** made in the chat: what was asked and why.
- **Save the raw output unedited, before any conversion:** the full response, including the JSON
  and the three closing answers. Keep it exactly as returned (Gary, 2026-12-02):
  - **Encodings** go in **`data/atlas/raw/`**, named `<encoding_id>.<YYYY-MM-DD>.txt` (see
    [`data/atlas/raw/README.md`](../../data/atlas/raw/README.md)).
  - **Dry runs** go in **`data/atlas/raw/dry-runs/`**. They are rehearsals, **not atlas data**,
    and must **never be profiled as atlas data**. `scripts/atlas/atlas_profile.py` refuses any
    input under that folder. See
    [`data/atlas/raw/dry-runs/README.md`](../../data/atlas/raw/dry-runs/README.md).
- **Fill the metadata after the run.** The encoder leaves these empty, and the operator fills
  them from the session log and the source:
  - the `encoder` fields (`model_family`, `model`, `prompt_version`, `date`);
  - the source's `pages` and `url`;
  - the source's `public_domain` status;
  - the argument's `text_policy`: `citation-only` for anything in copyright;
    `public-domain-text` only for public-domain sources;
  - the encoding's `blind` field (v0.3.0: the encoder leaves it empty). Set it after reading the
    encoder's exposure declaration, applying the exposure rule (§1). Set it `true` only if the
    session was clean.
- **Then convert:**
  1. Copy the JSON into an atlas file.
  2. Check that `blind` has been set from the encoder's declaration and the exposure rule (§1).
  3. Run `python scripts/atlas/gen_mermaid.py FILE.json`, which validates before rendering.

  If the JSON fails validation, record the failure.
  - Make the repair request in the **same chat** (§2), and record it in the session log.
  - Save **every** raw response, the original and each repair, as separate files.
  - Never repair the graph's content yourself. Only obvious syntax fixes are allowed, and you
    note them.
  - If the encoding has to be restarted rather than repaired, start a brand-new chat; that is a
    new encoding.
- **Reviews** are added later, as `pi_informed_review` and `blinded_independent_review`.
