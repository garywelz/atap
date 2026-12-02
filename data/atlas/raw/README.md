# Raw encoder outputs

This folder holds **raw encoder outputs, saved unedited** before any conversion: the encoder's
full response, including its JSON and its closing answers (Gary, 2026-12-02). See
[`docs/atlas/OPERATOR_GUIDE.md`](../../../docs/atlas/OPERATOR_GUIDE.md) §3.

- **One file per encoder session,** named `<encoding_id>.<YYYY-MM-DD>.txt`. If the same session
  is asked to fix its output, save each response as a separate file, adding `.r2`, `.r3` and so
  on to the name.
- **Never edit a raw file.** The converted atlas record is a separate file. It is validated with
  `scripts/atlas/gen_mermaid.py`, and its `encoder` block carries the session record.
- **Dry runs** (rehearsals that are not atlas data) go in [`dry-runs/`](dry-runs/), never here.
