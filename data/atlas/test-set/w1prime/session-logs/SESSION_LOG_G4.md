# G4 (lambda fixed point, Open Logic §41.12) — session log and exclusions

Source given to both encoders (identical message, messages/G4_message.txt, 364 lines): ENCODER_PACKET.md
0.4.0 + operator lines (statement "For every lambda term g there is a lambda term k such that k is
beta-equivalent to gk."; scope target the conclusion; citation and edition on separate lines) +
§41.12 text from pdftotext of Gary's PDF, Release 26.12, revision 8d13b50 (2026-12-22; sha256 a63a5f17…),
verbatim. The prompt names revision 2e19d09 (INVENTORY) by Gary's decision (2026-12-24, 6:51 PM ET):
the section's source file content/lambda-calculus/introduction/fixed-point-combinator.tex is the same
git blob (dff80dcf…) at 2e19d09 and 8d13b50, checked in the public OpenLogicProject/openlogic repo.
Page: printed p. 629 in 8d13b50 (INVENTORY gives PDF p. 633 for 2e19d09).

## Run 1 — Claude
- Same setup as G2 (Gary's words): claude.ai incognito, brand-new chat, no project, personal
  preferences removed, Opus 5.6 Medium; no web-search switch (OPERATOR_GUIDE §1 fallback).
- Sent: about 8:00 PM ET 2026-12-24 (about 01:00 UTC 2026-12-25), Gary's words. Packet 0.4.0.
- Repairs: none. Validation passed (schema + bundle).
- Declaration: no project material (standard result known from training); look-ups none → blind true.
  encoding_id lambda-fixed-point.self-application.enc1.
- Packet behaviour to list with the results: the encoder omitted the Curry and Turing combinator
  passages as not supporting the conclusion (judgment call, scored as delivered).
- Raw: pasted by Gary, transcribed; not guaranteed byte-for-byte.

## Run 2 — ChatGPT
- Session: chatgpt.com SIGNED OUT, in a browser incognito window, brand-new chat (Gary's words,
  2026-12-25 01:31 UTC). NOT the "non-personalized temporary chat" that OPERATOR_GUIDE §2 names:
  a departure from §3b / guide §2, handled under pre-registration §9 (amendment pending Gary).
- Model: not shown when signed out; recorded as unknown.
- Memory/personalization: none (signed out). Web search: not enabled. Files: none.
- Sent: about 01:29-01:30 UTC 2026-12-25 (Gary: he pastes each result as soon as it arrives, so the
  run is 1-2 minutes before his message at 01:31 UTC). Packet 0.4.0.
- Repairs: none. Validation passed.
- Declaration: no; look-ups none → blind true. encoding_id fixed-point-combinator.direct-construction.enc1.
- Packet behaviour: no definition premises (the encoder chose not to add beta-reduction as a premise);
  also omitted the Curry and Turing passages.
- Raw: pasted by Gary (fence label "json" on its own line kept), transcribed.

## Run 3 — ChatGPT rerun (counts in place of run 2)
- Session: chatgpt.com, signed in (model name shown), brand-new chat in a browser incognito window,
  personalization off (Gary's words); temporary chat as instructed (Gary did not restate it).
  Model shown: ChatGPT 6.3 Astra Light. Web search not enabled.
- Sent: 8:45 PM ET 2026-12-24 (01:45 UTC 2026-12-25), Gary's words. Packet 0.4.0. Identical message.
- Repairs: none. Validation passed.
- Declaration: no; look-ups none → blind true. encoding_id lambda-fixed-point.diagonal.enc1.
- Packet behaviour: also omitted the Curry and Turing passages; added a theorem_condition premise.
- Raw: pasted by Gary, transcribed.

## Exclusions
- 2026-12-25 01:42 UTC (Gary's decision, "Rerun counts"), logged BEFORE any G4 W1′ result was computed
  or read: the signed-out ChatGPT run (fixed-point-combinator.direct-construction.enc1, records/
  g4.chatgpt.json, raw/G4.chatgpt.reply_as_pasted.txt) is EXCLUDED from the count. Reason: session type
  was not the one OPERATOR_GUIDE §2 names (signed-out window instead of a non-personalized temporary
  chat; model name not recorded). It is kept and reported separately as exploratory data.
- Replacement: a ChatGPT rerun of the identical G4 message in a brand-new signed-in temporary chat
  (memory and personalization off) counts in its place.
- This exclusion is not one of the grounds §6b/§6c list, so it is a deviation under §9 and needs a
  dated §10 amendment with a ledger entry; Gary chose to write that amendment later.
