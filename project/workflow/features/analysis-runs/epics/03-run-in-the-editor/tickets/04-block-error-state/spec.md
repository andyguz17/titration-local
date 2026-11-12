# Ticket 04 · The block error state

Feature: `analysis-runs` · Epic: `03-run-in-the-editor` · Size: S · Depends on: `03-run-in-the-editor/03-results-and-source-line`

## Read first

- `docs/design/modules/02-analysis/brief.md`, "States" (Error: red row with the reason, traceback behind Show details)
- `docs/modules/02-analysis/analysis-runs/brief.md` (S4; Design gaps: the error state is not drawn, Quick fix is out)
- `docs/design/05-pending.md` row 16
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-runs/brief.md`, Decision 5 and the Contract section (stable reasons)
- `AGENTS.md` (rules 1, 2, 9, 10, 12, 13)
- `.agents/skills/ui/SKILL.md`
- `apps/web/src/pages/analyses/BlockList.tsx`, `BlockDetail.tsx`, `blocks.ts`, `apps/web/src/stores/analyses.ts` (`activeRun` final state)
- `packages/ui/src/components/block/block.tsx` (`Block` `state="error"`, `BlockError`), `item/list-row.tsx` (`DangerText`)

## Requirement

A failed block is visible where it happened, without inventing what is not drawn:

- Rows: a block whose latest run block failed (from `activeRun` when the last run finished `failed`, and from `result` when the analysis is reloaded: `GetAnalysis` exposes `lastFailure: { runId, reason, details } | null` per block, computed from the newest finished run that included the block, when that run block failed; the service side of this is part of the ticket) shows the `Block` `error` state: the row's meta line is the reason in danger text ("Failed: … collected_ts …"), the blocks after it in that run keep their previous data lines.
- Detail: `BlockError` above the result area with the reason, a "Show details" toggle that reveals `details` (the statement message or the stderr tail) in a monospace block, and nothing else: no Quick fix, no Fix with assistant (pending row 16; `analysis-assistant`). The previous result, if any, stays below, dimmed, with the line "The result below is from the last run."
- The error clears when a later run block of that block finishes ok.

## Acceptance

1. Given block 2's code edited to `select collected_ts from v_pending_at_discharge` and Run pressed, when the run fails, then row 2 is red with "Failed: … collected_ts …", rows 3 to 9 keep their previous lines, the detail shows the reason and Show details reveals a longer message mentioning `collected_ts`; no Quick fix or Fix with assistant exists.
2. Given a reload, then row 2 still shows the failure (from `lastFailure`).
3. Given the code restored and Run block pressed, when it finishes ok, then the row and the detail show no error.
4. Given the page tests, then the error row and detail render from a mocked block with `lastFailure`, and the toggle shows the details.

## Constraints

- Status is text on a soft fill (ui skill); tokens; danger colour only through the library.
- Copy: "Failed: <reason>", "Show details", "Hide details".
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Quick fix, Fix with assistant; the Runs segment (epic 04).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass (service: `lastFailure` in `GetAnalysis` with an in-memory run reader; web: page tests).
- `pnpm --filter @titration/titration check`, `test`, `pnpm --filter @titration/web check`, `test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- No protected health information, no secrets.
- Nothing committed; the report lists the files touched.
