# Ticket 03 · The Plan needs the profile

Feature: `assistant-reliability` · Epic: `04-data-profile-before-plan` · Size: M · Depends on: `04-data-profile-before-plan/02-data-profile-tool-in-mcp`

## Read first

- `AGENTS.md` (rules 1, 2, 8, 9, 11, 12, 13, 15)
- `.agents/skills/backend/SKILL.md`
- `docs/decisions/0020-assistant-skills-agents-and-client-tools.md`
- `docs/design/05-pending.md`, rows 124, 146 and 147
- `services/assistant/README.md`, "Confirmations"
- `services/assistant/src/conversation/infrastructure/new-analysis-plan.ts` (+ spec): the hook that cancels `confirm_plan`
- `services/assistant/src/conversation/tools/confirm-plan.ts`, `src/conversation/plan.ts`
- `services/assistant/src/conversation/infrastructure/turn-toolbox.ts`, `turn-observer.ts` (how the turn knows which tools were called)
- `services/assistant/.agent/agents/assistant.md`, sections "The Plan rule", "Doing a Plan with steps", "Delegating"; `.agent/skills/pages/page-home/SKILL.md`, `page-analyses/SKILL.md`; `.agent/skills/product/tool-choice/SKILL.md`
- `services/assistant/src/conversation/infrastructure/agent-knowledge-files.spec.ts`

## Requirement

No Plan with steps before the data profile.

Service: a `confirm_plan` call that carries `steps` is cancelled, before the person sees anything, unless `titration_get_data_profile` was called and answered ok earlier in the same turn (a resumed turn counts its earlier calls). The sentence the model reads: `Read the data profile with titration_get_data_profile before proposing a Plan with steps`. A Plan of one sentence without steps needs no profile. The cancellation logs one `assistant.plan_refused` line with the ids and `reason` `no-data-profile`.

Instructions: `assistant.md` says the Plan is built from the profile: the Assistant reads `titration_get_data_profile` first, builds steps only on views and columns the profile shows as filled (a column at 0 percent is never a dimension; a column below a sensible share is named in the step line as partial), uses the profile's date range for the period when the person named none, and passes the relevant lines of the profile (the views and columns the step uses, with their filled percent) as `context` to every `delegate_block-author` task. `tool-choice` lists the tool under "The HTTP tools" and says it comes before any Plan with steps. The page guides of Home and New analysis say the profile is read before the Plan, in place of the "read the period the data covers" instruction, which the profile now answers.

The block author's instructions say that the `context` of a task may carry the profile lines and that they bind: the author never names a column the context marks as empty.

## Acceptance

1. Given a turn where `titration_get_data_profile` was not called, when the model calls `confirm_plan` with `steps`, then the call fails with the sentence above and the stream shows no `confirm` event.
2. Given a turn where the tool was called and answered ok, then `confirm_plan` with steps proceeds as today.
3. Given `confirm_plan` without `steps` and no profile read, then it proceeds as today.
4. Given a turn resumed after a client tool pause, where the profile was read before the pause, then `confirm_plan` with steps proceeds.
5. Given `assistant.md`, then it says the Plan is built from the profile, that a column at 0 percent is never a dimension, and that the profile lines go as `context` to the block author.
6. Given `page-home` and `page-analyses`, then they name the profile before the Plan and no longer say to read the earliest and latest date of a view.
7. Given `pnpm --filter @titration/assistant test`, then tests cover 1 to 6 and the suite is green.

## Constraints

- The hook pattern of `new-analysis-plan.ts`; the record of tool calls of the turn is the existing observer's, not a new store.
- No prompt text in TypeScript; the sentence is the hook's cancellation message, as today's.
- English, product vocabulary, files under 150 lines; no view or column names in any instruction (epic 05 finishes the sweep, this ticket adds none).

## Out of scope

- Removing TPAD mentions and the analysis-type section (epic 05).
- Gating Plans without steps.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
