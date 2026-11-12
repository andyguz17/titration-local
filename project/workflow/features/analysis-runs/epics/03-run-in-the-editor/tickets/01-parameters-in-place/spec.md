# Ticket 01 · Parameters in place

Feature: `analysis-runs` · Epic: `03-run-in-the-editor` · Size: M · Depends on: `02-run-engine/06-run-and-run-block-handlers`

## Read first

- `docs/design/modules/02-analysis/brief.md`, "Walkthrough and why" point 3 (parameters edited in place on the views line), "States" (Stale)
- `docs/design/mockups/analysis/Workbook-Manual.dc.html`, `Workbook-Editor.dc.html` (the views line, the row meta lines)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-runs/brief.md`, Decision 4 and the Contract section; `docs/design/05-pending.md` row 103
- `AGENTS.md` (rules 1, 2, 9, 10, 12, 13)
- `.agents/skills/ui/SKILL.md`, `.agents/skills/backend/SKILL.md`
- `apps/web/src/pages/analyses/AnalysisViewsLine.tsx`, `AnalysisHead.tsx`, `BlockList.tsx`, `blocks.ts`, `apps/web/src/stores/analyses.ts`, `apps/web/src/services/analyses/index.ts`
- `packages/ui/src/components/views-line/`, `value-chip/`, the date and select field components, `block/block.tsx` (`Block` with `state="stale"`, `StaleLine`)
- `services/titration/Titration.Application/Analyses/` (an existing command as the example), `Titration.Domain/Analyses/Analysis.cs` (period and service line), `ServiceLine.cs`

## Requirement

Parameters are edited in place and the stale marks follow:

- Service: command `SetParameters` (`PUT /analyses/{id}/parameters`, body `{ periodStart, periodEnd, serviceLine }`): validates ISO dates with start before end and a service line that is `all` or one the Organization uses (the values `ServiceLine.cs` knows); saves at once; answers 200 with the analysis (blocks' `parametersChanged` recomputed). 422 `invalid_parameters` with a plain message otherwise. No idempotency key (an update).
- Web, views line: Period and Service line become editable in place as the design draws them (`ValueChip` or the field components the library has for a date range and a select; if the library has no in-place date range editor, fix it in `packages/ui` with a fidelity test, never in the app). Editing and leaving the field saves through the store; while saving the chip shows its pending state; a 422 shows the message under the chip; Data as of stays read-only text.
- Web, rows: a block whose `result.parametersChanged` is true shows "Parameters changed" as its row meta line (after "Unsaved changes" when both apply: "Unsaved changes · Parameters changed") and the `Block` `stale` state; commentary never. The detail of such a block shows `StaleLine` above the result: "Parameters changed. Run to see results for the new parameters." (the text of the stale state as the brief describes it).
- Web, head: Run becomes a live button (its action arrives in ticket 02; here it is enabled with no hint and does nothing) and it is primary when any block is stale; Save version, Publish and Ask stay disabled with their hints.

## Acceptance

1. Given the seeded analysis run once (through the API, as epic 02 does), when the person changes the period to Aug 1 – Sep 30, 2026 and leaves the field, then the views line reads "Period Aug 1 – Sep 30, 2026", every non-commentary row reads "Parameters changed", block 1 does not, and Run is primary; a reload shows the same.
2. Given a block never run (`result: null`), then it reads "Not run yet" and no "Parameters changed".
3. Given an end date before the start date, then the chip shows "The period must end after it starts." and nothing is saved.
4. Given `PUT /analyses/tests-pending-at-discharge/parameters` with `{"periodStart":"2026-08-01","periodEnd":"2026-09-30","serviceLine":"all"}`, then 200 and `GET` shows the new values.
5. Given the page tests, then the stale row and detail render from a mocked analysis with `parametersChanged: true`.

## Constraints

- Only `@helios/ui`; no modals or popovers for the editor (in place on the line); tokens; sentence case.
- Vocabulary: "Parameters changed", "Run", data as of (rule 9).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Running (ticket 02); results rendering (03).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass: handler and endpoint tests for `SetParameters`; store test for the save and the 422; page test for the marks and the primary Run.
- `pnpm --filter @titration/titration check`, `test`, `pnpm --filter @titration/web check`, `test` are green; the ui skill greps find nothing.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
