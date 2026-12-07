# Ticket 02 · Delete a document, a conversation's documents, and the ones never attached

Feature: `conversation-documents` · Epic: `02-conversation-owns-documents` · Size: M · Depends on: `02-conversation-owns-documents/01-document-conversation-link`

## Read first

- `docs/modules/01-conversation/conversation-documents/brief.md` (feature brief; "A document belongs to its conversation", scenarios S3 and S6)
- `/home/andres/Helios/titration/.claude/workflow/features/conversation-documents/brief.md`, section "Contracts fixed by this analysis" (Titration service), and `/home/andres/Helios/titration/.claude/workflow/features/conversation-documents/epics/02-conversation-owns-documents/epic.md`, "Notes for the tickets"
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 20)
- `.agents/skills/backend/SKILL.md`
- `services/titration/README.md`, sections "Documents" (the options table) and "Contract"
- `docs/decisions/0018-assistant-contract.md` and `docs/decisions/0033-conversations-list-rename-delete.md` (deleting Conversations; the Assistant calls this ticket's route in ticket 05)
- `services/titration/Titration.Api/Documents/DocumentsEndpoints.cs` and `services/titration/Titration.Api/Program.cs` (where routes and hosted services are registered)
- `services/titration/Titration.Application/Documents/`: `IDocumentReader.cs`, `IDocumentWriter.cs`, `IDocumentStorage.cs` (`Delete`), `DocumentRejections.cs`, and the `AttachDocument` handler of ticket 01
- `services/titration/Titration.Infrastructure/Documents/`: `DocumentsOptions.cs` (`Valid`), `NpgsqlDocumentWriter.cs`, `FileSystemDocumentStorage.cs`; `services/titration/Titration.Infrastructure/InfrastructureServiceCollectionExtensions.cs` (options, `TimeProvider`)
- `services/titration/Titration.Infrastructure/Analyses/Versions/VersionSummaryWorker.cs` (a hosted background service that works across Organizations and takes its clock from the time provider) and `services/titration/Titration.Tests/Analyses/VersionSummaryWorkerTests.cs`
- `services/titration/Titration.Application/Analyses/DeleteAnalysis/DeleteAnalysisHandler.cs` (records first, files after; a file that cannot be removed)
- `services/titration/Titration.Tests/Documents/`: `DocumentHandlerTests.cs`, `DocumentEndpointTests.cs`, `DocumentsOpenApiTests.cs`, `InMemoryDocuments.cs`

## Requirement

A document can be removed: by itself, with every other document of its Conversation, or by the service when it was never attached.

**DeleteDocument** (`DELETE /documents/{id}`, operation id `DeleteDocument`): removes the record, then the bytes. 204 with no body. 404 `document-not-found` for an unknown id or a document of another Organization. If removing the bytes fails after the record is gone, the service logs an Error with the ids and still answers 204: the record is the truth. Finding bytes left without a record is not in scope.

**DeleteConversationDocuments** (`DELETE /conversations/{conversationId}/documents`, operation id `DeleteConversationDocuments`): removes every document of that Conversation in the Organization, records and bytes. 204 also when the Conversation has none or was never heard of. Like every documents route it answers 503 `documents-unavailable` when the documents store is not available. One log line at Information with the Organization and Conversation ids and the count removed.

**The sweep.** A hosted background service deletes, on start and then every hour, the documents whose `conversationId` is null and whose `createdAt` is older than the typed option `Documents:UnattachedRetention` (default 24 hours; the service refuses to start with a value under one minute). It removes records and bytes. It runs across Organizations by design: a comment where it queries and the README say so. It logs the count it removed, at Information, only when the count is above zero. The clock comes from the service's time provider, so a test moves time instead of waiting.

`services/titration/README.md`, Documents: the two routes, the option (in the options table, as `Documents__UnattachedRetention`) and the sweep; the Contract section lists `DeleteDocument` and `DeleteConversationDocuments`.

## Acceptance

Observable statements; the validator checks them from the outside.

1. `DELETE /documents/{id}` answers 204 with no body; `GET /documents/{id}` and `GET /documents/{id}/content` then answer 404 `document-not-found`.
2. Repeating the `DELETE`, or deleting an unknown id, answers 404 `document-not-found`.
3. `DELETE /documents/{id}` with another Organization's header answers 404 `document-not-found` and the document is still readable in its own Organization.
4. With two documents attached to Conversation A and one to Conversation B, `DELETE /conversations/A/documents` answers 204; the two documents of A and their content answer 404 `document-not-found`; the document of B answers 200.
5. `DELETE /conversations/A/documents` again, and for a Conversation that never had a document, answers 204. With the documents store not available it answers 503 `documents-unavailable`, and so does `DELETE /documents/{id}` (`DocumentsUnavailableTests` covers both routes).
6. `DELETE /conversations/A/documents` with another Organization's header answers 204 and removes nothing of this Organization.
7. A document whose bytes cannot be removed is still deleted: 204, the record gone, one Error line with the Organization and document ids (a handler test shows it).
8. The sweep removes an unattached document older than the retention, keeps a recent unattached one, and keeps an attached one whatever its age; the tests are in a class named `UnattachedDocumentSweepTests`, use a fake clock and wait for nothing.
9. The sweep logs its count at Information when it removed something and logs nothing when it removed nothing; DeleteConversationDocuments logs one Information line with the Organization and Conversation ids and the count (tests show both).
10. The OpenAPI document lists `DeleteDocument` at `DELETE /documents/{id}` with 204 and 404, and `DeleteConversationDocuments` at `DELETE /conversations/{conversationId}/documents` with 204 and 503.
11. `services/titration/README.md` names both routes and `Documents__UnattachedRetention`.

## Constraints

- One handler per use case, named as the contract names it, each in its own folder under `Titration.Application/Documents/`; the endpoint only translates the request.
- DeleteDocument and DeleteConversationDocuments scope every statement to the Organization. The sweep is the one place that reads across Organizations, and says why.
- The record goes first, the bytes after; bytes are never removed for a record that stays.
- `Documents:UnattachedRetention` is a typed option beside `Documents:Path`, validated at start-up; no number of hours is written anywhere else.
- No test waits on the wall clock: the sweep's period and the retention are driven through the time provider.
- No soft delete, no "deleted" flag, no new table, no migration.
- Nothing stored is migrated: everything is wiped on deploy.
- Logs carry ids and counts; never a file name or content.
- Vocabulary: Conversation, Organization; never "chat", never "tenant".
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- `conversationId`, `pages` and AttachDocument: `02-conversation-owns-documents/01-document-conversation-link`.
- Removing the documents that go with an analysis (`NpgsqlAnalysisRemover`, `DeleteAnalysisHandler`) and `analysisId`: `02-conversation-owns-documents/03-retire-analysis-link`.
- The Assistant calling `DELETE /conversations/{conversationId}/documents` after a delete: `02-conversation-owns-documents/05-delete-with-conversation`.
- The web deleting a document when its chip is removed: epic `03-attach-and-send`.
- Bytes left in the storage without a record; a list of a Conversation's documents.

## Definition of done

- Handler and endpoint tests for both deletes, the other-Organization case included, and the sweep tests pass; the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
