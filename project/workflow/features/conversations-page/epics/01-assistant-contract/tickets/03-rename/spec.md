# Ticket 03 · Rename a conversation

Feature: `conversations-page` · Epic: `01-assistant-contract` · Size: M · Depends on: `01-assistant-contract/01-decision-record`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/conversations-page/brief.md` ("The contract", "Decisions from the briefing" 6 and 15)
- `docs/decisions/0033-conversations-list-rename-delete.md` (written by ticket 01), `docs/decisions/0018-assistant-contract.md` (headers, errors, the title rule)
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 20)
- `.agents/skills/backend/SKILL.md`
- `docs/decisions/0005-cqrs-and-clean-boundaries.md`, `docs/decisions/0011-postgresql-for-service-persistence.md`
- `services/assistant/src/conversation/conversation.ts` (`ConversationHeader`), `conversation-title.ts`, `conversation-store.ts` (`endTurn`, `TurnEnding.title`, `TurnPause.title`), `conversation-request.ts` (`toIdentity`, `rejectRequest`, `storeUnavailableOr`), `conversation.module.ts`
- `services/assistant/src/conversation/send-turn/send-turn.handler.ts` (where the title rule is applied)
- `services/assistant/src/conversation/get-conversation/` (a use case by id, and `conversation-not-found.error.ts`)
- `services/assistant/src/conversation/create-conversation/` (a command with a validated body)
- `services/assistant/src/conversation/infrastructure/postgres-conversation-store.ts` and `postgres-conversation-store.spec.ts`
- `services/assistant/migrations/` (0003 for the title, 0004 for turns)
- `services/assistant/test/conversation.e2e-spec.ts` ("after the first turn", "correlation id and turn logs")
- `services/assistant/README.md`

## Requirement

RenameConversation gives a conversation of the Organization of the request the name a person typed.

`PATCH /conversations/:id` with `{ "title": "<text>" }` answers 200 with the conversation's header (`id`, `title`, `origin`, `createdAt`, `updatedAt`).

- The title is trimmed; empty or longer than 120 characters answers 400 `invalid_title`.
- An unknown id answers 404 `conversation_not_found`.
- `updatedAt` does not change.
- From then on the title rule never replaces that title.
- Identity headers and error shape as ADR 0018; everything is scoped to the Organization of the request. Without a database it answers as the existing endpoints do (`storeUnavailableOr`: 503 `conversation_store_unavailable`).

Each rename writes one log event `conversation.renamed` with the Organization id, the user id and the conversation id. Never the old or the new title.

## Acceptance

1. `PATCH /conversations/{id}` with `{"title":"  Sepsis review, March  "}` answers 200 with `"title": "Sepsis review, March"`, the same `id`, `origin`, `createdAt` and the same `updatedAt` the conversation had.
2. After the rename, `GET /conversations/{id}` and the entry in `GET /conversations` show the new title and the unchanged `updatedAt`; its place in the list does not change.
3. A title that is empty, only spaces, longer than 120 characters after trimming, missing or not a string answers 400 with `"code": "invalid_title"`, and the title stays as it was. A title of exactly 120 characters answers 200.
4. An id that no conversation of the Organization has answers 404 with `"code": "conversation_not_found"`.
5. A conversation of another Organization answers 404 `conversation_not_found` and keeps its title.
6. A conversation with no turn that is renamed and then asked its first question keeps the renamed title when the turn ends, however it ends (answered, stopped, failed or paused); so does a conversation renamed while its first turn runs.
7. A conversation that was never renamed still takes its title from the first question, as ADR 0018 says.
8. An id outside the allowed characters answers 400 `invalid_conversation_id`; a missing `X-Organization-Id` or `X-User-Id` answers 400 `missing_header`; without a database the answer is 503 `conversation_store_unavailable`.
9. A rename writes one `conversation.renamed` log line with `organizationId`, `userId`, `conversationId` and the correlation id, and no log line of the request carries the old or the new title.

## Constraints

- "Set by hand" is kept with the conversation, not guessed from the text: a title renamed to "New conversation" or to the words of the first question is also never replaced.
- `X-User-Role` is not required (ADR 0018 requires it only for the catalog and the turns): any member of the Organization renames any conversation of the Organization (pending row 234).
- The title is a person's words and can hold clinical text: it never reaches a log, a trace or an error message, and the `invalid_title` message does not repeat it.
- No migration or backfill for conversations stored before: every deploy starts from an empty database.
- `services/assistant/README.md` gains the endpoint and the log event, and the title rule there says a renamed title is kept.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Anything in `apps/web` or `packages/ui` (epic `03-rename`).
- The list (ticket 02) and delete (ticket 04).
- Renaming by the Assistant, a history of names, undo.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass. Tests required by AGENTS.md rule 20: the Organization scope (another Organization's conversation is never renamed and answers 404); the contract (trim, the 120 limit, `invalid_title`, `conversation_not_found`, the header answered, `updatedAt` unchanged, the answer without a database); the title rule never replacing a title set by hand, for each way a first turn ends; and the log (`conversation.renamed` with ids only, no title in any log line).
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green (`test:e2e` included).
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
