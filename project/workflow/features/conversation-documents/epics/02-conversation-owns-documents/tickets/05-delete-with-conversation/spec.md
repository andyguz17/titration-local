# Ticket 05 · Deleting a conversation removes its documents

Feature: `conversation-documents` · Epic: `02-conversation-owns-documents` · Size: M · Depends on: `02-conversation-owns-documents/02-document-delete`

## Read first

- `docs/modules/01-conversation/conversation-documents/brief.md` (feature brief; scenario S6 and "A document belongs to its conversation")
- `/home/andres/Helios/titration/.claude/workflow/features/conversation-documents/brief.md`, section "Contracts fixed by this analysis" (Assistant service, the last point; Titration service, `DELETE /conversations/{conversationId}/documents`), and `/home/andres/Helios/titration/.claude/workflow/features/conversation-documents/epics/02-conversation-owns-documents/epic.md`, "Notes for the tickets"
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 20)
- `.agents/skills/backend/SKILL.md`
- `services/assistant/README.md`: the paragraph on `POST /conversations/delete`, "Database" (the tables, how migrations are applied, `ASSISTANT_TEST_DATABASE_URL` under "Run"), and the `ASSISTANT_TITRATION_URL` row of "Configuration"
- `docs/decisions/0033-conversations-list-rename-delete.md` ("Delete": one transaction, all or nothing; its logs) and `docs/decisions/0018-assistant-contract.md` (identity headers; the form of a dated "## Amendment" section)
- `services/assistant/src/conversation/delete-conversations/`: `delete-conversations.handler.ts`, `delete-conversations.controller.ts`, `delete-conversations.command.ts`, `delete-conversations.request.ts` and its spec
- `services/assistant/src/conversation/conversation-store.ts` (`existingIds`, `delete`) and `infrastructure/postgres-conversation-store.ts` with `postgres-conversation-store.spec.ts` (the three specs of the delete) and `postgres-conversation-state.spec.ts` (how a spec runs against PostgreSQL when `ASSISTANT_TEST_DATABASE_URL` is set)
- `services/assistant/src/conversation/orphan-turn-closer.ts` and `waiting-turn-closer.ts` with `orphan-turn-closer.spec.ts` (work the service does by itself, on start and on a period), `services/assistant/src/conversation/conversation.module.ts`, `services/assistant/src/database/`
- `services/assistant/src/conversation/infrastructure/titration-document-library.ts` (how the service calls Titration: the base address, the headers, the time-out, what a failure logs) and `src/conversation/documents/document-library.ts`
- `services/assistant/migrations/` (the highest number; `0004_turns.sql` for the form of a table keyed by Organization)
- Titration's side of the call, built by ticket 02: `DELETE /conversations/{conversationId}/documents` in `services/titration/README.md`, Documents

## Requirement

When a person deletes Conversations, the documents attached to them are removed in Titration. The removal is recorded with the delete, so it cannot be lost, and is carried out afterwards, until done.

**Recorded with the delete.** A new table records pending removals: the Organization, the Conversation id and when the removal was asked. `DeleteConversations` writes one row per deleted Conversation in the same transaction that removes the Conversations (ADR 0033: all or nothing). A delete that is refused or rolls back writes no row.

**Carried out by a worker.** A worker in the service drains the table: on start, right after a delete, and every minute. For each row it calls `DELETE /conversations/{conversationId}/documents` in Titration with the Organization's identity headers and removes the row on 204. Any other outcome (another status, 503 `documents-unavailable` included, no answer, no Titration address) leaves the row for the next pass and logs a Warning with the Organization id, the Conversation id and the status, never more than once per row per pass.

**The person sees nothing of this.** `POST /conversations/delete` answers as today: the same statuses, the same time to answer whatever Titration does. A Conversation without documents is handled the same way (Titration answers 204).

**Documentation.** ADR 0033 gains a dated "## Amendment" section: the documents of a deleted Conversation are removed, eventually, through that table. `services/assistant/README.md` follows: the delete paragraph and the table under "Database".

## Acceptance

Observable statements; the validator checks them from the outside.

1. With two documents attached to a Conversation, `POST /conversations/delete` with its id answers 204 and `GET /conversations/{id}` answers 404 `conversation_not_found`, as today.
2. Within 60 seconds both documents, and their content, answer 404 `document-not-found` in Titration.
3. A document attached to a Conversation that was not deleted still answers 200 with its `conversationId`.
4. Deleting a Conversation that has no documents answers 204.
5. A delete that names one existing and one unknown Conversation answers 404 `conversation_not_found`; nothing is deleted and the documents of the existing one stay.
6. The handler writes one row per deleted Conversation in the transaction of the delete: the spec "records a pending removal of the documents for each deleted Conversation in the same transaction" passes.
7. A delete that rolls back writes none: the spec "records no pending removal when the delete rolls back" passes.
8. The worker removes a row when Titration answers 204 and keeps it on any other outcome, a 503 included, warning once with the ids and the status: the specs "removes the row when Titration answers 204" and "keeps the row and warns once when Titration does not answer 204" pass.
9. A spec runs the rows against PostgreSQL when `ASSISTANT_TEST_DATABASE_URL` is set, as the store specs do, and is skipped with its reason otherwise.
10. `docs/decisions/0033-conversations-list-rename-delete.md` has a dated "## Amendment" section about the documents; `services/assistant/README.md` names `DELETE /conversations/{conversationId}/documents`.

## Constraints

- `AGENTS.md` rule 11: one place for each thing. The handler decides, the store writes the Conversations and the rows in one transaction, the worker drains; the call to Titration goes through a seam with a Titration adapter, as the document library does. The controller does not change its contract.
- The table has `organization_id` as the first column of its primary key and every statement on it filters by Organization, except the worker's read of what is pending, which works across Organizations by design and says so in a comment and in the README.
- The migration is a new file with the next free number after the highest in `services/assistant/migrations/` when the ticket is implemented (other tickets of this feature may add migrations too). An applied migration is never edited.
- Nothing stored is migrated or backfilled: everything is wiped on deploy. Conversations deleted before this ticket get no row.
- `AGENTS.md` rule 12: `conversation.deleted` stays as it is. The worker logs ids and a status; never a title, a question, a file name or a body.
- No test waits on the wall clock: the worker's period is driven by a fake timer or by calling a pass directly.
- The worker never stops the service and never blocks or fails the delete: Titration down means rows wait.
- ADR 0033 is amended in place with a dated section; no copy of the document.
- Vocabulary: Conversation, Organization, Assistant; never "chat", never "tenant".
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- `DELETE /conversations/{conversationId}/documents` itself and the sweep of documents never attached: `02-conversation-owns-documents/02-document-delete`.
- Attaching a turn's documents to its Conversation: `02-conversation-owns-documents/04-turn-document-details`.
- Deleting a document when its chip is removed, or when the person leaves without sending: epic `03-attach-and-send`.
- Telling the person that documents were removed, a count of them, or an undo.
- A limit of attempts, a dead-letter table or an alert for rows that never drain.

## Definition of done

- The handler specs (rows written in the transaction, none on a rollback), the worker specs (204, a failure) and the PostgreSQL spec pass; the existing ones still pass.
- `pnpm --filter @titration/assistant check`, `pnpm --filter @titration/assistant test` and `pnpm --filter @titration/assistant test:e2e` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
