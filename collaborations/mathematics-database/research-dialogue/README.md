# Research dialogue

This folder holds **curated contributions** from the ATAP partners (see `AGENTS.md`, "Partners
and lanes"): reviews, arguments, proposals and replies that are worth keeping.

It is **not** a place for raw chat transcripts. A contribution is written up for a reader who
was not in the conversation.

## Each file

- **Name:** `YYYY-MM-DD_<author-system>_<short-topic>.md`, for example
  `2026-12-01_chatgpt_relay-confluence.md`.
- **Header**, at the top of every file:

  ```markdown
  - Author system: ChatGPT | Claude (chat) | Claude Code | Codex | Cursor | Gary
  - Date: YYYY-MM-DD
  - Status: proposal | review | reply | superseded | accepted by Gary (link)
  - Relation to earlier entries: replies to / corrects / extends <file or Issue/PR link>, or "new"
  ```

- **Body:** the contribution itself. It links to records of truth (files on `main`, PRs,
  Issues, ledger entries) rather than pasting them.

## Corrections

**Errors are corrected in later entries, never silently removed.** A later file names the
earlier one it corrects and says what was wrong. The earlier file may get one added line
pointing to the correction, with its status set to `superseded`. Its original text stays
unchanged.

## Decisions

A contribution is not a decision. Only Gary decides. Gary-approved decisions are indexed in
[`DECISIONS.md`](DECISIONS.md), each with a link to its source.

## How it relates to the other records

- **Questions and conjectures** with status and validation plans live in
  [`docs/atlas/DISCOVERY_LEDGER.md`](../../../docs/atlas/DISCOVERY_LEDGER.md). A dialogue file
  can be the *origin* of a ledger entry; the ledger entry then links back to it.
- **Tasks and questions for a specific partner** go in GitHub Issues (template "Task or
  question").
