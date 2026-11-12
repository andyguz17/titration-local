# Ticket 03 · The trace grouped by Plan step

Feature: `plan-feedback` · Epic: `02-trace-line` · Size: S · Depends on: `02-trace-line/02-web-trace-for-every-turn`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/plan-feedback/brief.md`
- `AGENTS.md` (rules 1, 2, 9, 13)
- `docs/design/mockups/analysis/Plan-Trace-Open.dc.html` (the opened trace under a Plan card: "Working · step 2 of 5", groups "Step 1 · <title>", "Step 2 · <title>", durations, the current line last with the spinner)
- `apps/web/src/shell/AssistantTrace.tsx` and `trace.ts` (ticket 02), `apps/web/src/stores/assistant.types.ts` (`StoredStep`), `assistant.turns.ts` (`turnOfRecord`: the stored `steps` keep every tool call in order, `plan_step` included), `docs/decisions/0018-assistant-contract.md` (Plan amendment: `plan.step` event, `plan_step` tool)
- `services/assistant/src/conversation/tools/plan-step.ts` (the arguments of a `plan_step` call: `index`, `status`), read only to learn the shape

## Requirement

The execution trace of a Plan is grouped by step, live and after a reload.

- Each recorded `plan_step` call is a boundary: lines after a `plan_step` with `status` running for index n, until the next boundary, belong to step n. Lines before the first boundary belong to step 1. The `plan_step` calls themselves draw no line.
- Group titles: "Step n · <step title>" from the turn's Plan; the group of the step in progress is last and its last line carries the spinner while the turn works.
- While working, the head of the execution trace opened reads "Working · step n of M"; closed, the live text as ticket 02 defines.
- After a reload, `turnOfRecord` yields the same groups from the stored steps.
- When the Plan has no `plan_step` records (an ordinary turn, or a service that did not record them), the trace falls back to one group without a title; nothing breaks.
- Tests: boundaries from a stored step list, the first lines under step 1, the open head text, the fallback.

## Acceptance

1. Given an approved Plan with two steps done and one running, when the trace under the card is opened, then it shows "Step 1 · …", "Step 2 · …", "Step 3 · …" headers in order and the spinner on the last line of the third group; the head reads "Working · step 3 of M".
2. Given the page reloaded after the Plan finished, when the trace is opened, then the same groups appear and the head reads "Worked for N · k steps".

## Constraints

- Decision 2026-11-04 (orchestrator, with the person): the stored `plan_step` step carries no `index` or `status` (the service keeps only `line` and `link` of a tool result; `index` and `status` travel only in the `plan.step` event), so one minimal additive change in `services/assistant` is allowed: the service records `stepUpdate: { index, status }` as an optional field of the stored `plan_step` step (named `stepUpdate` because the web `StoredStep.planStep` already holds a number for `ask_person`; attached by `TurnRecorder` from the `plan.step` event that follows the call, so the mapper is untouched); `TurnActionStep`/`StoredStep` types gain the optional field in the service and in the web. The ADR 0018 events do not change. No other change in `services/assistant`; the grouping reads `stepUpdate` and falls back to one untitled group when it is absent (older records).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- One card per Plan and the continued turn's lines (epic 03 ticket 02 appends them to the same trace).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
