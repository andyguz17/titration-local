# Ticket 01 · Failed step keeps its reason

Feature: `assistant-context-and-tools` · Epic: `02-tool-failure-reasons` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-context-and-tools/brief.md` (decisions 3, 4 and 7)
- `docs/decisions/0018-assistant-contract.md` (steps, `tool.failed {name, durationMs, error}`)
- `docs/modules/02-analysis/analysis-assistant/brief.md`, States table, Error row
- `services/assistant/src/conversation/infrastructure/strands-event-mapper.ts` (`toolFailure`, `toolSource`, `subagentEvent`, `planStepOf`) 
- `services/assistant/src/conversation/infrastructure/turn-observer.ts` and `turn-observer.spec.ts` (the `assistant.tool` log line)
- `services/assistant/src/conversation/infrastructure/try-block-limit.ts`, `data-profile-first.ts`, `new-analysis-plan.ts`, `hand-over.ts` (hooks that refuse with their own text)
- `services/assistant/src/conversation/step-done.ts` (`MAX_ERROR_LENGTH`) and `block-run-limit.ts` (`failedOnDataSource` matches on error texts)
- `services/assistant/README.md` (the quoted tool error texts, logging) and `src/conversation/tools/README.md`
- `apps/web/src/stores/assistant.turns.ts` (the web shows `event.data.error` as it arrives)

## Requirement

A failed tool step, of the orchestrator or of a subagent, carries the reason the tool gave. Today any failure without an error object becomes the literal "The tool reported an error" and the text in the tool result is thrown away. The reason of a failed step is chosen in this order:

1. The error's own message, when the failure has one (as today).
2. The tool is not one the agent has (the harness answers that the tool was not found): `<tool> is not available to <agent>`, where `<agent>` is the agent's display name, "the Assistant" for the orchestrator and "the Block author" for that subagent (the name the Conversation already shows for other subagents, with "the").
3. The text of the tool result (a refusal from a hook, a message from the MCP service): that text, trimmed and cut to the existing maximum error length.
4. No text at all: "The tool reported an error".

The same reason goes to the `tool.failed` event, to the Plan step line that uses it and to the `assistant.tool` log line, which gains the reason next to the tool name and the agent.

## Acceptance

1. A unit suite named "failed step reason" in `strands-event-mapper.spec.ts` has one passing test per case of the list above, for the orchestrator and for a subagent, with the exact sentences.
2. A step refused by the try limit shows "Block N has been run three times in this step; ask the person" and one refused before the data profile was read shows that hook's own sentence, not the generic line (unit tests).
3. The `assistant.tool` log line of a failed step has named properties for the tool, the agent and the reason (unit test in `turn-observer.spec.ts`); it has no tool arguments and no result rows.
4. The data-source cause matching still works: the texts "Data is not available", "Timed out after …", "The service could not be reached" and "The service took too long to answer" are matched as before (existing tests green, unchanged).
5. `services/assistant/README.md` lists the reasons a failed step can show and the new log property; the existing test "a found tool called again in a later turn runs" stays green.

## Constraints

- The web does not change: it shows the `error` it receives.
- Reasons are plain sentences in sentence case; no stack traces, no SDK wording such as "not found in registry", no protected health information (rule 12). Service messages are shown as the service wrote them, only cut in length.
- The `tool.failed` event shape of ADR 0018 does not change.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- What the model receives for an unavailable tool and agent instructions (ticket 02).
- Giving any agent more tools.
- Keeping found tools loaded across turns: on-demand loading (commit e174fc99) already makes them callable.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
