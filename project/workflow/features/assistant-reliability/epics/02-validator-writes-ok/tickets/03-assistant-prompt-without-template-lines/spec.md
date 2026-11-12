# Ticket 03 · Assistant prompt without template lines

Feature: `assistant-reliability` · Epic: `02-validator-writes-ok` · Size: S · Depends on: `02-validator-writes-ok/02-service-marks-the-step-done`

## Read first

- `AGENTS.md` (rules 1, 8, 9, 13, 15)
- `services/assistant/.agent/README.md` (contribution rules: under 150 lines, product vocabulary)
- `services/assistant/.agent/agents/assistant.md`, sections "Doing a Plan with steps", "The block flow", "A block that keeps failing"
- `services/assistant/src/conversation/infrastructure/agent-knowledge-files.spec.ts` (the tests that read sentences of the agent files)
- `services/assistant/.agent/skills/product/tool-choice/SKILL.md` (the Plan tools)

## Requirement

The Assistant's instructions no longer hand it sentences to copy into a step line and no longer let it decide that a block step is done.

- The lines such as "Wrote and ran block 3 · 13 rows", "Wrote and ran block 5 · chart drawn" leave the file. The instructions say: a block step is done only when the page's run answered ok after the last write; the service writes the line of a done step from that run and refuses `done` otherwise; the Assistant reports in the answer only what the tools returned.
- The rule "A step is done when its block landed, even when there is no data to run it on yet" is removed. With no views, the Assistant says the Organization has no data to analyse yet and proposes no Plan with block steps.
- "A block you write or change is delivered only with its result" stays; `run_block`'s answer is described with its new fields: `status`, `result` (`rows`, `measures`, `chart.drawn` or `error`), `line`.
- The closing report of a Plan stays as it is (read from `read_analysis`, versions and runs), with `read_analysis`'s `shown` named as the source of "M ran ok".
- `tool-choice` says that `plan_step done` on a block step is accepted only after an ok run and that the line comes from the run.
- The tests in `agent-knowledge-files.spec.ts` that assert the removed sentences are updated to assert the new ones; the file stays under 150 lines.

## Acceptance

1. Given `assistant.md`, then it contains no `Wrote and ran block` sentence and no `chart drawn` sentence to copy, and contains a sentence saying the service writes the line of a done step from the run.
2. Given `assistant.md`, then the "waits for data" rule is gone and a sentence says that with no views the Assistant proposes no Plan with block steps.
3. Given `tool-choice/SKILL.md`, then its Plan tools paragraph says `plan_step done` on a block step needs an ok run.
4. Given `pnpm --filter @titration/assistant test`, then the knowledge tests assert 1 to 3 and the suite is green.

## Constraints

- English, product vocabulary (Assistant, Conversation, Plan, Organization, Save version), under 150 lines per file.
- No prompt text in TypeScript; the tests read the files.
- Change only the sentences the requirement names; every other rule of the file stays.

## Out of scope

- Removing TPAD mentions and the analysis-type section (epic 05).
- The data profile rule (epic 04).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
