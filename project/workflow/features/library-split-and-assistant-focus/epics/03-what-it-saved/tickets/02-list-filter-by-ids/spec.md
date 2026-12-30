# Ticket 02 · Assistant: the conversation list can keep or drop a set of ids

Feature: `library-split-and-assistant-focus` · Epic: `03-what-it-saved` · Size: M · Depends on: none

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/library-split-and-assistant-focus/brief.md`
- `.agents/skills/backend/SKILL.md`
- `services/assistant` conversation list endpoint (GET /api/assistant/conversations, cursor pages)
- `apps/web/src/services/assistant/index.ts` (l.36 `listConversations`), `listConversations.test.ts`

## Requirement

The conversation list accepts, besides its current search, date range and waiting filters, a set of conversation ids with a mode: only these, or all but these. Cursor paging and counts work with it, so the filter applies to the whole list and not only to loaded rows. The set may be large, so it travels in a body: `POST /conversations/search` with `{"ids":["…"],"mode":"only"|"except", …the same search, date range, waiting, cursor and limit the GET takes}` answers exactly like `GET /conversations`. Existing callers of the GET keep working unchanged.

## Acceptance

1. With mode only and two ids, the list returns those two conversations, paged as usual.
2. With mode except, the list returns every other conversation.
3. Without the set, the list is as before.

## Constraints

- Organization scoping as today.
- No new dependency on titration from the assistant service.
- Work in `/home/andres/Helios/titration/.claude/worktrees/library-split-and-assistant-focus` on `feat/library-split-and-assistant-focus`. Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The web app.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; tests that contradict the change are changed or deleted (AGENTS.md rule 20).
- The workspace's check and test commands from its README are green.
- Structured logs with ids, no protected health information, no secrets.
- No dead code, no commented-out code, no TODOs.
- Nothing committed; the report lists the files touched.
