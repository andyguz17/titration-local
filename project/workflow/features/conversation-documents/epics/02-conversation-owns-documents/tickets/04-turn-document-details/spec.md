# Ticket 04 · A turn attaches its documents and keeps their details

Feature: `conversation-documents` · Epic: `02-conversation-owns-documents` · Size: M · Depends on: `02-conversation-owns-documents/01-document-conversation-link`

## Read first

- `docs/modules/01-conversation/conversation-documents/brief.md` (feature brief; "Contracts and data", scenario S2)
- `/home/andres/Helios/titration/.claude/workflow/features/conversation-documents/brief.md`, section "Contracts fixed by this analysis" (Assistant service, the first three points), and `/home/andres/Helios/titration/.claude/workflow/features/conversation-documents/epics/02-conversation-owns-documents/epic.md`, "Notes for the tickets"
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 20)
- `.agents/skills/backend/SKILL.md`
- `services/assistant/README.md`: "Send a turn" (the errors before the stream, the last sentences on `documents`), the **Turn** shape, "Agents" (the document reader), "Database" (`turns.documents`), and the `ASSISTANT_TITRATION_URL` row of "Configuration"
- `docs/decisions/0018-assistant-contract.md` (the turn, its `documents`; the form of its dated "## Amendment" sections) and `docs/decisions/0033-conversations-list-rename-delete.md`
- `services/assistant/src/conversation/send-turn/`: `send-turn.handler.ts` (`attachedDocuments`, `startTurn`), `send-turn.controller.ts` (how `DocumentNotFoundError` and `DocumentsUnavailableError` become 404 and 503), `send-turn.request.ts`, `turn-event.ts`, `turn-rejection.ts`, `send-turn.handler.spec.ts`, `send-turn.request.spec.ts`
- `services/assistant/src/conversation/documents/` (`document-library.ts`: `DocumentLibrary`, `DocumentSummary`, `AttachedDocument`; the two errors) and `src/conversation/infrastructure/titration-document-library.ts` with its spec
- `services/assistant/src/conversation/turn.ts` (`documents` of a turn), `conversation-store.ts`, `infrastructure/postgres-conversation-store.ts` and its spec, `services/assistant/migrations/0011_turn_documents.sql`
- `services/assistant/src/conversation/infrastructure/system-prompt.ts` (`documentLine`, `documentsBlock`, the context block) with `system-prompt.spec.ts` and `turn-system-prompt.spec.ts`
- `services/assistant/src/conversation/infrastructure/document-reader-tool.ts` (`DocumentReadScope.documentIds`, `documentToRead`, `MAX_PDF_PAGES`) with its spec, and `harness-agent-factory.ts` (where the scope is built)
- `services/assistant/src/conversation/assistant-event.ts` (`tool.started`, `tool.finished`), `turn.ts` (`TurnActionStep`), `infrastructure/strands-event-mapper.ts` with its spec (the `delegate_document_reader` call), `send-turn/turn-recorder.ts` with its spec (how events become stored steps)
- `services/assistant/src/conversation/resume-turn/` and `continue-turn/` (they carry the turn's documents), `get-conversation/get-conversation.handler.ts`, `services/assistant/test/conversation.e2e-spec.ts`
- `services/assistant/.agent/agents/assistant.md` and `document-reader.md` (what they say about documents)
- Web: `apps/web/src/services/assistant/assistant.contract.ts` (`documents?: string[]`, twice), `apps/web/src/stores/assistant.turns.ts`, `apps/web/src/shell/AssistantTurnDocuments.tsx` and its test, `apps/web/src/stores/assistant.ts`
- Titration's side of the call, built by ticket 01: `POST /documents/{id}/attach` in `services/titration/README.md`, Documents

## Requirement

A document sent with a message becomes a document of that Conversation, and the turn keeps what its chip needs.

**Attach on send.** On `POST /conversations/{id}/turns` with `documents` (ids, at most ten, as today), each id is looked up in Titration as today and then attached to this Conversation with AttachDocument (`POST /documents/{id}/attach`, body `{conversationId}`, the turn's identity headers) before the turn is stored.

- 404 from Titration rejects the turn with 404 `document-not-found`.
- 409 from Titration rejects the turn with 409 `document-in-another-conversation`.
- Titration not answering, or no Titration address configured, is 503 `documents-unavailable`. A turn with documents is never accepted with documents it could not look up and attach; a turn without documents is not affected.
- No turn is stored and no model call is made when any document is rejected.
- A document already attached to this Conversation is accepted again (Titration answers 200).

**The stored turn.** A turn's `documents` is `[{id, name, mediaType, sizeBytes, pages}]` instead of a list of ids: `pages` is the number Titration holds, or null. `GET /conversations/{id}`, the `turn` event of the stream, a resume and a Continue carry that shape. A turn without documents carries `[]`. A migration is added only if the column's shape or default has to change (it is jsonb).

**The turn context.** The line of the documents attached to this message stays as it is. A second line lists the other documents of the Conversation, the ones of earlier turns, each with its name, id and media type, worded like the existing line and joined the same way: `Other documents of this conversation: "<name>" ("<id>", "<mediaType>")`. It is absent when there are none. A document sent again is listed once, with this message.

**The reader.** The document reader's tool accepts any document id of the Conversation, this turn's or an earlier one's. An id that is not of this Conversation is refused as an unknown id is today. `MAX_PDF_PAGES` stays as the reader's own guard.

**The step of a read.** The step of a read by the document reader carries the id of the document it read, as `documentId`: in the `tool.started` and `tool.finished` events of the stream and in the stored step of the turn (`steps` in `GET /conversations/{id}`). The web tells from it how many distinct documents a turn read. Steps of other tools carry no `documentId`.

**The web keeps compiling and showing names.** The hand-written contract `apps/web/src/services/assistant/assistant.contract.ts` and its readers (`stores/assistant.turns.ts`, `shell/AssistantTurnDocuments.tsx`) take the new shape, so the thread shows each document's name from the turn. The contract also gains the optional `documentId` on the `tool.started` and `tool.finished` events and on a stored tool step. Nothing else changes in the web here.

**Documentation.** ADR 0018 gains a dated "## Amendment" section for the stored shape of `documents`, for the two rejections (404 `document-not-found`, 409 `document-in-another-conversation`) and for `documentId` on the step of a read. `services/assistant/README.md` follows: Send a turn, the Turn shape, Database.

## Acceptance

Observable statements; the validator checks them from the outside.

1. A turn sent with one uploaded document id streams: the first event is `turn`, no `error` event is sent, and the stream ends with `done` or `paused`. The `turn` event's data carries `documents` with one entry whose `id` is the document's and whose `name` is the file's.
2. `GET /conversations/{id}` then shows that turn with `documents` holding exactly one entry with exactly the fields `id`, `name`, `mediaType`, `sizeBytes`, `pages`; for the sample uploaded with `pages=12`: `name` "discharge-policy-2026.pdf", `mediaType` "application/pdf", `sizeBytes` the file's size, `pages` 12.
3. `GET /documents/{id}` in Titration then shows `conversationId` equal to the Conversation's id.
4. The same document sent in a turn of another Conversation answers 409 with `code` `document-in-another-conversation`; that Conversation has no new turn.
5. A turn with a document id Titration does not have answers 404 with `code` `document-not-found`; no turn is stored. A turn with one good and one rejected document stores no turn either.
6. The same document sent again in a later turn of its own Conversation is accepted, and that turn's `documents` holds it with the same details.
7. A turn sent without `documents` is stored with `documents` equal to `[]`.
8. A turn with documents is rejected with 503 `documents-unavailable`, and nothing is stored, when Titration does not answer the lookup or the attach and when no Titration address is configured: the specs "rejects a turn with documents when Titration does not answer" and "rejects a turn with documents when no Titration address is configured" in `send-turn.handler.spec.ts` pass.
9. The context of a turn lists the documents of earlier turns on a second line, `Other documents of this conversation: "<name>" ("<id>", "<mediaType>")`, apart from the ones attached to the message, and has no such line when there are none: the spec "lists the other documents of the Conversation on a line that starts with Other documents of this conversation" in `system-prompt.spec.ts` passes.
10. The reader reads a document of an earlier turn and refuses an id that is not of the Conversation: the specs "reads a document of an earlier turn of the Conversation" and "refuses an id that is not one of the documents of the Conversation" in `document-reader-tool.spec.ts` pass.
11. `docs/decisions/0018-assistant-contract.md` and `services/assistant/README.md` name `document-in-another-conversation` and `documentId`.
12. `pnpm --filter @titration/web check` is green and the thread still shows a turn's document by name (`AssistantTurnDocuments.test.tsx` passes).

13. A read by the document reader shows the document it read: the `tool.started` and `tool.finished` events of that call and its stored step carry `documentId`, and a step of another tool carries none. The spec "carries the id of the document a delegate_document_reader call read as documentId" in `strands-event-mapper.spec.ts` passes; in a stored turn, every step named `delegate_document_reader` has a `documentId` that is one of the Conversation's documents.

## Constraints

- `AGENTS.md` rule 11: the lookup and the attach go through the `DocumentLibrary` seam and its Titration adapter; the handler learns no HTTP. The request keeps validating `documents` at the edge, as today.
- Every call to Titration carries the turn's Organization and identity headers; every query on turns stays scoped to the Organization and the Conversation.
- `AGENTS.md` rule 12: logs carry ids, the media type, the size and a status; never a file name, a question or cited text. A rejection logs one line with the ids and the reason.
- `AGENTS.md` rule 20: specs that pinned a list of ids, that the reader reads only the documents of the turn (for example "reads the document of the turn when the model names one of an earlier turn or none"), or that documents are listed by id while no Titration address is configured ("lists the documents by id and does not ask Titration when documents are not configured"), are rewritten to the new rule in this ticket. No reading of the old stored shape is kept: everything stored is wiped on deploy, nothing is migrated or backfilled.
- The contract change and every consumer in the same change: the service, its unit and e2e specs, the web's contract and readers, ADR 0018 (amended in place, dated), the README.
- A migration, if one is needed, is a new file with the next free number after the highest in `services/assistant/migrations/` when the ticket is implemented. An applied migration is never edited.
- The agent files state what exists (the Assistant can read any document of the Conversation); they do not script how an answer is worded.
- Vocabulary: Assistant, Conversation, Organization; never "chat", never "tenant".
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- AttachDocument, `pages` and `conversationId` in Titration: `02-conversation-owns-documents/01-document-conversation-link`.
- Removing a Conversation's documents when it is deleted: `02-conversation-owns-documents/05-delete-with-conversation`.
- `citations` in `sources`, the links `/documents/<id>?page=&cite=` and the amendment of ADR 0018 for them: epic `05-cited-passage`.
- The document chip in the thread and in the composer, uploading, the queue, "Read the document" in the progress line: epics `01-ui-parts` and `03-attach-and-send`.
- The document on the right: epic `04-document-on-the-right`.
- How the Assistant words an answer about a document it cannot read.

## Definition of done

- Request and handler specs for the attach step, both rejections and both 503 cases, the store spec for the stored shape, the system-prompt spec for the second line, the reader spec for a document of an earlier turn and the event-mapper spec for `documentId` pass; the existing ones still pass.
- `pnpm --filter @titration/assistant check`, `pnpm --filter @titration/assistant test` and `pnpm --filter @titration/assistant test:e2e` are green; `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
