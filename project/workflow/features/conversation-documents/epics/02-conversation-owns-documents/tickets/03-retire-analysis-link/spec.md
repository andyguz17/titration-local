# Ticket 03 · The link between a document and an analysis is retired

Feature: `conversation-documents` · Epic: `02-conversation-owns-documents` · Size: M · Depends on: `02-conversation-owns-documents/02-document-delete`

## Read first

- `docs/modules/01-conversation/conversation-documents/brief.md` (feature brief; the last line of "Scope · In" and "Contracts and data · Removed")
- `/home/andres/Helios/titration/.claude/workflow/features/conversation-documents/brief.md`, section "Contracts fixed by this analysis" (the line "Removed with every consumer"), and `/home/andres/Helios/titration/.claude/workflow/features/conversation-documents/epics/02-conversation-owns-documents/epic.md`, "Notes for the tickets"
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 20)
- `.agents/skills/backend/SKILL.md`
- `services/titration/README.md`, sections "Documents" and "Contract" (the operation ids, the paragraphs on `PreviewDeleteAnalysis` and `DeleteAnalysis`); `services/mcp/README.md` (the tools table, row Documents); `services/assistant/README.md`; `apps/web/README.md`
- `docs/decisions/0018-assistant-contract.md` and `docs/decisions/0033-conversations-list-rename-delete.md`
- Titration, the link: `services/titration/Titration.Api/Documents/DocumentsEndpoints.cs` (`LinkDocument`, `ListAnalysisDocuments`, `AnalysisField`, `AnalysisOf`), `Titration.Application/Documents/LinkDocument/`, `ListAnalysisDocuments/`, `UploadDocument/`, `DocumentDto.cs` (`AnalysisId`, `DocumentListDto`), `IDocumentReader.cs` (`ListLinkedTo`), `IDocumentWriter.cs` (`Link`), `Titration.Application/ApplicationServiceCollectionExtensions.cs`, `Titration.Domain/Documents/Document.cs`, `Titration.Infrastructure/Documents/NpgsqlDocumentReader.cs` and `NpgsqlDocumentWriter.cs`, `Titration.Infrastructure/Database/Migrations/014_documents.sql`
- Titration, the analysis side: `Titration.Application/Analyses/DeleteAnalysis/` (`DeleteAnalysisHandler.cs`, `AnalysisRemoval.cs`, `IAnalysisRemover.cs`), `Titration.Infrastructure/Analyses/NpgsqlAnalysisRemover.cs`, `Titration.Application/Analyses/PreviewDeleteAnalysis/` (`DeletePreviewDto.cs`, `PreviewDeleteAnalysisHandler.cs`)
- Titration, the tests: `Titration.Tests/Documents/` (all five files), `Titration.Tests/Analyses/DeleteAnalysisTests.cs`, `DeleteAnalysisPersistenceTests.cs`, `PreviewDeleteAnalysisTests.cs`
- MCP: `services/mcp/Titration/DocumentTools.cs` (`titration_list_documents`), `services/mcp/Titration/LibraryTools.cs` (`titration_create_analysis` and its `documentIds`, `Attach`, `PreviewLine` and the descriptions of the two delete tools), `services/mcp/Titration.Mcp.Tests/DocumentToolTests.cs` and `TitrationToolTests.cs`
- Assistant: `services/assistant/.agent/skills/pages/page-analyses/SKILL.md` ("On accept": `documentIds`), and every other file under `services/assistant/.agent/` and `services/assistant/src/` a search finds
- Web: `apps/web/src/services/documents/index.ts` and `index.test.ts`, `apps/web/src/stores/documents.ts` and `documents.test.ts`, `apps/web/src/pages/analyses/DeleteAnalysisBox.tsx` and `AnalysisDelete.test.tsx`, `apps/web/src/services/titration/contract.test.ts`
- `docs/design/05-pending.md`, rows 124 and 127

## Requirement

A document no longer knows an analysis. The link belonged to the retired new-analysis page; it is removed from the contract, the storage and every consumer, with no compatibility path.

**Investigate first** (`AGENTS.md` rule 2). Search the whole repository for `LinkDocument`, `linkDocument`, `ListAnalysisDocuments`, `listDocuments`, `analysisId` on documents, `titration_list_documents`, `documents_by_analysis`, and the documents count of the delete-analysis preview. The report lists every consumer found and what was done with it. The files under "Read first" are the ones known today; the search decides.

**Removed:**

