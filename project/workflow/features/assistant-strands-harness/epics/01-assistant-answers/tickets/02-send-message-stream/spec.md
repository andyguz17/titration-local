# Ticket 02 · Send message, stream the reply

Feature: `assistant-strands-harness` · Epic: `01-assistant-answers` · Size: L · Depends on: `01-assistant-answers/01-typed-configuration-and-health`

## Read first

- `AGENTS.md` (rules 1, 2, 8, 9, 11, 12, 13, 15)
- `.agents/skills/backend/SKILL.md` (CQRS, feature folders, layers, validation at the edge, Organization scope)
- `docs/decisions/0004-services-one-folder-each.md`, `docs/decisions/0005-cqrs-and-clean-boundaries.md`
- `services/assistant/src/health/` (the pattern to follow), `services/assistant/src/config/` (from ticket 01), `services/assistant/README.md`
- `docs/design/00-product-map.md` §5 (agent-as-peer, proposes and the person accepts), `docs/design/modules/00-shell/brief.md` (Agent interactions; loading and unavailable states), `docs/reference/09-llm-assisted-authoring.md`
- Strands harness documentation: `https://strandsagents.com/docs/user-guide/harness/` and its configuration reference (`createHarness` options: `model`, `instructions`, `tools`, `mcpServers`, `session`, `memory`, `skills`, `builtinTools`, `interventions`); Strands TypeScript SDK: `AnthropicModel` from `@strands-agents/sdk/models/anthropic` (needs `@anthropic-ai/sdk`), `agent.stream()` events

## Requirement

A new feature module `conversation` holds the use case `SendMessage` (command + handler) and the Assistant harness behind an application interface. `POST /conversations/{id}/messages` with body `{ "text": string }` and the headers `X-Organization-Id` and `X-User-Id` runs one turn of the Assistant on the conversation identified by (Organization, `id`) and streams the reply as Server-Sent Events. A conversation is created on its first message; `id` is any URL-safe string chosen by the caller (1 to 128 characters of letters, digits, `-` and `_`).

The harness is created once per process with `createHarness` from `@strands-agents/harness`, using `AnthropicModel` with the configured model id and key, `instructions` loaded from an English prompt file in the service (`src/conversation/instructions.md`: the Titration Assistant, speaks of Assistant, Conversation, Plan and Organization, proposes changes and never applies them without the person's acceptance, answers briefly), `builtinTools` empty (no shell, read, write, edit, web_fetch, web_search, programmatic_tool_caller, subagent), `memory` off, `session` pointing at the configured sessions directory, `skills` pointing at the configured skills directory (empty today), `tools` empty, no MCP servers yet. Sessions are keyed by `<organizationId>/<conversationId>` so the same `id` in two Organizations never shares history.

SSE contract (`Content-Type: text/event-stream`), in order:
- `event: text` · `data: {"delta": string}` — zero or more
- `event: tool.started` · `data: {"name": string, "source": "mcp"|"local"|"skill"}` and `event: tool.finished` · `data: {"name": string}` or `event: tool.failed` · `data: {"name": string, "error": string}` — zero or more, interleaved with `text` (no tools exist yet in this ticket; the events are part of the contract and are emitted by the same mapper later)
- `event: done` · `data: {"model": string, "inputTokens": number, "outputTokens": number}` — exactly one, last, on success
- `event: error` · `data: {"code": string, "message": string}` — instead of `done` when the model call fails after the stream started

Before the stream starts, errors are plain JSON `{ "code": string, "message": string }`: 400 `missing_header` when either header is absent or blank; 400 `invalid_conversation_id`; 400 `invalid_body` when `text` is missing, not a string, empty or over 20 000 characters; 503 `assistant_unavailable` when the model is not configured.

## Acceptance

1. Given the key is set, when POSTing `{"text":"Reply with exactly the word READY and nothing else."}` to `/conversations/demo-1/messages` with both headers, then the response is `text/event-stream`, `text` deltas concatenate to a reply containing `READY`, and the last event is `done` with numeric `inputTokens` and `outputTokens` and `model` equal to the configured id.
2. Given 1 was run, when POSTing `{"text":"What single word did you reply with in your previous message? Answer with that word only."}` to the same conversation with the same headers, then the deltas contain `READY`.
3. Given 2 was run, when the service is restarted and the message of 2 is sent again, then the deltas still contain `READY` (the history was reloaded from the sessions directory).
4. Given both headers but Organization `other-org`, when sending the message of 2 to `/conversations/demo-1/messages`, then the reply does not claim a previous `READY` (a new, empty conversation of that Organization).
5. Given a POST without `X-User-Id`, then 400 with `"code":"missing_header"` and the header name in `message`.
6. Given a POST to `/conversations/bad id!/messages`, then 400 `invalid_conversation_id`.
7. Given a POST with body `{}`, then 400 `invalid_body`.
8. Given the service runs without `ANTHROPIC_API_KEY`, when POSTing a valid message, then 503 `assistant_unavailable` and nothing is written to the sessions directory.
9. Given the service runs, when listing `services/assistant/.agent/sessions`, then a folder for `northgate-health` exists after 1 and `git status --short` does not show it.
10. Given the harness configuration, when `GET /health` is read after 1, then nothing in the response or the logs contains the key.

## Constraints

- Vocabulary (rule 9): Assistant, Conversation, Plan, Organization; never "chat", "tenant" or "commit" in code identifiers that reach the outside, in the prompt file or in messages.
- Layers: controller (edge, validation, SSE writing) → application (`SendMessage` command, handler, `AssistantHarness` interface, `ConversationStore` interface) → infrastructure (Strands adapter, file-backed store via the harness session option). Domain types carry no framework or Strands types. The SSE event mapper is the only place that knows Strands event classes.
- The harness is a singleton created lazily on the first message or at start-up; without a key it is not created and the 503 path does not touch Strands.
- `effort` and `maxTokens` are not hard-coded outside configuration; defaults `medium` effort (the Claude Opus 5.5 default) and 16 000 max tokens are fine as configuration defaults.
- No PHI in fixtures or tests; the only sample Organization is `northgate-health` (Northgate Health). Tests must not call Anthropic: the handler is tested with a fake `AssistantHarness`; one e2e test covers the 400 and 503 paths.
- Dependencies allowed: `@strands-agents/harness`, `@strands-agents/sdk`, `@anthropic-ai/sdk`, `zod` if the SDK needs it. State versions in the report. Node 22+ is satisfied (repo pins 26).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency beyond these without stating it in the report.

## Out of scope

- `GET /conversations/{id}` (ticket 03), log lines per model call beyond what Nest already prints (ticket 04), the ADR (ticket 05).
- Any tool, MCP server or skill content (epic 02). PostgreSQL (epic 03).
- Interrupting a running turn; multiple concurrent turns on one conversation (reject the second with 409 `conversation_busy` only if it is free to do; otherwise leave it).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check`, `test` and `test:e2e` are green.
- The report states whether `createHarness` accepted every option named above and, if not, which SDK component replaced it (the agreed step-down rule).
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
