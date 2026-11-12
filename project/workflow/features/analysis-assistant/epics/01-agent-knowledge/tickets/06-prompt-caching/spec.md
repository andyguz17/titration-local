# Ticket 06 · Prompt caching

Feature: `analysis-assistant` · Epic: `01-agent-knowledge` · Size: S · Depends on: `01-agent-knowledge/03-deferred-tools-and-search`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/analysis-assistant/brief.md` (decision 8)
- `AGENTS.md` (rules 1, 2, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `docs/decisions/0010-strands-harness-for-the-assistant.md`
- `services/assistant/src/conversation/infrastructure/harness-agent-factory.ts` (where the Anthropic model is configured), `logger-assistant-telemetry.ts` and the model-call log (`assistant.model`: the `usage` fields it writes today), `src/config/app-config.ts`
- The Anthropic prompt caching documentation as the `@strands-agents/sdk` Anthropic provider exposes it (its README or types in `node_modules/@strands-agents/sdk`)
- `services/assistant/README.md`, "Configuration"

## Requirement

The system prompt and the tool definitions of every model call are marked for Anthropic prompt caching, so the second and later calls of a turn and of a Conversation read them from the cache instead of paying for them again.

- The cache breakpoints are the system prompt (after the page guide, which changes per page kind) and the tool definitions; the message history is not marked.
- The `assistant.model` log line gains `cacheWriteInputTokens` and `cacheReadInputTokens` from the API usage, 0 when absent.
- `ASSISTANT_PROMPT_CACHE` (`true` by default) turns it off for experiments; documented in the README.
- The configuration uses the provider's own option; the harness is not forked (ADR 0010).

## Acceptance

1. Given a Conversation with one answered turn, when a second turn runs, then its first `assistant.model` line has `cacheReadInputTokens` greater than 0.
2. Given one turn that calls a tool (so there are two model calls), when the log is read, then the second call of that turn has `cacheReadInputTokens` greater than 0.
3. Given `ASSISTANT_PROMPT_CACHE=false`, when a turn runs, then every `assistant.model` line has `cacheReadInputTokens` 0 and `cacheWriteInputTokens` 0.
4. Given the unit tests, when they run, then one asserts the request sent to the provider carries the cache marker on the system prompt and on the tools, and none on messages.

## Constraints

- No change to the events, the contract or the stored turns.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Caching of message history; cost reporting (pending row 112).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
