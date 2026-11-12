# Ticket 02 · Plan with steps and progress

Feature: `analysis-plans` · Epic: `02-plan-in-the-service` · Size: L · Depends on: `02-plan-in-the-service/01-update-analysis-name`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/analysis-plans/brief.md` (decisions 4, 5, 9; the fixed points)
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `services/assistant/README.md` (Confirmations, Turn shape, SSE events), `services/assistant/src/conversation/tools/confirm-plan.ts`, `tools/index.ts`, `tools/README.md`, `confirmation.ts`, `turn.ts`, `assistant-event.ts`, `send-turn/turn-runner.ts`, `send-turn/turn-recorder.ts`, `infrastructure/strands-event-mapper.ts`, `infrastructure/postgres-conversation-store.ts` and `migrations/`
- `services/assistant/.agent/agents/assistant.md` (The Plan rule), `.agent/skills/tool-choice/SKILL.md`, `.agent/skills/page-analysis-editor/SKILL.md`
- `docs/decisions/0020-assistant-skills-agents-and-client-tools.md`
- `docs/design/modules/02-analysis/brief.md` "Walkthrough and why" point 9 (steps done link to their block; the page shows the block of the current step)

## Requirement

A Plan can carry a name and steps; approval stays the one gate; progress is reported step by step and kept with the turn.

- `confirm_plan` input becomes `{ plan: string, name?: string, steps?: { title: string, kind: "query" | "compute" | "chart" | "measure" | "commentary" | "other" }[] }`. `plan` stays the one-sentence summary. When `steps` is present it has 1 to 8 entries, titles at most 120 characters; 9 or more make the tool answer the error "Condense the plan to at most 8 steps" to the model without pausing (the person never sees a 9-step plan). `name` is trimmed, at most 120 characters. One-sentence plans without `steps` keep working exactly as today.
- The `confirm` event and `waitingFor` carry `plan`, `name` and `steps`. On accept the turn gains `plan: { name?, steps: [{ title, kind, status: "pending" | "running" | "done" | "failed", blockId?, line? }], approvedAt }`, stored with the turn and returned by `GET /conversations/:id` (also while the turn is still running: the store is updated at every step change, not only at the end).
- New local tool `plan_step` for the orchestrator only (stripped from subagents like `confirm_plan`), input `{ index, status: "running" | "done" | "failed", blockId?, line? }`: updates the step, emits the SSE event `plan.step { index, status, blockId?, line? }`, and is recorded as a step of the turn. `done` requires `line` (one line, what landed: "Added block 2 · Weekly trend"); `failed` requires `line` (the reason). Calling it before the plan is accepted, for an index outside the plan, or on a step already done answers an error to the model.
- The orchestrator file `assistant.md` gains the rules: a request that needs more than one change is a Plan with `steps`, one block per step, at most 8; when the Conversation is on an analysis and the plan has a `name`, rename it with `titration_update_analysis` right after accept and before step 1 (action line "Renamed to <name>"); do the steps in order; call `plan_step` running when starting a step and `done` when it landed, with the block id; when a step works on a block, call `select_block` for it so the page follows; after the last step, answer with one line per step; when the person asks to change a pending plan, present the whole revised plan with `confirm_plan` again. A failed step: call `plan_step failed` with the reason and end the turn with one line (ticket 04 turns that into the stopped state).
- `tool-choice` lists `plan_step` next to `confirm_plan` and says when a plan has steps.
- Logging: one line per `plan_step` with the conversation, turn, index, status and block id; never the title or the line.
- README: the new input, the event and the turn shape.

## Acceptance

1. Given a turn on Home asking for a plan named "Demo" with exactly three steps of kind `other` ("say A", "say B", "say C"), when the stream is read, then `confirm` carries `"name":"Demo"` and `steps` of length 3 with `kind` `other`, and ends `paused` with reason `confirmation`.
2. Given that turn accepted, then the stream carries `plan.step` with `status` `running` and `done` for indexes 1, 2 and 3 in order and ends `answered`; `GET` shows `plan.steps` all `done` with a `line` each and `approvedAt` set.
3. Given a one-sentence plan without steps (the analysis-assistant tests), then nothing changes: the stream and the stored turn are as before.
4. Given a unit test calling `confirm_plan` with 9 steps, then the tool answers the error "Condense the plan to at most 8 steps" and the turn does not pause.
5. Given a plan accepted on an analysis page with `name` "Renamed demo", then the stream has `tool.started` for `titration_update_analysis` before the first `plan.step`, with the line "Renamed to Renamed demo".
6. Given `GET /conversations/:id` read while step 2 runs (a step that calls `delegate_page_explainer`), then the turn's `plan` shows step 1 `done` and step 2 `running`.
7. Given `GET /capabilities`, then `plan_step` is a fixed tool of `assistant` and absent from every other agent.

## Constraints

- The gate is unchanged: no data-changing tool before accept.
- Plan titles and lines are stored and shown by the web; never logged.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Questions to the person (ticket 03); the stopped state, continue and orphans (ticket 04); the card (epic 04).

## Definition of done

- Tests for the new behaviour pass (unit tests with the fake harness for the tool, the events and the stored plan; e2e for `GET` while running) and the existing ones still pass.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
