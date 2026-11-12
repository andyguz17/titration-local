# Ticket 04 · Model call logging

Feature: `assistant-strands-harness` · Epic: `01-assistant-answers` · Size: S · Depends on: `01-assistant-answers/02-send-message-stream`

## Read first

- `AGENTS.md` (rule 12: structured logs with ids, no PHI, no secrets)
- `.agents/skills/backend/SKILL.md` (logging section)
- `services/assistant/src/conversation/` (the Strands adapter and the SSE mapper from ticket 02)
- `docs/design/modules/06-admin/brief.md` (the "LLM call" audit event; model name and token counts are shown only in Audit)
- Strands hooks documentation (lifecycle hooks: before/after model invocation, before/after tool call)

## Requirement

Every turn of the Assistant leaves exactly one structured log line (JSON on one line through Nest's logger, level `log`) when the model call finishes, with the fields `event: "assistant.model_call"`, `conversationId`, `organizationId`, `userId`, `model`, `inputTokens`, `outputTokens`, `durationMs`, `outcome: "ok" | "error"`, and `errorCode` when the outcome is `error`. Every tool call leaves one line `event: "assistant.tool_call"` with `conversationId`, `organizationId`, `userId`, `tool`, `source`, `durationMs`, `outcome`. No line ever contains the person's text, the Assistant's text, tool inputs, tool outputs, the prompt or the API key.

A failed model call (invalid key, network error, refusal) also produces the `assistant.model_call` line with `outcome: "error"` and an `errorCode` from a fixed set (`authentication`, `rate_limited`, `model_error`, `refusal`, `network`), and the stream ends with `event: error` carrying the same code.

## Acceptance

1. Given a successful turn, when the terminal is read, then one `assistant.model_call` line with all the fields above and `outcome` `ok`; token fields are integers greater than zero.
2. Given the message text was `Reply with exactly the word READY`, when every log line is searched, then `READY` is not found.
3. Given the service was started with `ANTHROPIC_API_KEY=invalid-key`, when a message is posted, then the response is 200 `text/event-stream` ending with `event: error` whose `code` is `authentication`, and one `assistant.model_call` line with `outcome` `error` and `errorCode` `authentication`.
4. Given two turns on two conversations, when the lines are read, then each carries its own `conversationId`.

## Constraints

- Ids and the model id are the only identifying fields; never log headers wholesale.
- Lines are emitted from the application layer through an interface (so the PostgreSQL epic and a future audit sink can reuse them), fed by the Strands hooks in the adapter.
- The `tool_call` line is defined and tested with a fake tool now even though no tool is registered until epic 02.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Persisting audit events, sending them to Admin, OpenTelemetry exporters.
- Retrying failed model calls.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass (a unit test asserts the field set and the absence of text).
- `pnpm --filter @titration/assistant check`, `test` and `test:e2e` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