- `POST /documents/{id}/link` (`LinkDocument`) and `GET /analyses/{id}/documents` (`ListAnalysisDocuments`), with their handlers, request and answer shapes, registrations and tests.
- `analysisId` from the upload (the form field and its 404 `analysis-not-found`) and from the document, which now answers exactly `{id, name, mediaType, sizeBytes, pages, conversationId, createdBy, createdAt}`.
- The column `analysis_id` of `documents`, its index and its foreign key, in a new migration.
- The removal of an analysis's documents when the analysis is deleted (`NpgsqlAnalysisRemover`, `DeleteAnalysisHandler`): deleting an analysis touches no document and its log line carries no documents count.
- The documents count of the delete-analysis preview: `GET /analyses/{id}/delete-preview` answers `{title, owner, allowed, reason, versions, runs}`. The sentence the web shows before deleting counts versions and runs only.
- In the MCP: the tool `titration_list_documents`; `documentIds` of `titration_create_analysis` and the linking it did; "documents" in the lines and descriptions of the delete tools. `titration_get_document` stays, and its description no longer points at the removed tool.
- In the Assistant: anything that links documents to an analysis when a Plan is approved, and any mention of that in the agent files under `services/assistant/.agent/`.
- In the web: `linkDocument` and `listDocuments` of `src/services/documents`, the `analysisId` argument of `uploadDocument`, and whatever in `src/stores/documents.ts` called them, with their tests.

**Documentation.** The READMEs of the touched workspaces lose the removed routes, fields and tools. `docs/design/05-pending.md` rows 124 and 127 each get a dated note saying that the link between a document and an analysis was retired by `conversation-documents`.

## Acceptance

Observable statements; the validator checks them from the outside.

1. The OpenAPI document of Titration has no operation `LinkDocument` or `ListAnalysisDocuments` and no path `/documents/{id}/link` or `/analyses/{id}/documents`; it has `UploadDocument`, `GetDocument`, `DownloadDocument`, `AttachDocument`, `DeleteDocument` and `DeleteConversationDocuments`.
2. In that document the `Document` schema has exactly the properties `conversationId`, `createdAt`, `createdBy`, `id`, `mediaType`, `name`, `pages`, `sizeBytes`; the upload form has exactly `file` and `pages`; the `DeletePreview` schema has no `documents`.
3. An uploaded document answers no `analysisId` key.
4. No tracked file under `services/`, `apps/` or `packages/`, SQL migrations aside, names `LinkDocument`, `ListAnalysisDocuments`, `ListLinkedTo`, `titration_list_documents` or `documents_by_analysis`.
5. No tracked file of the documents code of Titration (`Titration.Domain/Documents`, `Titration.Application/Documents`, `Titration.Api/Documents`, `Titration.Infrastructure/Documents`), of `apps/web/src/services/documents` or of `services/mcp/Titration/DocumentTools.cs` names `AnalysisId`, `analysisId` or `analysis_id`; `apps/web/src/services/documents` names neither `linkDocument` nor `listDocuments`.
6. No tracked file under `services/mcp` or `services/assistant/.agent` names `documentIds`.
7. A migration newer than `014_documents.sql` drops `analysis_id` from `documents`.
8. Deleting an analysis removes no document and the preview counts none (tests of `DeleteAnalysis` and `PreviewDeleteAnalysis` show it).
9. `services/mcp/README.md` lists `titration_get_document` and not `titration_list_documents`; the MCP's document tool tests pass.
10. The web builds its types against the new contract and its documents and delete-analysis tests pass.
11. Rows 124 and 127 of `docs/design/05-pending.md` each name `conversation-documents`.

## Constraints

- `AGENTS.md` rule 20: no compatibility path. Tests that asserted the removed behaviour are removed or rewritten in this ticket; none is skipped or kept alive beside the new rule.
- The contract change and every consumer go in the same change: Titration, the MCP (its generated client follows the OpenAPI document), the Assistant's agent files, the web, the READMEs.
- The migration is a new file with the next free number after the highest in `services/titration/Titration.Infrastructure/Database/Migrations/` when the ticket is implemented. `014_documents.sql` and every applied migration stay untouched.
- Nothing stored is migrated or carried over: everything is wiped on deploy.
- Every remaining query on documents stays scoped to the Organization (the sweep of ticket 02 is the stated exception).
- Logs keep ids; never a file name or content. The delete-analysis line loses its documents count and nothing else.
- What the Assistant's files say about documents after this ticket states what exists (documents attached to a message, read through the document reader); it does not script an answer.
- Vocabulary: Conversation, Organization, Plan; never "chat", never "tenant".
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- `conversationId`, `pages`, AttachDocument: `02-conversation-owns-documents/01-document-conversation-link`. The deletes and the sweep: `02-conversation-owns-documents/02-document-delete`.
- The stored shape of a turn's documents and the web's reading of it: `02-conversation-owns-documents/04-turn-document-details`.
- The retired new-analysis page itself and its Plan flow, beyond the linking of documents.
- An MCP tool that lists the documents of a Conversation: not decided anywhere.
- Rewording pending rows 124 and 127 beyond the dated note.

## Definition of done

- Tests for the new rule pass and the existing ones still pass; the tests of the removed behaviour are gone.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green; `pnpm --filter @titration/mcp check` and `pnpm --filter @titration/mcp test` are green; `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green; `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched and every consumer found by the search with what was done with it.
