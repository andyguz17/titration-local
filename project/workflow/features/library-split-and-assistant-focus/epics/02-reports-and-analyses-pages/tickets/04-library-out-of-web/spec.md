# Ticket 04 · No Library in the web app's words; the button is Save

Feature: `library-split-and-assistant-focus` · Epic: `02-reports-and-analyses-pages` · Size: M · Depends on: `02-reports-and-analyses-pages/03-reports-page`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/library-split-and-assistant-focus/brief.md`
- `.agents/skills/ui/SKILL.md`
- `AGENTS.md` rules 2, 9, 10, 13, 20
- `apps/web/src/shell/controlWords.ts` (`SAVE_TO_LIBRARY`)
- `apps/web/src/pages/conversation/` (AnalysisPanel l.86, useSaveToLibrary, recordSaved, ReportPanel, ReportPaper, knownName, savedSubtitle, SaveFailure, ConversationComposer, useCreateReport, AnalysisVersionLine, StartPlaybooks, ArtifactPanelParts)
- `apps/web/src/stores/` (page-analysis, saved-versions, documents)
- `apps/web/src/pages/conversations/ConversationsPage.tsx`, `apps/web/src/pages/playbooks/rows.ts`
- `packages/ui` (`table-name.tsx`, `table.tsx` density `library`, `artifact-header.tsx`, the `library.svg` icon, README)

## Requirement

No screen, message, label, tooltip, aria-label or error text of the web app or `@helios/ui` says Library. The button "Save to Library" reads "Save" (its saving, saved and failed states follow: e.g. "Saved", "Could not save"); "See it in the Library" reads "See it in Analyses"; any other sentence is rewritten to name Analyses or Reports. Identifiers that read Library (hooks, constants, the table density `library`, the unused Library icon) are renamed or removed so a grep finds none in `apps/web/src` and `packages/ui/src` except the titration API path `/library` in the web client.

## Acceptance

1. `grep -rniw library apps/web/src packages/ui/src` finds only the HTTP path of the titration client and its test.
2. The analysis panel's button reads Save, and after saving the analysis is on /analyses.

## Constraints

- Vocabulary (AGENTS.md rule 9): Assistant, Conversation, Organization; never chat, mapping, import, sync. The word Library never appears in what a person or the Assistant reads.
- Do not change the titration API.
- Work in `/home/andres/Helios/titration/.claude/worktrees/library-split-and-assistant-focus` on `feat/library-split-and-assistant-focus`. Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The Assistant's texts (05).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; tests that contradict the change are changed or deleted (AGENTS.md rule 20).
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green (and `@helios/ui` when touched).
- No dead code, no commented-out code, no TODOs, no comment that repeats the code. No test of colours, borders or CSS classes.
- Nothing committed; the report lists the files touched.
