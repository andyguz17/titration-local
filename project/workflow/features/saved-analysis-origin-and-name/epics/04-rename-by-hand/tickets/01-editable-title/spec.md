# Ticket 01 · The title edited in place

Feature: `saved-analysis-origin-and-name` · Epic: `04-rename-by-hand` · Size: S · Depends on: `01-rename-boards/01-draw-rename-states`

## Read first

- `docs/modules/02-analysis/saved-analysis-origin-and-name/brief.md` (the feature brief; Behaviour, States, Acceptance)
- `/home/andres/Helios/titration/.claude/workflow/features/saved-analysis-origin-and-name/brief.md`, "Decisions from the briefing"
- `AGENTS.md` (rules 1, 2, 9, 10, 13)
- `.agents/skills/ui/SKILL.md`
- `packages/ui/src/components/artifact/artifact-header.tsx`, `artifact-header.stories.tsx`, `artifact.test.tsx`
- The in-place box the Conversations list renames with (find it from `docs/design/modules/00-shell/brief.md` line 22 and commit `ea202cd4`, "keep the in-place box focused while a save is in flight"): reuse it, do not write a second one
- The boards of epic 01 (the name being edited; a name taken)

## Requirement

`ArtifactHeaderTitle` of `@helios/ui` can be edited in place when it is given a way to keep a name:

- A double click on the title turns it into a text box holding the name, selected, with the accessible name "Name of the analysis" given by the caller.
- Enter asks the caller to keep the trimmed text; while the caller answers, the box stays, focused and not editable twice. Escape, or leaving the box, puts the title back as it was. An empty text, or the same name, keeps nothing and closes.
- The caller may answer with an error text: the box stays open with the typed text and the error shows as one line under it, tied to the box for assistive technology; typing again clears it.
- Without a way to keep a name the title is as today, and a double click does nothing.
- A story for each state: editing, saving, error.

## Acceptance

Observable statements; the validator checks them from the outside.

1. In the component's tests: double click shows a text box with the current name; Enter calls the caller once with the trimmed text; Escape restores the title without a call.
2. With an error from the caller the box stays, the line shows, and the box is described by it.
3. A title with no way to keep a name renders exactly as before (the existing tests pass unchanged).
4. The stories for editing, saving and error exist.

## Constraints

- No button, pencil, menu or tooltip: the gesture is the double click, as in the Conversations list.
- Sizes, colours and the error line follow the boards of epic 01 and the tokens of the package.
- Vocabulary of AGENTS.md rule 9: Assistant, Conversation, Organization, Library, playbook.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Calling titration; any text about playbooks (the caller gives it).

## Definition of done

- `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` are green; `pnpm --filter @helios/ui build` succeeds.
- No dead code, no commented-out code, no TODOs.
- Nothing committed; the report lists the files touched.
