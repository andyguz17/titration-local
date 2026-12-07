# Epic 02 · A document belongs to its conversation

Feature: `conversation-documents` · Status: see `state.json`

## Goal

A document is attached to one conversation and dies with it. It can be deleted on its own. A turn keeps the name, kind and length of its documents, so the chips can be drawn again after a reload, and the Assistant can read any document of the conversation in later messages. The link between a document and an analysis, which belonged to a page that no longer exists, is gone.

## Why this is one testable unit

Everything is observable through the two services' endpoints with `curl`: upload a document, send a message that carries it, read the conversation back, delete the conversation, ask for the document again.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py conversation-documents up
```

Open: titration at http://localhost:5362 and the Assistant at http://localhost:3200. Ready when: `GET http://localhost:5362/health` and `GET http://localhost:3200/health` answer 200.

## Scenarios

### S1 · Upload with pages, attach, refuse another conversation

- Given: the sample `packages/ui/fixtures/documents/discharge-policy-2026.pdf`
- When: it is uploaded with `pages=12`, then attached to conversation A, then to conversation A again, then to conversation B
- Then: the upload answers 201 with `pages: 12` and `conversationId: null`; the first and second attach answer 200 with `conversationId` A; the third answers 409 `document-in-another-conversation`

### S2 · A message carries it and the conversation gives it back

- Given: a conversation and an uploaded document
- When: a turn is sent with that document id, and the conversation is read back
- Then: the turn's `documents` holds one entry with `id`, `name` "discharge-policy-2026.pdf", `mediaType` "application/pdf", `sizeBytes` and `pages` 12; the document in titration now has that conversation's id

### S3 · Delete a document

- Given: an uploaded document
- When: it is deleted and then asked for
- Then: the delete answers 204 and the document and its content answer 404 `document-not-found`

### S4 · Delete the conversation

- Given: a conversation with a document sent in a turn
- When: the conversation is deleted
- Then: within a few seconds the document answers 404 in titration

### S5 · The analysis link is gone

