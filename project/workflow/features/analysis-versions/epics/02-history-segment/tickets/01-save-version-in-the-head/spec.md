# Ticket 01 · Save version in the head

Feature: `analysis-versions` · Epic: `02-history-segment` · Size: M · Depends on: `01-versions-in-the-service/01-versions-schema-and-save`

## Read first

- `docs/modules/02-analysis/analysis-versions/brief.md` ("Behaviour", "States")
- `AGENTS.md` (rules 1, 2, 9, 10, 13)
- `.agents/skills/ui/SKILL.md`
- `docs/design/modules/02-analysis/brief.md`, "Walkthrough and why" point 3 and "Patterns fixed here for every module" 5
- `docs/design/mockups/analysis/History.dc.html` (the Working copy row and the footnote)
- `apps/web/README.md`
- `apps/web/src/pages/analyses/AnalysisHead.tsx`, `AnalysisScaffold.tsx`, `BlockDetail.tsx`, `PendingButton.tsx`
- `apps/web/src/stores/analyses.ts` (`draftCode`, `hasUnsavedChanges`)
- `apps/web/src/services/analyses/index.ts`, `apps/web/src/services/titration/index.ts`

## Requirement

Save version works from the head of every analysis view (Editor, Document, Runs, History):

- The button is enabled when the analysis has unsaved changes in the store or has no version yet (`latestVersion` null); otherwise it is disabled with the hint "No changes since {latestVersion}". It is absent when the analysis is deprecated (epic 04 wires the state; use the lifecycle field now).
- Pressing it opens a box in place directly under the page head (no dialog, no popover): a `Message` text field (required, 1 to 200 characters, focused on open), the line "Saves version {next} with the code on screen." where `{next}` is computed from `latestVersion` (0.1 when null), the buttons Save (primary) and Cancel. Enter in the field saves; Escape cancels.
- Save calls `POST /analyses/{id}/versions` with the message and `blocks: [{ id, code }]` for every block whose `draftCode` differs from the stored code, with an `Idempotency-Key` generated per attempt. While it runs the Save button is busy (`aria-busy`). On success: the box closes, the store's draft code is cleared (the stored code now equals what was sent), the analysis is reloaded (`version`, `latestVersion`), the head no longer reads "Unsaved changes", the editor bar no longer reads "Code is not saved yet · Save version arrives later" (that line goes away for good), block rows no longer read "Unsaved changes", and the views line count of History (ticket 02) increases.
- On failure the box stays open and shows the service's `message` under the field in the error style; the code on screen is untouched.
- The leave prompt for unsaved changes stays as it is.
- The Publish button keeps its pending hint until epic 04.

Copy: "Save version", "Message", "Save", "Cancel", "No changes since 0.2", "Saves version 0.2 with the code on screen." Never "commit".

## Acceptance

1. Given a draft with no version and no edits, the head's Save version is enabled; given one edit, it is enabled and the head reads "Unsaved changes".
2. When Save version is pressed, a box opens under the head with a focused Message field, the line "Saves version 0.1 with the code on screen.", Save and Cancel; Cancel closes it with nothing saved.
3. When "Group by week" is typed and Save pressed, then the box closes, the head no longer reads "Unsaved changes", the editor's "Code is not saved yet" line is gone, `GET /analyses/{id}` has `version` "0.1" and block b1's `code` holds the edited text.
4. Given no edits after that save, Save version is disabled with the hint "No changes since 0.1".
5. When Save is pressed with an empty message, the field shows "Write what changed" in the error style and nothing is sent.
6. When the service answers an error (for example the service stopped), the box shows the error text and the code on screen is kept.

## Constraints

- No raw HTML elements, no hex colours, tokens only; `@helios/ui` components for the field, buttons and the box's frame (`Alert`-style band or `ListDetailBand` for the frame if no dedicated box exists; ticket 04 adds `ConfirmBox` for confirmations, this box is a form, not a confirmation).
- The box is the same in every view of the analysis; the Publish head (epic 04) does not show it.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The History segment and its list (ticket 02).
- Autosave of any kind.
- Publish (epic 04).

## Definition of done

- Tests for the button states, the box, the request body, the success path and the error path pass; the existing tests still pass (update the ones asserting "Arrives with versions" for Save version and the "Code is not saved yet" line).
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
