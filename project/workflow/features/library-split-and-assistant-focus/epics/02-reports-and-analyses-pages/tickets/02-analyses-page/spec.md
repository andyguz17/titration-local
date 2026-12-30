# Ticket 02 · The Analyses page

Feature: `library-split-and-assistant-focus` · Epic: `02-reports-and-analyses-pages` · Size: M · Depends on: `02-reports-and-analyses-pages/01-menu-and-routes`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/library-split-and-assistant-focus/brief.md`
- `.agents/skills/ui/SKILL.md`
- `AGENTS.md` rules 2, 9, 10, 13, 20
- `apps/web/src/pages/library/` (LibraryPage, LibraryAnalysesTable, LibraryStates, libraryRows, stores/library-list.ts)
- Boards `Analyses*.dc.html` (after 01-design/01-boards)
- `docs/design/modules/11-library/brief.md` (after 01-design/02-docs)

## Requirement

`/analyses` shows the page "Analyses", lede "Every analysis you and your team saved.", with what the Analyses tab of the Library had and nothing of the tabs: By playbook / By date, search ("Search the analyses", by name, playbook or person), the table (Analysis, Version, Reports, Data as of, Owner, Updated), playbook groups that fold, and the empty, no-result, loading and error states as drawn. The Reports cell keeps "None" or "N reports"; clicking "N reports" opens `/reports` with the search filled with the analysis's name (the Reports page reads it from the address, e.g. `?q=`). Names open `/analyses/<id>`. Move the code out of `pages/library/` into `pages/analyses/` (or a name the ui skill prefers) so no file or component is named Library.

## Acceptance

1. /analyses lists saved analyses grouped by playbook; By date lists them newest first.
2. Search narrows the rows; a search with no match shows the no-result state.
3. "1 report" opens /reports with the analysis's name in the search.
4. With no saved analysis the empty state shows.

## Constraints

- Follow the boards exactly (rule 21).
- Vocabulary (AGENTS.md rule 9): Assistant, Conversation, Organization; never chat, mapping, import, sync. The word Library never appears in what a person or the Assistant reads.
- No visible cap on rows (virtualize, as the Library did).
- Work in `/home/andres/Helios/titration/.claude/worktrees/library-split-and-assistant-focus` on `feat/library-split-and-assistant-focus`. Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The Reports page (03).
- New columns or filters.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; tests that contradict the change are changed or deleted (AGENTS.md rule 20).
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green (and `@helios/ui` when touched).
- No dead code, no commented-out code, no TODOs, no comment that repeats the code. No test of colours, borders or CSS classes.
- Nothing committed; the report lists the files touched.
