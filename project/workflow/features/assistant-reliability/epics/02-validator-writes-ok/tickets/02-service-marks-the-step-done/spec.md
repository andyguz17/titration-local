# Ticket 02 · The service marks the step done

Feature: `assistant-reliability` · Epic: `02-validator-writes-ok` · Size: M · Depends on: `02-validator-writes-ok/01-page-tools-report-the-shown-verdict`

## Read first

- `AGENTS.md` (rules 1, 2, 11, 12, 13, 15)
- `.agents/skills/backend/SKILL.md`
- `docs/decisions/0020-assistant-skills-agents-and-client-tools.md`
- `docs/design/05-pending.md`, row 146 (a step is done only when its block ran ok)
- `services/assistant/README.md`, "Confirmations" and "Client tools"
- `services/assistant/src/conversation/tools/plan-step.ts`, `accepted-plan.ts`, `block-run-count.ts` (+ specs), `src/conversation/block-run-limit.ts` (+ spec), `src/conversation/plan.ts` (`stepUpdateProblem`)
- `services/assistant/src/conversation/infrastructure/new-analysis-plan.ts` (a `BeforeToolCallEvent` hook that cancels a call with a sentence)
- `services/assistant/src/conversation/infrastructure/client-tools.ts` (how a client tool's answer reaches the service on resume)

## Requirement

Inside an accepted Plan with steps, the service decides when a block step is done.

- The service keeps, per step and block, the last page run of the block (`run_block`, or the block's entry of `run_analysis`): its status, its `line` and whether a `set_block_code` on that block came after it.
- `plan_step` with `status` `done` on a step of kind `query`, `compute`, `chart` or `measure` is refused when the step has no `blockId`, when that block has no run in the step, when its last run is not `finished`, or when the block's code was written after its last run. The refusal is one sentence the model reads, naming the block and the fact: `Step 5 is not done: block <id> has no ok run in this step (last run failed: This chart's data could not be drawn: …)`, `… (the code changed after its last run)`, `… (not run)`.
- When `done` is accepted on such a step, the step's `line` is the last run's `line` from the page, whatever the model sent; the tool answers the recorded update and the `plan.step` event carries that line.
- Steps of kind `commentary` and `other` keep today's behaviour: the model's line.
- `failed` keeps today's behaviour.
- The gate applies to the orchestrator only; subagents never have `plan_step`.
- A `plan_step` refused this way logs the existing `assistant.plan_step` line with `outcome` `refused` and a `reason` code (`not-run`, `failed`, `changed-after-run`, `no-block`), never the text.

The README's "Confirmations" paragraph states the rule and the four reasons.

## Acceptance

1. Given an accepted Plan whose step 2 is a `query` and a `run_block` on block B in step 2 that the page answered `finished` with `line` `Ran block 2 · 13 rows`, when the model calls `plan_step` `{index: 2, status: "done", blockId: "B", line: "Added the weekly trend"}`, then the recorded step is `done` with `line` `Ran block 2 · 13 rows` and the stream's `plan.step` carries that line.
2. Given the same step and a page answer `failed` with `error` `This chart's data could not be drawn: rows[1].k: Row id "a" repeats`, when the model calls `done`, then the call fails with a sentence containing `is not done`, the block id and `could not be drawn`, and the step stays `running`.
3. Given no run of B in step 2, then `done` fails with `(not run)`.
4. Given a `finished` run of B followed by a `set_block_code` on B in the same step, then `done` fails with `the code changed after its last run`.
5. Given a `run_analysis` whose entry for B is `finished` with its `line`, then `done` on B's step is accepted with that line.
6. Given a step of kind `commentary` or `other`, then `done` is accepted with the model's line, as today.
7. Given `done` on a `chart` step without `blockId`, then it fails with `Step N works on a block: give its blockId`.
8. Given `pnpm --filter @titration/assistant test`, then tests cover 1 to 7 and the suite is green.

## Constraints

- Follow the existing pattern: tool callbacks and `BeforeToolCallEvent` hooks, state in `appState` as `block-run-count.ts` does, so a turn paused on a client tool resumes with the record.
- No prompt text in TypeScript (ADR 0020): the refusal sentences are the tool's error messages, as the run refusal is today.
- The three-run limit per block and step does not change.
- Logs: ids, step index, reason code; never a line, code or error text.

## Out of scope

- The page tools (ticket 01) and the prompt (ticket 03).
- Gating `confirm_plan` (epic 04).
- Changing what the Plan card renders (the line is already shown).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
