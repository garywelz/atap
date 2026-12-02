# Dry runs: rehearsals, NOT atlas data

Everything in this folder is a **rehearsal**: a test of the encoder packet, the operator setup,
or the conversion steps, run on a proof chosen for practice (Gary, 2026-12-02).

- **Not atlas data.** No file here is an atlas encoding, counts in any test or comparison, or
  may be cited as a result.
- **Never profile these as atlas data.** Do not run `scripts/atlas/atlas_profile.py` on them to
  produce atlas profiles, and do not copy them into the atlas.
  - If a converted dry-run bundle is kept, set each encoding's `status` to `"example"` and say
    "dry run, not atlas data" in its `notes`.
  - If its output is profiled to test the tools, keep that profile here too, never under
    `data/atlas/profiles/`.
- **What to keep:** the raw output (unedited), the session record (session type, model, date,
  packet version, exact input), and a short note of what the rehearsal showed. Findings that
  change the packet or the protocol go in the discovery ledger or the research dialogue.
- **Naming:** `<YYYY-MM-DD>_<short-topic>_<session>.txt`, for example
  `2026-12-02_sqrt2_claude-incognito.txt`.
