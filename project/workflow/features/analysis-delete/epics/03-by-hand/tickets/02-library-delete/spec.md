# Ticket 02 · Delete in the library row menu, confirmed in a box under the row

Feature: `analysis-delete` · Epic: `03-by-hand` · Size: M · Depends on: `02-service/02-delete-analysis`, `03-by-hand/01-menu-item-reason`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/analysis-delete/brief.md` ("Decisions from the briefing" 1, 3, 7, 9, 10 and the technical decisions)
- `AGENTS.md` (rules 1, 2, 9, 10, 13)
- `.agents/skills/ui/SKILL.md`
- `docs/design/modules/02-analysis/brief.md` walkthrough point 1 and the v10 Decision log row; artboards `docs/design/mockups/analysis/Library-Delete-Menu.dc.html`, `Library-Delete-Published.dc.html`, `Library-Delete-Box.dc.html`, `Library-Delete-Run.dc.html`
- `apps/web/README.md` (OpenAPI type generation)
- `apps/web/src/pages/analyses/`: `RowMenu.tsx`, `AnalysesTable.tsx`, `FolderDetail.tsx`, `AnalysesLanding.tsx`, `library.ts`, `DeprecateBox.tsx` (the in-place pattern), `LibraryNotice.tsx`
- `apps/web/src/stores/analyses.ts` (`moveAnalysis`, `deprecateAnalysis`, `fetchLibrary`), `apps/web/src/services/analyses/index.ts` (`deleteBlock`, `deprecateAnalysis`), `apps/web/src/shell/permissions.ts`
- Tests: `apps/web/src/pages/analyses/AnalysesLanding.test.tsx`, `AnalysesLanding.permissions.test.tsx`, `AnalysisDeprecate.test.tsx`, `apps/web/src/stores/analyses.test.ts`, `apps/web/src/services/analyses/index.test.ts`, `apps/web/src/services/titration/contract.test.ts`

## Requirement

The library lets a person delete an analysis from its row, as the artboards draw it.

Menu:

- The row's ⋯ menu holds Move to…, a separator, and Delete in the danger tone.
- When the row's `deleteBlocked` is `"published"`, Delete is the disabled item with the reason "Deprecate it first." The web does not decide this: it shows what the service sent.
- A new permission action `analyses.delete` guards the item through `can()`, next to `analyses.move`.

Box:

- Choosing Delete opens a `ConfirmBox` in the danger tone in a row of its own directly under the analysis's row, spanning the table. While it is open that row's ⋯ is not shown; the folder's own actions stay. Only one box is open at a time.
- Opening it asks the service for the preview (`PreviewDeleteAnalysis`). Title: `Delete “<title>”?`. Body: the parts that are not zero, in the order versions, runs, documents, with correct singular and plural and "and" before the last one, followed by "are deleted with it." (or "is deleted with it." for a single item of one kind), then "This cannot be undone." Examples: "1 version, 6 runs and 2 documents are deleted with it. This cannot be undone."; "3 runs are deleted with it. This cannot be undone."; "1 version is deleted with it. This cannot be undone."; with nothing to count, only "This cannot be undone."
- Buttons Cancel and Delete. Cancel closes the box and nothing changes.
- Delete calls `DeleteAnalysis`; the box is busy meanwhile. On 204 the box closes and the library, the folder counts and the status filter counts are read again, so the row is gone. Search and the status filter keep what the person had.
- On 409 the box stays open and shows the service's sentence as its error ("A run is in progress. Try again when it finishes." or "Deprecate it first."). On 404 (someone else deleted it meanwhile) the box closes and the library is read again. On any other failure the box stays open with "The analysis could not be deleted. Try again."
- If the preview answers `allowed: false` when the box opens, the box still opens and shows the reason's sentence as its error with Delete disabled.

## Acceptance

1. A draft's ⋯ menu shows Move to… and Delete; a published analysis's menu shows Delete disabled with "Deprecate it first."
2. Choosing Delete on a draft opens the box under that row with the title `Delete “<title>”?` and a body that ends with "This cannot be undone."; the row's ⋯ is hidden while it is open.
3. Cancel closes the box; the analysis is still listed and still opens.
4. Confirming removes the row; it stays gone after a reload and does not appear when searching for its title.
5. The body sentence follows the examples above for each combination (unit tests).
6. A 409 keeps the box open with the service's sentence; a 404 closes it and removes the row; another failure shows "The analysis could not be deleted. Try again." (tests).
7. Without the `analyses.delete` permission the item is absent (test, as `AnalysesLanding.permissions.test.tsx` does for Move to…).

## Constraints

- No modal, no popover for the confirmation: `ConfirmBox` in place (`ui` skill). Do not copy `DeleteBlockDialog`.
- Copy is exactly as written here; "Delete", never "Remove".
- Types come from the generated OpenAPI file; do not hand-write the contract. Rebuild the titration service so `services/titration/openapi/titration.json` has the new operations before generating.
- No hex colours and no hand-written `<button>` in `apps/web/src`.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The "Used by" list (drawn in `Library-Delete-Used-By`, built with Reports and Measured by).
- Delete from inside an analysis; any change to `DeleteBlockDialog`.
- Greying Delete while a run is in progress.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
