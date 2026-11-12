# Ticket 02 · Unavailable tool guidance

Feature: `assistant-context-and-tools` · Epic: `02-tool-failure-reasons` · Size: S · Depends on: `02-tool-failure-reasons/01-failed-step-keeps-reason`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-context-and-tools/brief.md` (decision 4)
- `docs/decisions/0020-assistant-skills-agents-and-client-tools.md` (decision 4, deferred tools; how amendments are written)
- `services/assistant/src/conversation/infrastructure/turn-toolbox.ts` (`findCalled`, the hook that loads an allowed deferred tool on demand) and `turn-toolbox.spec.ts`
- `services/assistant/src/conversation/infrastructure/try-block-limit.ts` (a hook that refuses a call with its own text)
- `services/assistant/src/conversation/infrastructure/strands-assistant-harness.spec.ts` (tests around lines 1002 and 1060)
- `services/assistant/.agent/agents/block-author.md` (front matter: fixed list, `discover: []`) and `.agent/README.md`
- `services/assistant/src/conversation/tools/README.md` (`search_tools` and the earlier-turn behaviour)

## Requirement

When an agent calls a tool that is neither in its registry nor allowed to it as a deferred tool, the call is refused before it runs and the model receives:

```
<tool> is not available to you. Use only the tools in your list; if the task needs something else, say so in your answer.
```

The person's failed line stays the one of ticket 01 (`<tool> is not available to the Block author`). The Block author's instructions say the same in its own words: it works only with the tools it was given, never calls another tool, and reports in its answer what it could not do so the Assistant can act. `turn-toolbox.spec.ts` gains direct tests of the on-demand hook: an allowed deferred tool called without a search is loaded and runs; a tool outside the agent's patterns is refused with the sentence above.

ADR 0020 gains a dated amendment (2026-11-09, "Found tools across turns and unavailable tools") recording: a new turn starts with the fixed tools; a deferred tool the agent may use is loaded when called, so a tool found in an earlier turn stays callable; a tool the agent may not use is refused with a reason for the model and for the person; a failed step always carries its reason (the order of ticket 01).

## Acceptance

1. Unit tests show both behaviours of the hook for an agent with `discover: ["*"]` and for one with `discover: []`, and that the refused call produces the model-facing sentence and the person-facing reason of ticket 01.
2. Given the stack is up, when a person on an analysis Editor asks "Which SQL views can I query? List five" and then "List five more", both turns answer with view names and the second turn shows no failed step that reads "The tool reported an error".
3. `services/assistant/.agent/agents/block-author.md` contains the rule; the knowledge file guards pass.
4. `docs/decisions/0020-assistant-skills-agents-and-client-tools.md` ends with the amendment; `src/conversation/tools/README.md` agrees with it.

## Constraints

- No agent gains or loses a tool; front matter lists do not change.
- Prompt text for agents lives in `.agent` files; the refusal sentence is a tool result, placed where the other refusal texts are.
- Vocabulary: Assistant, Conversation, Block author as the Conversation shows it (rule 9).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Deciding which extra tools the Block author should have.
- Persisting found tools as loaded across turns.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
