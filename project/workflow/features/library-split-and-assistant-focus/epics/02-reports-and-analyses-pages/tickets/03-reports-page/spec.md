# Ticket 03 · The Reports page and the links between the two

Feature: `library-split-and-assistant-focus` · Epic: `02-reports-and-analyses-pages` · Size: M · Depends on: `02-reports-and-analyses-pages/02-analyses-page`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/library-split-and-assistant-focus/brief.md`
- `.agents/skills/ui/SKILL.md`
- `AGENTS.md` rules 2, 9, 10, 13, 20
- `apps/web/src/pages/library/LibraryReportsTable.tsx`, `LibraryReportPage.tsx`, `LibraryAnalysisPage.tsx`, `LibraryAsk.tsx`
- `apps/web/src/pages/conversation/AnalysisUsedIn.tsx` (l.50)
- `apps/web/src/pages/playbooks/PlaybookDetail.tsx` (l.151)
- `apps/web/src/shell/openSavedAnalysis.ts`, `useStartConversation.ts`, `savedVersionLines.ts`
- Boards `Reports*.dc.html`

## Requirement

`/reports` shows the page "Reports", lede "Every report you and your team made, each with the analysis it was made from.", with what the Reports tab of the Library had and no tabs: search ("Search the reports"), the table with "Made from the analysis" (a link to `/analyses/<id>`, plain text when that analysis was deleted), empty, no-result, loading and error states. A search given in the address (from "N reports") is applied on load. Every link in the product that led to `/library…` now leads to `/analyses/<id>` or `/reports/<id>` (AnalysisUsedIn, PlaybookDetail, Start, saved version lines, the Assistant's open links). Move the item pages and the remaining library files out of `pages/library/`; the folder is removed.

## Acceptance

1. /reports lists reports with the analysis each was made from; that name opens the analysis.
2. /reports?q=<name> opens with that search applied.
3. From a conversation, the analysis panel's list of reports opens /reports/<id>.
4. `apps/web/src/pages/library/` no longer exists.

## Constraints

- Follow the boards exactly.
- Vocabulary (AGENTS.md rule 9): Assistant, Conversation, Organization; never chat, mapping, import, sync. The word Library never appears in what a person or the Assistant reads.
- Work in `/home/andres/Helios/titration/.claude/worktrees/library-split-and-assistant-focus` on `feat/library-split-and-assistant-focus`. Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Changing what the item pages show.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; tests that contradict the change are changed or deleted (AGENTS.md rule 20).
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green (and `@helios/ui` when touched).
- No dead code, no commented-out code, no TODOs, no comment that repeats the code. No test of colours, borders or CSS classes.
- Nothing committed; the report lists the files touched.
