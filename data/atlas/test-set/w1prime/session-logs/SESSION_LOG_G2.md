# G2 (e-irrational, Fourier, CLP-2) — session log and exclusions

Written 2026-12-24 before any W1′ result for G2 was computed or read (pre-registration §6c).

Source given to both encoders (identical message, messages/G2_message.txt, 480 lines, 20,778 chars):
ENCODER_PACKET.md 0.4.0 (blob caec2149…) + operator lines (statement "The number e is irrational.";
scope target the conclusion; citation and edition on separate lines) + CLP-2 (typeset Friday 16th
August, 2024) §3.7.4.1 "Proof 1", lines 35283–35422 of Gary's text extraction of the PDF
(clp_2_ic_text.pdf.txt, sha256 055ff305…), CRLF removed, otherwise verbatim, including mis-encoded
symbols (ÿ for Σ, ă for <, …) and the page residue "385" and running header.

## Run 1 — Claude
- Session: claude.ai, brand-new chat, Claude incognito on (screenshot 23:07 UTC: "You're incognito",
  claude.ai/new?incognito=true), no project selected. Model shown: Opus 5.6, Medium, Auto.
- Personal preferences: removed by Gary before the run (his words).
- Memory: off (incognito). Web search: no switch found in incognito; fallback per OPERATOR_GUIDE §1
  (packet forbids look-ups; question 2 lists them). File retrieval: none attached.
- Sent: 2026-12-24 6:08 PM ET (23:08 UTC), Gary's words. Packet: ENCODER_PACKET 0.4.0.
- Repairs: none. Validation (gen_mermaid schema_errors + check_bundle, jsonschema 4.26.0): passed.
- Declaration: no project material (general familiarity with the proof from training); look-ups none.
  → blind: true. encoding_id e-irrational.fourier-series.enc1.
- Raw: pasted by Gary into Claude Duet; his paste held the JSON twice (bare, then the whole reply);
  the whole reply is saved once. Transcribed from the paste, so not guaranteed byte-for-byte.

## Run 2 — ChatGPT
- Session: chatgpt.com, brand-new temporary chat, in a browser incognito window, signed in.
  Model shown: ChatGPT 6.3 Astra Light; mode "Instant" (screenshot 23:29 UTC).
- Memory and personalization: turned off (Gary's words). Web search: not enabled; it is an opt-in
  tool in the "+" menu with no separate off switch (screenshot). File retrieval: none attached.
- Sent: 2026-12-24 6:19 PM ET (23:19 UTC), Gary's words. Packet: ENCODER_PACKET 0.4.0.
- Repairs: none. Validation: passed.
- Declaration: no; look-ups none. → blind: true. encoding_id e-irrational.fourier.enc1.
- Raw: the whole reply pasted once by Gary; transcribed, not guaranteed byte-for-byte.

## Exclusions
None. Both runs are the first eligible encoding of G2 in their model family (§6c), so both count.
