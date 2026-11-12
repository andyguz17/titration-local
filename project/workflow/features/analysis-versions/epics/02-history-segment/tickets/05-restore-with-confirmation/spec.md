# Ticket 05 · Restore with confirmation

Feature: `analysis-versions` · Epic: `02-history-segment` · Size: S · Depends on: `01-versions-in-the-service/03-restore-version`, `02-history-segment/02-history-list-and-detail`, `02-history-segment/04-confirm-box-in-ui`

## Read first

- `docs/modules/02-analysis/analysis-versions/brief.md` (S3; the briefing changed Restore to create a new version, see the feature folder's `brief.md` decision 4)
- `AGENTS.md` (rules 1, 2, 9, 10, 13)
- `.agents/skills/ui/SKILL.md`
- `apps/web/src/pages/analyses/` History files from ticket 02
- `packages/ui/src/components/confirm-box/` (ticket 04)
- `apps/web/src/services/analyses/index.ts`

## Requirement

Restore in the History detail:

- Enabled for every version except when the analysis is deprecated (absent then; epic 04 wires the state).
- Pressing it replaces the detail's action row with a `ConfirmBox`: title "Restore version {number}?", body "A new version {next} will be saved with its content. Unsaved changes on this page will be lost.", confirm "Restore", tone default. `{next}` is `x.(y+1)` of the latest version.
- Confirm calls `POST /analyses/{id}/versions/{number}/restore` with a generated `Idempotency-Key`; busy while it runs. On success: the store's draft code is cleared, the analysis and the versions are reloaded, the new version is selected (`/history/{next}`), the Working copy row reads "No unsaved changes · Same as {next}", and the head does not read "Unsaved changes". On failure the box shows the service's message and stays open; Cancel closes it.
- The Editor afterwards shows the restored code.

## Acceptance

1. Given versions 0.1 and 0.2 and 0.1 selected, when Restore is pressed, then the box reads "Restore version 0.1?" and "A new version 0.3 will be saved with its content. Unsaved changes on this page will be lost." with Cancel and Restore; Cancel closes it and nothing changes.
2. When Restore is confirmed, then the list shows "0.3 · Restored from 0.1" first and selected, the Working copy row reads "Same as 0.3", and the Editor shows block 1 with the code of 0.1.
3. Given draft code typed before pressing Restore, after confirming it is gone and the head does not read "Unsaved changes".
4. When the service fails, the box shows the error and the page is otherwise unchanged.

## Constraints

- `ConfirmBox` from `@helios/ui`; no dialog.
- Copy as written; "Restore", never "revert" or "roll back".
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Deprecated state (epic 04).

## Definition of done

- Tests for the box copy, cancel, confirm, the selection of the new version, the cleared draft and the error pass; the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
