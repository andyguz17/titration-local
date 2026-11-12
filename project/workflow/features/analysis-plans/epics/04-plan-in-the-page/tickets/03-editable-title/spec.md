# Ticket 03 · Editable title

Feature: `analysis-plans` · Epic: `04-plan-in-the-page` · Size: S · Depends on: `02-plan-in-the-service/01-update-analysis-name`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/analysis-plans/brief.md` (decision 5)
- `AGENTS.md` (rules 1, 2, 8, 9, 10, 13)
- `.agents/skills/ui/SKILL.md` (no modals; a confirmation is in place)
- `docs/design/05-pending.md` row 121 (the editable title is not drawn; minimal in-place form)
- `apps/web/src/pages/analyses/AnalysisHead.tsx` (+ tests), `AnalysisScaffold.tsx`, `apps/web/src/stores/analyses.ts` (the update action of epic 02 ticket 01), `apps/web/src/shell/permissions.ts`, `apps/web/src/pages/analyses/new-analysis.ts` ("Name is required")

## Requirement

The analysis title in the head is edited in place.

- Clicking the title (or pressing Enter with it focused; it is a button with the title text) turns it into a text input with the current name selected, same size and place as the title, no other change on the page. Enter saves through the store's update action (`PUT /analyses/{id}`); Esc or clicking elsewhere cancels and keeps the old name. A blank name does not save: the line "Name is required" shows under the input and it stays open. While saving the input is disabled; on an error the line "Could not save the name" shows and the old name returns.
- Only people who may add blocks (`blocks.add`) can edit; for others the title is plain text as today.
- Read-only version pages (`?version=`) keep the plain title.
- Tests: open, save, cancel with Esc, cancel on blur, blank name, permission.

## Acceptance

1. Given the Editor of `pending-by-weekday` as an editor, when the title is clicked, then an input with the current name selected replaces it.
2. Given "Pending by weekday v2" typed and Enter, then the head shows "Pending by weekday v2" and `GET /analyses/pending-by-weekday` has that name.
3. Given the input open and Esc pressed, then the title is unchanged.
4. Given a blank input and Enter, then "Name is required" shows and nothing is saved.
5. Given a viewer, then clicking the title does nothing.

## Constraints

- No modal, no dialog; the input is where the title was.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Renaming from the library list; renaming reports or hooks.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
