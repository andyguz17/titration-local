# Ticket 04 · Delete one or several conversations

Feature: `conversations-page` · Epic: `01-assistant-contract` · Size: L · Depends on: `01-assistant-contract/01-decision-record`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/conversations-page/brief.md` ("The contract", "Decisions from the briefing" 9, 10 and 15)
- `docs/decisions/0033-conversations-list-rename-delete.md` (written by ticket 01), `docs/decisions/0018-assistant-contract.md` (headers, errors, Stop, waiting turns, orphans), `docs/decisions/0016-product-first-assistant-deferral.md` (what is reopened)
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 20)
- `.agents/skills/backend/SKILL.md`
- `docs/decisions/0005-cqrs-and-clean-boundaries.md`, `docs/decisions/0011-postgresql-for-service-persistence.md`, `docs/decisions/0010-strands-harness-for-the-assistant.md`
- `services/assistant/src/conversation/conversation-store.ts` (every method that writes a turn or the state), `conversation-request.ts`, `conversation.module.ts`
- `services/assistant/src/conversation/running-turns.ts` (`stop`, `released`) and `stop-turn/` (how a turn in progress is stopped and awaited)
- `services/assistant/src/conversation/send-turn/turn-runner.ts`, `send-turn/turn-recorder.ts` (what a stopped turn still stores when it ends)
- `services/assistant/src/conversation/waiting-turn-closer.ts`, `orphan-turn-closer.ts`
- `services/assistant/src/conversation/infrastructure/postgres-conversation-store.ts` and `postgres-conversation-store.spec.ts`, `infrastructure/turn-session-storage.ts`
- `services/assistant/migrations/` (0001, 0004 for the tables; 0014 as the precedent for removing a conversation with its turns and its state)
- `services/assistant/src/conversation/get-conversation/conversation-not-found.error.ts`
- `services/assistant/test/conversation.e2e-spec.ts` ("POST /conversations/:id/turns/:turnId/stop", "without a database", "correlation id and turn logs")
- `services/assistant/README.md`

## Requirement

DeleteConversations removes one or several conversations of the Organization of the request, for good.

`POST /conversations/delete` with `{ "ids": ["..."] }` (1 to 200 ids) answers 204.

- Every turn in progress in those conversations is stopped first.
- The conversations, their turns and their session state are removed in one transaction.
- An id that does not exist in the Organization answers 404 `conversation_not_found` and nothing is deleted.
- An empty or oversized list answers 400 `invalid_request`.
- Identity headers and error shape as ADR 0018; everything is scoped to the Organization of the request. Without a database it answers as the existing endpoints do (`storeUnavailableOr`: 503 `conversation_store_unavailable`).

A conversation in which the Assistant is working is deleted like any other: its work is stopped, and nothing that work does afterwards brings the conversation, a turn or its state back.

Each delete writes one log event `conversation.deleted` with the Organization id, the user id and the conversation ids. Never a title or a question.

## Acceptance

1. `POST /conversations/delete` with one id of the Organization answers 204 with no body; `GET /conversations/{id}` then answers 404 `conversation_not_found` and the conversation is no longer in `GET /conversations` nor counted in its `total`.
2. With several ids of the Organization, all are removed and the answer is 204.
3. With several ids of which one does not exist in the Organization, the answer is 404 with `"code": "conversation_not_found"` and every conversation named is still there, with its turns.
4. An id of a conversation of another Organization counts as not existing: 404, nothing deleted in either Organization.
5. `{"ids": []}`, a body with no `ids`, `ids` that is not a list of strings, and a list of 201 ids answer 400 with `"code": "invalid_request"` and nothing is deleted. A list of 200 ids of the Organization answers 204.
6. A conversation with turns and stored session state leaves nothing behind: its turns and its state are removed with it, in the same transaction; when the transaction fails nothing is removed and the answer is an error.
7. A conversation with a turn in progress: the delete answers 204, the stream of that turn ends, `GET /conversations/{id}` answers 404 and still answers 404 ten seconds later, and the conversation never comes back to `GET /conversations`.
8. A conversation whose last turn waits for the page or for the person (`waiting`) is deleted like any other.
9. A missing `X-Organization-Id` or `X-User-Id` answers 400 `missing_header`; without a database the answer is 503 `conversation_store_unavailable`.
10. A delete writes one `conversation.deleted` log line with `organizationId`, `userId`, `conversationIds` and the correlation id, and no log line of the request carries a title or a question.

## Constraints

- All or nothing (decision 10): either every conversation named is removed or none is. Turns are stopped only once every id is known to exist in the Organization, so a refused delete does not stop anybody's work.
- The delete waits for the stopped turns to let go before it removes anything, and the late writes of a stopped turn (its ending, its progress, its state) never create rows for a deleted conversation.
- `X-User-Role` is not required: any member of the Organization deletes any conversation of the Organization (pending row 234).
- An id that appears twice in the list counts once.
- What a conversation saved elsewhere (analyses, reports, tasks in `titration`) is not touched: this service removes only its own rows.
- Titles and questions can hold clinical text: they never reach a log, a trace or an error message.
- `services/assistant/README.md` gains the endpoint and the log event.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Anything in `apps/web` or `packages/ui` (epic `04-select-and-delete`), the Tasks origin text (ticket `04-select-and-delete/03-task-origin-deleted`).
- Deleting by the Assistant, by a schedule or by a retention rule; a bin, undo or restore.
- A single-conversation `DELETE /conversations/:id`: the contract has one endpoint for one or several.
- The list (ticket 02) and rename (ticket 03).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass. Tests required by AGENTS.md rule 20: the Organization scope (another Organization's conversation is never deleted and makes the request 404 with nothing removed); the contract (204, `conversation_not_found`, `invalid_request` and its bounds, the answer without a database); all or nothing, including a failure in the middle of the transaction; a turn in progress stopped before the removal and unable to write the conversation back; turns and session state removed with the conversation (the store's PostgreSQL test); and the log (`conversation.deleted` with ids only, no title or question in any log line).
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green (`test:e2e` included, and the store's PostgreSQL tests with `ASSISTANT_TEST_DATABASE_URL`).
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
