# Ticket 02 · The list of conversations: first question, search, dates, pages, total

Feature: `conversations-page` · Epic: `01-assistant-contract` · Size: M · Depends on: `01-assistant-contract/01-decision-record`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/conversations-page/brief.md` ("The contract", "Decisions from the briefing" 3, 8, 12 and 13)
- `docs/decisions/0033-conversations-list-rename-delete.md` (written by ticket 01), `docs/decisions/0018-assistant-contract.md` (headers, errors, `GET /conversations`)
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 20)
- `.agents/skills/backend/SKILL.md`
- `docs/decisions/0005-cqrs-and-clean-boundaries.md`, `docs/decisions/0011-postgresql-for-service-persistence.md`
- `services/assistant/src/conversation/list-conversations/` (controller, handler, query)
- `services/assistant/src/conversation/conversation.ts` (`ConversationSummary`), `conversation-store.ts` (`list`), `conversation-request.ts` (headers, `rejectRequest`, `storeUnavailableOr`)
- `services/assistant/src/conversation/infrastructure/postgres-conversation-store.ts` and `postgres-conversation-store.spec.ts`
- `services/assistant/src/conversation/get-catalog/get-catalog.request.ts` (how a query string is validated today)
- `services/assistant/migrations/` (0001, 0003, 0004)
- `services/assistant/test/conversation.e2e-spec.ts` ("POST and GET /conversations", "without a database")
- `services/assistant/README.md`

## Requirement

ListConversations answers every conversation of the Organization of the request, in pages, with a total, and can be narrowed by a search and by a date range.

`GET /conversations?q=&updatedFrom=&updatedTo=&cursor=&limit=` answers 200 `{ "conversations": [...], "total": <number matching q and the dates>, "nextCursor": <string or null> }`, newest `updatedAt` first.

- `q`: case-insensitive part of the title or of the first question.
- `updatedFrom` inclusive and `updatedTo` exclusive, ISO 8601 instants, compared with `updatedAt`.
- `limit` 1 to 200, default 50.
- `cursor` is the `nextCursor` of the previous answer, opaque. `nextCursor` is null when the answer holds the last conversations that match.
- Each entry keeps today's fields (`id`, `title`, `origin`, `createdAt`, `updatedAt`, `turnCount`, `page`, `item`, `selection`) and gains `firstQuestion`: the question of its first turn, or null while it has no turn.
- `total` counts every conversation that matches `q` and the dates, whatever `cursor` and `limit` are.
- A bad parameter answers 400 `invalid_request`.
- The cap of 200 conversations is gone: following `nextCursor` reaches every conversation.
- Identity headers and error shape as ADR 0018; everything is scoped to the Organization of the request. Without a database it answers as today (`storeUnavailableOr`: 503 `conversation_store_unavailable`).

A parameter that is absent does not narrow the list.

## Acceptance

1. With no conversation in the Organization, `GET /conversations` answers 200 `{"conversations":[],"total":0,"nextCursor":null}`.
2. With five conversations, `GET /conversations` answers the five newest `updatedAt` first, `"total": 5`, `"nextCursor": null`; each entry has the nine fields of today plus `firstQuestion`.
3. A conversation with no turn has `"firstQuestion": null`; once its first turn is stored, `firstQuestion` is that turn's question, whole, and it stays the first question after later turns.
4. With five conversations and `limit=2`, three requests that follow `nextCursor` answer 2, 2 and 1 conversations, in order, none twice and none missing; `total` is 5 in the three answers; `nextCursor` is a string in the first two and null in the last.
5. With no `limit` and more than 50 conversations, the answer holds 50. With 205 conversations, `limit=200` answers 200 and a `nextCursor`, and the next page answers the other 5; `total` is 205.
6. `q` matches part of the title or part of the first question without regard to case; a conversation whose title and first question do not contain the text is not listed; `total` counts only the matches.
7. `updatedFrom` set to a conversation's `updatedAt` lists that conversation and the newer ones; `updatedTo` set to the same value lists only the older ones; both together give the range; `q` and the dates combine.
8. `limit=0`, `limit=201`, `limit=abc`, an `updatedFrom` or `updatedTo` that is not an ISO 8601 instant, and a `cursor` the service did not give answer 400 with `"code": "invalid_request"` and a `correlationId`.
9. A conversation of another Organization is never in the list and never counted in `total`, with or without `q`.
10. Without `X-Organization-Id` or `X-User-Id` the answer is 400 `missing_header`; without a database it is 503 `conversation_store_unavailable`.

## Constraints

- The body stays the object `{"conversations": [...]}` the service answers today and gains `total` and `nextCursor`; no field of an entry is removed or renamed.
- The search text is matched as written: a `%` or a `_` in `q` is a character, not a wildcard.
- The values of `updatedFrom` and `updatedTo` are compared at the precision `updatedAt` is answered with, so a value read from an answer and sent back as `updatedFrom` includes that conversation and as `updatedTo` excludes it.
- Pages do not repeat or skip a conversation when two share the same `updatedAt`.
- Search, dates, order, pages and the total are done by the store's query, never by reading every conversation into the service.
- The log line of the list keeps its ids and the count; it never carries `q`, a title or a question (they can hold clinical text).
- The first question is the person's words: it never reaches a log, a trace or an error message.
- This ticket does not touch `apps/web`: the web client is adapted by ticket `02-page/01-web-client`.
- `services/assistant/README.md` describes the new `GET /conversations` and no longer says "at most 200".
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Rename and delete (tickets 03 and 04).
- Anything in `apps/web` or `packages/ui`.
- Filtering by person or by permission (pending row 234); what a conversation saved; the Saved something and Nothing saved filters.
- The decision records (ticket 01).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass. Tests required by AGENTS.md rule 20: the Organization scope of the list and of `total` (another Organization's conversation is never listed or counted, with and without `q`); the contract (each parameter, its bounds and `invalid_request`, the order, the pages, `total`, `nextCursor`, `firstQuestion`, the answer without a database); and that no log line of the list carries `q`, a title or a question.
- A test that contradicts the new contract (the cap of 200) changes or goes in this ticket.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green (`test:e2e` included).
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
