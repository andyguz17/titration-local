# Ticket 02 · Run and progress

Feature: `analysis-runs` · Epic: `03-run-in-the-editor` · Size: M · Depends on: `03-run-in-the-editor/01-parameters-in-place`

## Read first

- `docs/design/modules/02-analysis/brief.md`, "Walkthrough and why" points 3 and 5, "States" (Running, Unavailable)
- `docs/design/mockups/analysis/Workbook-Manual.dc.html` ("Edited by you · not run yet", "The chart below is from the last run. Run block to see your change."), `Workbook-Editor.dc.html` (row data lines)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-runs/brief.md`, Decisions 3, 6 and the Contract section; `docs/design/05-pending.md` rows 94, 102; the council verdict (one-second re-read, paused when hidden)
- `AGENTS.md` (rules 1, 2, 9, 10, 12, 13)
- `.agents/skills/ui/SKILL.md`
- `apps/web/src/stores/analyses.ts` (`draftCode`), `apps/web/src/stores/useSnapshotReread.ts` (the re-read helper to reuse), `apps/web/src/pages/analyses/AnalysisHead.tsx`, `BlockList.tsx`, `BlockDetail.tsx`, `PendingButton.tsx`, `apps/web/src/services/analyses/index.ts`, `apps/web/README.md` (the "There is no polling" line gets a dated exception)
- `packages/ui/src/components/block/block.tsx` (`state="running"`, `Dim`), `code-editor` (status line)

## Requirement

Run and Run block work and the page follows the run:

- Store: `runs` part of `stores/analyses.ts`: `activeRun` `{ status, data, error }`, `startRun(blockId?)` posts `RunAnalysis` or `RunBlock` with a fresh `Idempotency-Key` (a UUID) and the draft code of every edited block (`blocks: [{ id, code }]` from `draftCode`; for Run block, only that block's draft), then re-reads `GET …/runs/{id}` every second while `queued` or `running`, paused while `document.hidden`, resuming with an immediate read; when the run finishes it re-reads the analysis (results and marks) and keeps `activeRun` with the final run for the error state; a 409 `run_in_progress` shows "A run is already in progress" on the head and re-reads the analysis; a 503 `hfs_unavailable` disables Run with the hint "Data is not available".
- Head: Run enabled, primary when any block is stale, disabled with the hint "A run is in progress" while `activeRun` is active; absent (not disabled) when the service is unavailable, as the brief's Unavailable state says.
- Rows: while the run is active, the row of the block that is `running` reads "Running · N s" with N counted from its `startedAt` on a client timer and the `Block` `running` state; rows already `ok` in this run show their data line ("N rows · M s" with tabular figures, from `rowCount` and `elapsedMs`); rows `queued` read "Queued"; the selected block's previous result is dimmed (`Dim`) with the line "The result below is from the last run. It updates when this run finishes." (for Run block: "The result below is from the last run. Run block to see your change." when the block is edited and not running, as the artboard draws).
- Detail: Run block enabled (disabled with "A run is in progress" while active; absent when unavailable); the code editor status reads "Edited by you · not run yet" while the block has a draft that has not run, and the editor bar carries the fixed hint "Code is not saved yet · Save version arrives later" whenever a draft exists; after Run block or Run executes that draft, the "not run yet" status clears (the draft stays, the row keeps "Unsaved changes").
- When a run finishes `failed`, the page re-reads the analysis and the row state of ticket 04 takes over; this ticket shows only the plain failed row meta "Failed" until 04 lands.

## Acceptance

1. Given the analysis never run, when Run is pressed, then Run disables with "A run is in progress", rows read "Running · N s" in order with N increasing, and when done every row shows "N rows · M s" or the measure line, Run is enabled and not primary, and `GET …/runs` of the API shows the run `ok`.
2. Given block 2 edited (a trailing SQL comment) and Run block pressed, then only row 2 runs, the request body carried that code (visible in the network panel), the editor status "Edited by you · not run yet" is gone after it finishes, and the row still reads "Unsaved changes"; the hint "Code is not saved yet · Save version arrives later" is visible in the editor bar.
3. Given a run active, when the tab is hidden for 10 seconds and shown again, then the run state updates within 2 seconds of showing.
4. Given the service stopped, then Run and Run block are absent and the stored results stay visible with the Shell's notice.
5. Given HFS stopped, then Run is disabled with the hint "Data is not available".
6. Given the store tests, then the re-read runs once per second while active, stops when finished, pauses when hidden, and sends `draftCode` in the body.

## Constraints

- No SSE, no websockets: the one-second re-read is the mechanism (council verdict); `apps/web/README.md` records the exception to "There is no polling" with the date and the reason.
- Only `@helios/ui`; the elapsed counter uses tabular figures; sentence case; vocabulary of rule 9.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Rendering several outputs and the source line (03); the red error row and Show details (04); the Runs segment (epic 04).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green; the ui skill greps find nothing.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- No protected health information, no secrets.
- Nothing committed; the report lists the files touched.
