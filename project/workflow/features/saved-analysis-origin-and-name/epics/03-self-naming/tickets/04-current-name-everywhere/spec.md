# Ticket 04 · The current name everywhere

Feature: `saved-analysis-origin-and-name` · Epic: `03-self-naming` · Size: M · Depends on: `03-self-naming/01-name-an-analysis`

## Read first

- `docs/modules/02-analysis/saved-analysis-origin-and-name/brief.md` (the feature brief; Behaviour, States, Acceptance)
- `/home/andres/Helios/titration/.claude/workflow/features/saved-analysis-origin-and-name/brief.md`, "Decisions from the briefing"
- `AGENTS.md` (rules 1, 2, 9, 13, 20)
- `.agents/skills/ui/SKILL.md`, `.agents/skills/backend/SKILL.md`
- `services/assistant/src/conversation/infrastructure/page-check.ts` lines 51 and 750-770 (the title kept in a turn from the tool's link label)
- `services/titration/Titration.Application/Analyses/CreatePageAnalysis/CreatePageAnalysisHandler.cs` line 54 (`draftPieces.AddBorn`), `Titration.Application/Reports/CreatePageReport/CreatePageReportHandler.cs` line 60
- `apps/web/src/stores/page-analysis.ts`, `apps/web/src/stores/library-list.ts`, `apps/web/src/pages/conversation/AnalysisPanel.tsx`, `ReportPiece.tsx` line 94, `apps/web/src/pages/library/LibraryTable.tsx`

## Requirement

Every place of the product that names an analysis shows the name it has now.

- The row of a Conversation that points at an analysis, and the links to it in the Assistant's turns, show the current name after a reload, whoever renamed it and whenever.
- The line of a report that names its analysis shows the current name.
- The open panel: when a turn of the Assistant ends and the analysis was renamed in it, the header shows the new name without a reload.
- The Library shows the current name the next time it is opened.
- The top bar of the Conversation is the Conversation's name and does not change.

## Acceptance

Observable statements; the validator checks them from the outside.

1. After `NameAnalysis`, a reload of the Conversation shows the new name in the row that points at the analysis, and nowhere the earlier one as the name of that analysis.
2. A report made from the analysis names it by its current name after the analysis is renamed.
3. After a turn in which the Assistant renamed the analysis, the open header shows the new name without a reload.
4. The Conversation's own name in the top bar is the same before and after.

## Constraints

- The name is read from the analysis, not copied again into another store; a copy kept in a turn is display history only and never what a row shows as the analysis's name.
- No new endpoint when an existing read already answers the title.
- Vocabulary of AGENTS.md rule 9: Assistant, Conversation, Organization, Library, playbook.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The Library's table and note, Start, the Assistant's sentences.
- Renaming in the web (`04-rename-by-hand`).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; tests that pin the earlier strings change in this ticket (AGENTS.md rule 20).
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green (and `@helios/ui` when touched).
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
- The Assistant's and titration's `check` and `test` are green when touched.
