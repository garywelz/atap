# AGENTS.md — atap

Read by every agent that works in this repo: Claude Code (via `CLAUDE.md`), Cursor (local
and Cursor Projects), Claude (chat), ChatGPT and OpenAI Codex. See **Partners and lanes**
below. This file holds only pointers and facts specific to this repo. **Everything shared lives in one place:**
https://raw.githubusercontent.com/garywelz/copernicus-web/main/governance/AGENT_ROLES.md

## Before you do anything

Fetch these live, with plain fetches (no cache-busters). GitHub wins over any uploaded,
remembered, or pasted copy.

- Agent roles, lanes, session rules, repo↔Space map: https://raw.githubusercontent.com/garywelz/copernicus-web/main/governance/AGENT_ROLES.md
- Constitution: https://raw.githubusercontent.com/garywelz/copernicus-web/main/governance/CONSTITUTION.md
- Bulletin (read the newest entries): https://raw.githubusercontent.com/garywelz/copernicus-web/main/governance/BULLETIN.md

Then follow the **Session rules** and your lane in `AGENT_ROLES.md`, and report in its
four-section format. If this repo has `docs/GOVERNANCE_LOCAL.md`, read it too: it may add
to or tighten the shared rules, never loosen their invariants
(`governance/ENGINE_ONBOARDING.md` §3).

## The floor — holds even if the fetch fails

1. Propose before executing; Gary approves significant changes first.
2. Never force-push or rewrite history; no autonomous or triggered run pushes to `main`.
3. Never print credential-shaped files in full; if one reaches output, say so at once.

*(Deliberately duplicated in every repo's `AGENTS.md`; canonical text is in
`AGENT_ROLES.md` → Session rules. Change it there first.)*

## Partners and lanes

Six partners work on ATAP. Gary approved GitHub as their shared message board on 2026-11-30.
Gemini may join later if the partners agree.

| Partner | Lane |
|---|---|
| **Claude (chat)** | Research design, hypotheses, source search, and drafting task blocks. Reads the repo; does not write to it. |
| **ChatGPT** | Design and mathematics review. |
| **Claude Code** | Tool building; Core-lane infrastructure. |
| **OpenAI Codex** | Independent code review; tasks Gary assigns. |
| **Cursor (local)** | Local execution and verification on Gary's desktop: running the atlas tools and reproducing results. Its suite-wide lane and autonomy limits are defined in copernicus-web `governance/AGENT_ROLES.md` and take precedence over this file. |
| **Gary** | All merges and decisions. |

**Rules:**

1. **One partner per file area at a time.** Claim an area by opening or taking an Issue
   labeled `for:<partner>` before working in it.
2. **Every change goes through a draft PR.** No direct pushes to `main`.
3. **Cross-review.** Each PR is reviewed by a partner other than its author before Gary merges
   it.
4. **No merges without Gary's explicit approval.**
5. **Never force-push.**

**Hard rule on blinding.** No partner with repo access may act as a blind encoder. Blind
encoders are fresh sessions with no repo access. They are given only
`docs/atlas/ENCODING_PROTOCOL.md` and the cited source.

**Message board.**

- **Issues:** use the "Task or question" Issue template for tasks and questions.
  - `for:<partner>` addresses a partner.
  - `needs:gary` marks a decision or approval only Gary can give.
  - `decision` and `finding` mark the record type.
- **Research dialogue:** curated contributions go in
  `collaborations/mathematics-database/research-dialogue/`.
- **Decisions:** Gary-approved decisions are indexed in that folder's `DECISIONS.md`.

## This repo

- **The ATAP engine** — axiomatic theories, algorithms, and proofs as dependency graphs.
  Live frontier: whether the algorithm-capsule regularity is real or a selection
  artifact (n=3). Focus file: `docs/research_focus.json`.
- Holds papers, the focus file, and docs (Reorg Plan, Option B). Deploy-coupled math
  content stays in `copernicus-web`; `math_processes` in Firestore is ATAP data operated
  by Core.
- arXiv acquisition has failed with 429s/timeouts before; treat an empty arXiv result
  as an instrument question first.