- Given: the running services
- When: the OpenAPI document of titration is read
- Then: it has no `LinkDocument` and no `ListAnalysisDocuments` operation and the document schema has no `analysisId`; it has `AttachDocument`, `DeleteDocument` and `DeleteConversationDocuments`

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-document-conversation-link` | M | none | Titration: a document carries `conversationId` and `pages`; upload takes `pages`; AttachDocument; the page limit |
| `02-document-delete` | M | `02-conversation-owns-documents/01-document-conversation-link` | Titration: DeleteDocument, DeleteConversationDocuments, and the sweep of documents never attached |
| `03-retire-analysis-link` | M | `02-conversation-owns-documents/02-document-delete` | Titration and MCP: LinkDocument, ListAnalysisDocuments, `analysisId` and the documents removed with an analysis are removed with every consumer |
| `04-turn-document-details` | M | `02-conversation-owns-documents/01-document-conversation-link` | Assistant: a turn attaches its documents to the conversation and stores their details; the turn context lists the conversation's documents; the reader reads any of them |
| `05-delete-with-conversation` | M | `02-conversation-owns-documents/02-document-delete` | Assistant: deleting conversations removes their documents in Titration, recorded in the same transaction and retried until done |

## Notes for the tickets

The contracts are in the feature folder's `brief.md`, "Contracts fixed by this analysis"; every ticket cites it and builds exactly that. Backend rules: `.agents/skills/backend/SKILL.md` (CQRS, one handler per use case named as in the contract, Organization scoping on every query, structured logs with ids and never a file name, tests). Nothing stored is migrated: everything is wiped on deploy, so no backfill and no reading of the old shapes.

`01-document-conversation-link` (Titration):
- A new migration after the last one adds `conversation_id` (text, null) and `pages` (integer, null) to `documents`, with an index by Organization and conversation. `analysis_id` stays until ticket 03.
- UploadDocument takes the optional form field `pages`. Rules, in `DocumentRules`: `MaxPdfPages` = 600. `pages` over 600 is 400 `document-too-many-pages` with the message "A PDF can be up to 600 pages"; `pages` not a positive integer, or sent with a media type other than `application/pdf`, is 400 `validation-failed`. A PDF without `pages` is accepted with `pages` null. Titration does not open the file to count.
- The document answered by upload, get and attach carries `pages` and `conversationId`.
- AttachDocument (`POST /documents/{id}/attach`, body `{conversationId}`): sets the conversation when the document has none; the same conversation again changes nothing and answers 200; another conversation answers 409 `document-in-another-conversation`; an unknown id, or one of another Organization, 404 `document-not-found`; an empty or missing `conversationId`, or one longer than 128 characters, 400 `validation-failed`. Logs one Information line with the Organization, document and conversation ids.
- The hand-written OpenAPI form of the upload gains `pages`. Tests: handler tests with the fakes, endpoint tests, the OpenAPI test.
- `services/titration/README.md`, Documents: the new field, route and rejections.

`02-document-delete` (Titration):
- DeleteDocument (`DELETE /documents/{id}`): removes the record, then the bytes; 204; 404 `document-not-found` for an unknown id or another Organization. If removing the bytes fails after the record is gone, log an Error with the ids and answer 204 (the record is the truth; finding bytes left without a record is not in scope).
- DeleteConversationDocuments (`DELETE /conversations/{conversationId}/documents`): removes every document of that conversation in the Organization and their bytes; 204 also when there are none; like every documents route it answers 503 `documents-unavailable` when the store is not available. Logs one Information line with the Organization and conversation ids and the count.
- The sweep: a hosted background service that, on start and then every hour, deletes documents whose `conversationId` is null and whose `createdAt` is older than `Documents:UnattachedRetention` (typed option, default 24 hours, validated to be at least one minute). It runs across Organizations by design; say so in a comment and in the README. It logs the count it removed, at Information, only when the count is above zero. The clock comes from the service's time provider so tests do not wait.
- Tests: handler and endpoint tests for both deletes including the other-Organization case; a sweep test with a fake clock (an old unattached document goes, a recent one stays, an attached one stays whatever its age).
- README: the two routes and the option.

`03-retire-analysis-link` (Titration, MCP, and any consumer found):
- Investigate first (AGENTS.md rule 2): grep the whole repo for `LinkDocument`, `linkDocument`, `ListAnalysisDocuments`, `listDocuments`, `analysisId` on documents, `titration_list_documents`, `documents_by_analysis`, and the documents count of the delete-analysis preview. The report lists every consumer found and what was done with it.
- Remove: `POST /documents/{id}/link`, `GET /analyses/{id}/documents`, their handlers, DTO fields and tests; `analysisId` from upload and from the document; the column, its index and its foreign key (a new migration); the removal of an analysis's documents in `NpgsqlAnalysisRemover` and `DeleteAnalysisHandler`; the documents count in the delete-analysis preview with its copy in the web if it shows one; the MCP tool that lists an analysis's documents (the tool that gets one document stays); in the Assistant, anything that links documents to an analysis when a Plan is approved, and any mention of that in the agent files under `services/assistant/.agent/`; in the web, `linkDocument` and `listDocuments` of `src/services/documents` with their tests.
- No compatibility path is left (AGENTS.md rule 20): tests that asserted the removed behaviour are removed or rewritten in this ticket.
- READMEs of the touched workspaces lose the removed routes and tools. `docs/design/05-pending.md` rows 124 and 127 get a dated note that the link was retired by this feature.

`04-turn-document-details` (Assistant):
- On `POST /conversations/{id}/turns` with `documents`: each id is looked up in Titration (as today), then attached to this conversation with AttachDocument before the turn is stored. 404 from Titration rejects the turn with 404 `document-not-found`; 409 rejects it with 409 `document-in-another-conversation`; Titration not answering, or no Titration address configured, is 503 `documents-unavailable` (as today). No turn is stored when any document is rejected.
- The stored turn's `documents` is `[{id, name, mediaType, sizeBytes, pages}]`; a migration is needed only if the column's shape or default changes (it is jsonb). `GET /conversations/{id}`, the `turn` event, resume and continue carry that shape. The web's hand-written contract `apps/web/src/services/assistant/assistant.contract.ts` and its readers (`stores/assistant.turns.ts`, `shell/AssistantTurnDocuments.tsx`) change in this ticket so the web keeps compiling and showing names (the chip itself is epic 03).
- The turn context: the line of documents attached to this message stays; a second line lists the other documents of the conversation, the ones of earlier turns, each with its name, id and media type, worded like the existing line: `Other documents of this conversation: "<name>" ("<id>", "<mediaType>")`. The reader tool accepts any document id of the conversation, this turn's or an earlier one's; an id that is not of this conversation is refused as today's unknown id.
- `MAX_PDF_PAGES` stays as the reader's own guard.
- The step of a read by the document reader carries the id of the document it read, as `documentId`, in the `tool.started` and `tool.finished` events and in the stored step, so the web can tell how many distinct documents a turn read. ADR 0018 is amended for it and the web's contract gains the field.
- ADR 0018 is amended, dated, for the stored shape of `documents` and for the two rejections. `services/assistant/README.md` follows.
- Logs: ids only, as today.
- Tests: request and handler specs for the attach step and both rejections; the store spec for the stored shape; the system-prompt spec for the second line; the reader spec for a document of an earlier turn.

`05-delete-with-conversation` (Assistant):
- A new table records pending removals: the Organization, the conversation id and when it was asked. `DeleteConversations` writes one row per deleted conversation in the same transaction that removes the conversations (ADR 0033: all or nothing).
- A worker in the service drains the table: on start, right after a delete, and every minute, it calls `DELETE /conversations/{conversationId}/documents` in Titration with the Organization's identity headers and removes the row on 204. Any other outcome, 503 included, leaves the row for the next pass and logs a Warning with the ids and the status, never more than once per row per pass.
- The person sees nothing of this: the delete of the conversation answers as today.
- ADR 0033 is amended, dated: documents of a deleted conversation are removed, eventually, through that table. README follows.
- Tests: the handler writes the rows in the transaction (and none when the delete rolls back); the worker removes a row on 204 and keeps it on a failure; a spec against PostgreSQL when `ASSISTANT_TEST_DATABASE_URL` is set, as the store specs do.
