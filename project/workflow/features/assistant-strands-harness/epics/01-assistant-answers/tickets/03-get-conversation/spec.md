# Ticket 03 · Get conversation

Feature: `assistant-strands-harness` · Epic: `01-assistant-answers` · Size: S · Depends on: `01-assistant-answers/02-send-message-stream`

## Read first

- `AGENTS.md` (rules 9, 11, 12)
- `.agents/skills/backend/SKILL.md` (queries, Organization scope)
- `services/assistant/src/conversation/` (from ticket 02: the `ConversationStore` interface and the file-backed implementation)
- `docs/design/modules/00-shell/brief.md` (the Conversation history and the "All chats" list that will consume this; the brief's vocabulary row says it will be renamed)

## Requirement

The use case `GetConversation` (query + handler) returns a stored conversation of the caller's Organization. `GET /conversations/{id}` with headers `X-Organization-Id` and `X-User-Id` answers `{ "id": string, "organizationId": string, "userId": string, "createdAt": ISO string, "messages": [ { "role": "user"|"assistant", "text": string, "createdAt": ISO string } ] }`. Messages are in chronological order; tool calls and tool results are not messages and are left out; `text` is the full concatenated reply of a turn. The `userId` is the one that created the conversation.

Errors are JSON `{ code, message }`: 400 `missing_header`, 400 `invalid_conversation_id`, 404 `conversation_not_found` when there is no conversation with that id in the caller's Organization (including when it exists in another Organization).

## Acceptance

1. Given the conversation `demo-1` of `northgate-health` has four messages (two turns), when `GET /conversations/demo-1` with the headers, then 200 with four messages alternating `user`, `assistant`, `user`, `assistant`, each with `text` and `createdAt`, and the top-level `id`, `organizationId`, `userId`, `createdAt`.
2. Given the same, when `GET` with `X-Organization-Id: other-org`, then 404 `conversation_not_found`.
3. Given an id that no Organization has, then 404 `conversation_not_found`.
4. Given no headers, then 400 `missing_header`.
5. Given the service is restarted, when `GET /conversations/demo-1`, then the same answer as 1.

## Constraints

- The query reads through the `ConversationStore` interface; the handler does not know whether the store is files or a database (epic 03 swaps it).
- Response field names are the contract the web will consume; do not add fields not listed here.
- Vocabulary: Conversation, never "chat", in identifiers and messages.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Listing conversations, deleting them, pagination.
- Including tool events in the history.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass (handler test with a fake store; e2e for 400 and 404).
- `pnpm --filter @titration/assistant check`, `test` and `test:e2e` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
