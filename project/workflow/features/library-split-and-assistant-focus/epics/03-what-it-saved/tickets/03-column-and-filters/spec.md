# Ticket 03 · Conversations: What it saved and its filters

Feature: `library-split-and-assistant-focus` · Epic: `03-what-it-saved` · Size: M · Depends on: `03-what-it-saved/01-saved-by-conversation`, `03-what-it-saved/02-list-filter-by-ids`, `02-reports-and-analyses-pages/03-reports-page`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/library-split-and-assistant-focus/brief.md`
- `.agents/skills/ui/SKILL.md`
- `AGENTS.md` rules 2, 9, 10, 13, 20
- `apps/web/src/pages/conversations/ConversationsTable.tsx` (l.57 empty cell)
- `apps/web/src/pages/conversations/ConversationsPage.tsx` (l.95 disabled filters)
- `apps/web/src/stores/conversation-list.ts`
- Board `Conversations-Later.dc.html` (S15)
- `docs/modules/00-shell/conversations-page/brief.md`
- `ConversationsFilters.test.tsx`, `ConversationsStates.test.tsx`

## Requirement

The "What it saved" cell lists, for each row, every analysis and report the conversation saved, by name with its kind icon, in the order saved, each a link to `/analyses/<id>` or `/reports/<id>`, as the board draws (`cv-made`); a conversation with nothing reads "Nothing saved" in the quiet style. The cells of the rows in view come from one titration read per loaded page of rows, never one per row; a failed read leaves the cells empty and does not break the list (the list stays usable). The filters Saved something and Nothing saved are enabled: choosing one asks titration for the ids that saved something and passes them to the conversation list with mode only or except, so the filter covers the whole list; choosing it again (or All) clears it.

## Acceptance

1. A conversation that saved an analysis and a report shows both names; clicking one opens it.
2. A conversation that saved nothing reads Nothing saved.
3. Saved something and Nothing saved filter the whole list, also rows not yet loaded.

## Constraints

- Follow the board exactly.
- Vocabulary (AGENTS.md rule 9): Assistant, Conversation, Organization; never chat, mapping, import, sync. The word Library never appears in what a person or the Assistant reads.
- Work in `/home/andres/Helios/titration/.claude/worktrees/library-split-and-assistant-focus` on `feat/library-split-and-assistant-focus`. Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- New columns.
- Changing the conversation list's other filters.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; tests that contradict the change are changed or deleted (AGENTS.md rule 20).
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green (and `@helios/ui` when touched).
- No dead code, no commented-out code, no TODOs, no comment that repeats the code. No test of colours, borders or CSS classes.
- Nothing committed; the report lists the files touched.
