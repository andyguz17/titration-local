# Ticket 02 · Rename in the analysis header

Feature: `saved-analysis-origin-and-name` · Epic: `04-rename-by-hand` · Size: M · Depends on: `04-rename-by-hand/01-editable-title`, `03-self-naming/02-sibling-names`

## Read first

- `docs/modules/02-analysis/saved-analysis-origin-and-name/brief.md` (the feature brief; Behaviour, States, Acceptance)
- `/home/andres/Helios/titration/.claude/workflow/features/saved-analysis-origin-and-name/brief.md`, "Decisions from the briefing"
- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md`
- `apps/web/src/pages/conversation/AnalysisPanel.tsx`, `ArtifactPanelParts.tsx`, `useSaveToLibrary.ts`, `SaveFailure.tsx`
- `apps/web/src/stores/page-analysis.ts`, `apps/web/src/stores/library-list.ts`, `apps/web/src/services/titration/openapi.gen.ts` (`PUT /analyses/{id}/title`)
- `apps/web/src/pages/library/LibraryAnalysisPage.tsx`
- The boards of epic 01

## Requirement

A person renames an analysis in its header, in a Conversation and when opened from the Library, on a draft and on a saved analysis.

- A double click on the name opens the box (accessible name "Name of the analysis"); Enter runs `NameAnalysis` as the person.
- Kept: the box closes, the header shows the new name at once, and the Library and the Conversation's row show it the next time they are read.
- `title_taken`: the box stays with the typed text and the line "Another analysis from this playbook already has that name."; the analysis keeps its name.
- `invalid_title` (more than 120 characters): the line "A name has at most 120 characters."
- Any other failure: the line "The name could not be changed. Try again."
- Save to Library refused with `title_taken`: nothing is saved, and the place where a failed save is said reads "Another analysis from this playbook already has this name. Rename this one, then save it."; after a rename, Save to Library saves.
- While the analysis is still being made (no page yet) or cannot be read, the title is not editable.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Double click, a new name, Enter: the header shows it; after a reload it is still there; the Library lists it.
2. Renaming to a saved sibling's name shows "Another analysis from this playbook already has that name." under the box and the name does not change; Escape closes the box on the earlier name.
3. A draft whose name a saved sibling has: Save to Library shows "Another analysis from this playbook already has this name. Rename this one, then save it." and the header still offers Save to Library; after renaming it, Save to Library shows Saved.
4. After a person's rename, a later change by the Assistant leaves the name as the person wrote it.
5. No request is sent for an unchanged or empty name.

## Constraints

- The texts are these; they are the ones the boards of epic 01 draw. If a board differs, the board's text is used and the report says so.
- The store holds the name once; the header, the row and the Library read it from there or from titration.
- Vocabulary of AGENTS.md rule 9: Assistant, Conversation, Organization, Library, playbook.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Renaming from the Library's rows (pending row 334).
- Any confirmation step, toast or dialog.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; tests that pin the earlier strings change in this ticket (AGENTS.md rule 20).
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green (and `@helios/ui` when touched).
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
