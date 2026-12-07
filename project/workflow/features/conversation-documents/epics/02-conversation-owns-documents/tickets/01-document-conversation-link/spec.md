# Ticket 01 · A document carries its conversation and its pages

Feature: `conversation-documents` · Epic: `02-conversation-owns-documents` · Size: M · Depends on: none

## Read first

- `docs/modules/01-conversation/conversation-documents/brief.md` (feature brief; "Contracts and data")
- `/home/andres/Helios/titration/.claude/workflow/features/conversation-documents/brief.md`, section "Contracts fixed by this analysis" (Titration service), and `/home/andres/Helios/titration/.claude/workflow/features/conversation-documents/epics/02-conversation-owns-documents/epic.md`, "Notes for the tickets"
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 20)
- `.agents/skills/backend/SKILL.md`
- `services/titration/README.md`, sections "Documents" and "Contract" (the list of operation ids)
- `docs/decisions/0018-assistant-contract.md` (identity headers, the Assistant reads documents from Titration) and `docs/decisions/0033-conversations-list-rename-delete.md`
- `services/titration/Titration.Api/Documents/DocumentsEndpoints.cs` (the routes, the hand-written `UploadForm`, `ReadForm`) and `DocumentsAvailableFilter.cs`
- `services/titration/Titration.Application/Documents/`: `DocumentDto.cs`, `DocumentRejections.cs`, `IDocumentReader.cs`, `IDocumentWriter.cs`, `UploadDocument/`, `GetDocument/`, `LinkDocument/` (the shape of a command that changes a document and logs one line)
- `services/titration/Titration.Domain/Documents/Document.cs` and `DocumentRules.cs`
- `services/titration/Titration.Infrastructure/Documents/NpgsqlDocumentReader.cs`, `NpgsqlDocumentWriter.cs` and `services/titration/Titration.Infrastructure/Database/Migrations/014_documents.sql`
- `services/titration/Titration.Tests/Documents/`: `DocumentHandlerTests.cs`, `DocumentEndpointTests.cs`, `DocumentsOpenApiTests.cs`, `DocumentsUnavailableTests.cs`, `InMemoryDocuments.cs`

## Requirement

A document of the Titration service knows the Conversation it belongs to and its number of pages.

**The document.** Upload, get and attach answer the document with two new fields: `pages` (integer or null) and `conversationId` (string or null). Both are null when unknown. `analysisId` stays as it is until ticket 03.

**UploadDocument** (`POST /documents`) takes the optional form field `pages`, the number of pages of a PDF, as the client counted it. Titration does not open the file to count.

- `DocumentRules.MaxPdfPages` is 600.
- `pages` over 600: 400 `document-too-many-pages` with the message "A PDF can be up to 600 pages".
- `pages` that is not a positive integer, or sent with a media type other than `application/pdf`: 400 `validation-failed`.
- A PDF without `pages` is accepted, with `pages` null.
- A rejected upload stores nothing.
- The hand-written OpenAPI form of the upload gains `pages` (integer).

**AttachDocument** (`POST /documents/{id}/attach`, body `{conversationId}`, operation id `AttachDocument`) gives the document its Conversation.

- The document has none: it is set; 200 with the document.
- The same Conversation again: nothing changes; 200 with the document.
- Another Conversation: 409 `document-in-another-conversation`; the document keeps the one it had.
- An unknown id, or a document of another Organization: 404 `document-not-found`.
- `conversationId` empty, missing, or longer than 128 characters: 400 `validation-failed`.
- One log line at Information with the Organization, document and Conversation ids.

Titration does not know Conversations: `conversationId` is an opaque id of the Assistant service, never looked up, scoped by Organization like everything else. The same `conversationId` in two Organizations names two unrelated things.

`services/titration/README.md`, Documents: the two fields, the route, the form field and the rejections; the Contract section lists `AttachDocument`.

## Acceptance

Observable statements; the validator checks them from the outside.

1. `POST /documents` with a PDF and `pages=12` answers 201 with `pages` 12 and `conversationId` null; `GET /documents/{id}` answers the same two values.
2. `POST /documents` with a PDF and no `pages`, and with a text file and no `pages`, answer 201 with `pages` null.
3. `POST /documents` with a PDF and `pages=601` answers 400 with `code` `document-too-many-pages` and `message` "A PDF can be up to 600 pages"; with `pages=600` it answers 201 with `pages` 600.
4. `POST /documents` with a PDF and `pages` `0`, `-3`, `1.5` or `abc` answers 400 `validation-failed`; so does a text file sent with `pages=3`.
5. `POST /documents/{id}/attach` with `{"conversationId":"A"}` answers 200 with `conversationId` "A"; the same request again answers 200 with the same document.
6. The same document attached to `"B"` answers 409 with `code` `document-in-another-conversation`, and `GET /documents/{id}` still shows `conversationId` "A".
7. Attaching an unknown id, or a document of another Organization, answers 404 `document-not-found`.
8. Attaching with `{}`, with `{"conversationId":""}` or with a `conversationId` of 129 characters answers 400 `validation-failed`; one of 128 characters is accepted.
9. The OpenAPI document lists `AttachDocument` at `POST /documents/{id}/attach` with 200, 400, 404 and 409; the upload form has the property `pages`; the `Document` schema has `pages` and `conversationId`.
10. The attach writes one Information line with the Organization, document and Conversation ids and no file name (a handler test shows it, as `DocumentHandlerTests` does for upload, download and link).
11. `services/titration/README.md` names `/documents/{id}/attach`, `document-in-another-conversation` and `document-too-many-pages`.

## Constraints

- One handler per use case, named as the contract names it: `AttachDocument` in its own folder under `Titration.Application/Documents/`; the page rules live in `DocumentRules` and the rejections in `DocumentRejections`. The endpoint only translates the request.
- Every statement is scoped to the Organization; attaching compares and sets the Conversation in one statement or one transaction, so two attaches at once cannot both win with different Conversations.
- The migration is a new file with the next free number after the highest in `services/titration/Titration.Infrastructure/Database/Migrations/` when the ticket is implemented (033 today; 031 and 032 are each used twice, do not add a third). It adds `conversation_id` (text, null) and `pages` (integer, null) to `documents`, with an index by Organization and Conversation. An applied migration is never edited. `analysis_id` is not touched here.
- Nothing stored is migrated or backfilled: everything is wiped on deploy.
- Logs carry ids, the media type and the size; never a file name or content.
- Error codes and the message are exactly the ones above; the web shows them.
- The routes stay in the `/documents` group and inherit what the group already does when documents are unavailable.
- Vocabulary: Conversation, Organization; never "chat", never "tenant".
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- `DELETE /documents/{id}`, `DELETE /conversations/{conversationId}/documents` and the sweep: `02-conversation-owns-documents/02-document-delete`.
- Removing `analysisId`, `LinkDocument`, `ListAnalysisDocuments` and the column: `02-conversation-owns-documents/03-retire-analysis-link`.
- The Assistant calling AttachDocument when a turn is accepted: `02-conversation-owns-documents/04-turn-document-details`.
- The web sending `pages` and counting them: epic `03-attach-and-send`.
- Counting the pages of a PDF in Titration; a list of the documents of a Conversation.

## Definition of done

- Handler tests with the in-memory fakes, endpoint tests and the OpenAPI test cover the new behaviour and pass; the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
