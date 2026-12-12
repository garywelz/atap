# AGENTS.md — atap

Read by every agent that works in this repo: Claude Code (via `CLAUDE.md`), Cursor (local
and Cursor Projects), Claude (chat), ChatGPT and OpenAI Codex. See **Partners and lanes**
below. This file holds only pointers and facts specific to this repo. **Everything shared lives in one place:**
https://raw.githubusercontent.com/garywelz/copernicus-governance/main/governance/AGENT_ROLES.md

## Before you do anything

Fetch these live, with plain fetches (no cache-busters). GitHub wins over any uploaded,
remembered, or pasted copy.

- Agent roles, lanes, session rules, repo↔Space map: https://raw.githubusercontent.com/garywelz/copernicus-governance/main/governance/AGENT_ROLES.md
- Constitution: https://raw.githubusercontent.com/garywelz/copernicus-governance/main/governance/CONSTITUTION.md
- Bulletin (read the newest entries): https://raw.githubusercontent.com/garywelz/copernicus-governance/main/governance/BULLETIN.md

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

**Scope of these lanes.** The lanes below are **ATAP-specific**. Suite-wide lanes and autonomy
limits are governed by copernicus-web `governance/AGENT_ROLES.md`. **Where the two conflict,
`AGENT_ROLES.md` wins**, for every partner.

| Partner | ATAP lane |
|---|---|
| **Claude (chat)** | Research design, hypotheses, source search, and drafting task blocks. Reads the repo; does not write to it. |
| **ChatGPT** | Design and mathematics review. |
| **Claude Code** | The suite's primary coding agent (`AGENT_ROLES.md` v2.11). Tool building in this repo (`scripts/atlas/`, docs and data formats), and Core-lane infrastructure work *for ATAP* (for example the legacy archive). Suite infrastructure that `AGENT_ROLES.md` assigns to Cursor, such as Jetson, cron and pipelines, stays with Cursor. |
| **OpenAI Codex** | Independent code review; tasks Gary assigns. |
| **Cursor (local)** | Publishing: preparing files for preprint servers and journals (`AGENT_ROLES.md` v2.11). Local execution and verification on Gary's desktop: running the atlas tools and reproducing results. |
| **Cursor Projects (cloud coordinator)** | The Cursor lane on a Cursor cloud machine, under `AGENT_ROLES.md` → *Cursor Projects* → *Starting autonomy*, which controls. **Recurring or trigger-started runs are read-only and report:** "Recurring or trigger-started runs are limited to this tier" (read-only work only). **Draft PRs come only from attended sessions,** never from a triggered run. Anything left running only observes and reports (session rule 21). The cloud coordinator is not on Gary's desktop; local execution and verification belong to Cursor (local). |
| **Gary** | All decisions. Merges: see rule 4. |

**Rules:**

1. **One partner per file area at a time.** Claim, release and settle areas as described under
   "File-area claims" below. Check for an active overlapping claim before editing.
2. **Every change goes through a draft PR.** No direct pushes to `main`.
3. **Cross-review.** Each PR is reviewed by a partner other than its author before it is merged
   (exception: rule 6).
4. **Who can merge.** Only Gary merges, or a partner acting on Gary's explicit go-ahead *for
   that named PR*, with the go-ahead quoted in a PR comment (suite governance rule 19). No other
   merges.
5. **Never force-push.**
6. **Documentation-only fixes.** Documentation-only fixes (no code, data, schema, protocol or
   rule changes) may be merged by Gary without cross-review; the PR must say so in its first line.
   - **Where it is declared:** the first line of the PR *description* (body) reads exactly:
     `Documentation-only fix (AGENTS.md rule 6): no code, data, schema, protocol or rule changes.`
   - **It applies to the final diff.** If any later commit adds a code, data, schema, protocol or
     rule change, the exception lapses, the author removes that first line, and cross-review is
     required again before merging.

   (Gary, 2026-11-30; rule changes excluded, and the declaration and lapse clarified, on the
   same date.)

**File-area claims.**

- **Claim** an area by assigning yourself the Issue or by commenting `claiming <area>` on it.
  Name the partner and the paths or globs covered. Several agents may post through Gary's
  account, so an assignment alone does not identify who holds the claim.
- **Release** it by closing the Issue or commenting `releasing <area>`.
- **Lapse:** a claim with no activity for 7 days lapses.
- **Overlaps:** Gary settles overlapping claims.

**Blinding (hard rule).**

- **No partner with repo access may be a blind encoder.**
- **Retrieval.** A blind encoder session must run with web search, browsing and file retrieval
  disabled, in a memory-off session (Claude incognito, or a ChatGPT temporary chat). It
  receives only `docs/atlas/ENCODER_PACKET.md` and the source as pasted text or an attached
  file, in one message. Never a URL alone.
  - If the tool cannot disable retrieval, the brief forbids any lookup beyond the cited source,
    and the encoder must list every retrieval it made.
  - This repo is public, so without these limits an encoder could find the hypotheses, earlier
    encodings and results by searching.
- **Declaration.** At the end, the encoder states whether it saw any ATAP material (repo, prior
  encodings, hypotheses, discussion).
- **Exposure rule.** If exposure occurred or cannot be ruled out:
  - the encoding is recorded with `blind: false` and a note saying what was seen;
  - it may still enter the atlas as exploratory data, but it does not count in the waist test;
  - a fresh blind encoding is made to replace it.

The same rule, addressed to the person running an encoding, is in
`docs/atlas/OPERATOR_GUIDE.md` §1 (formerly `ENCODING_PROTOCOL.md` §1a). The encoder's own
instructions are in `docs/atlas/ENCODER_PACKET.md`. Background: ledger entries L-015 and L-016.

**Message board.**

- **Issues:** use the "Task or question" Issue template for tasks and questions.
  - **Labels:** the partner who files an Issue applies the `for:<partner>` label(s). If the
    filer cannot apply labels (public contributors have no triage access), Gary or the repo
    maintainer applies them. Gary or the repo maintainer corrects mislabels.
  - **Several recipients:** choosing several recipients only routes the message. It does not
    create several owners; ownership is a claim, as above.
  - **Items for Gary:** there is no `for:gary` label. A decision or approval only Gary can give
    is labeled `needs:gary`.
  - **Record type:** `decision` and `finding` mark it.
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
