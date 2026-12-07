# A document attached to a message

Slug: `conversation-documents` · Created: 2026-11-23 · Branch: `feat/conversation-documents` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/conversation-documents`

Feature brief (first "Read first" of every ticket): `docs/modules/01-conversation/conversation-documents/brief.md`. Issue #377. Slot 2: web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200, HFS http://localhost:5370, Storybook http://localhost:6206.

## Request

`/analyze conversation-documents`: the feature brief `docs/modules/01-conversation/conversation-documents/brief.md` (attach a document to a message; the answer points at the page it read).

## Understanding

A person attaches one or several documents to a message, on Start or in a conversation, sees each as a chip, and asks against them. The Assistant reads them and answers pointing at the page. A click on that reference, or on a chip, opens the document on the right of the conversation, where an artifact goes; a page reference opens the page with the cited passage highlighted. The document belongs to its conversation and is deleted with it. This feature builds the frame of the panel on the right, which the analysis and the report reuse later.

## Scope

In:
- Attach on Start and in a conversation: one or several documents as chips, removable before sending
- Accepted: PDF, PNG, JPEG, GIF, WebP, plain, Markdown and CSV text; 32 MB each; a PDF up to 600 pages; ten documents in a message
- The note "PDF, image or text" and the line under the composer while a document is attached
- Uploading, a refused file, a failed upload; Send waits
- Chips above the message in the thread, after a reload and on a waiting message; "Read the document" in the progress line
- The panel on the right: its frame, one thing open at a time, Close bringing back the one before
- The document on the right: a PDF by pages, an image, a text; loading, a scan, not shown
- A page link in the answer that opens the page with the cited passage highlighted
- The Assistant can read any document of the conversation in later messages
- A document belongs to its conversation; deleting the conversation deletes its documents; removing a chip deletes the document; documents never sent are swept
- The link between a document and an analysis is removed everywhere

Out:
- Word and Excel (pending row 256, issue #411): refused with the line of a file that is not accepted
- Several things open on the right at once (pending row 257, issue #412)
- Zoom, search inside the document, download; dropping or pasting a file (pending row 258)
- The controls of an analysis or a report in the head of the panel (`analysis-artifact`, `report-artifact`)
- Roles and permissions (pending row 234): one predefined person
- A release: the feature ends at its pull request

## Decisions from the briefing

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | Word and Excel, which the artboard named? | Not accepted. The note says "PDF, image or text"; a Word or Excel file is refused when chosen. Issue #411 tracks them | The store does not accept them and a conversion is not designed; the note must say what is true |
| 2 | What does the link to a page open? | The document on the right of the conversation, on that page, with the cited passage highlighted (owner's choice over a browser tab and over plain text) | The person checks the citation without leaving the conversation |
| 2b | With an analysis open on the right, what does attaching do? | The analysis stays; the document opens from its chip or a page link. Attaching opens the document by itself only when nothing is open | Everything that opens on the right has its row or chip in the conversation; a click opens the chosen one |
| 2c | Several things on the right, as tabs? | Not now: one at a time, Close brings back the one before. Issue #412 tracks the decision | It is a decision of the whole panel, to take once the analysis panel exists |
| 3 | How long does a document live? | As long as its conversation. Deleting the conversation deletes its documents; removing a chip deletes the document; it is not used in another conversation | The line under the composer promises it stays in this conversation |
| 4 | Several documents in one message? | Yes, up to ten. Links name the document when there are several; the line under the composer goes plural | The store and the turn already take ten; comparing two policies is the natural case |
| 5 | Uploading, a refused file, a failed upload? | As drawn in C12, C13, C14. A PDF over 600 pages is refused at attach, not at reading | Drawn with the owner on the proposal canvas |
| 6 | The document on the right in its other states? | As drawn in C15 to C19; Markdown and CSV are shown as text, as they are | Showing text as it is lets the cited lines be highlighted |
| 7 | Attach on Start? | Yes, the same as in a conversation; nothing opens on the right on Start | Arriving with a document is the natural first move |

Givens taken from the repo and from logic, stated to the owner and accepted: the Assistant reads any document of the conversation in later messages; chips survive a reload; a waiting message keeps its documents; the progress line says "Read the document" or "Read N documents"; logs carry ids, kind and size, never a file name or cited text; the pages of a document look the same in both themes; a document the Assistant cannot read is said in its answer, in its own words (no scripted text).

## Contracts fixed by this analysis

Tickets build exactly these; none is left to the implementer.

**Titration service (`/documents`)**

- `POST /documents` (UploadDocument): multipart `file` and optional `pages` (integer, PDF only). 201 with the document. `analysisId` is gone. New rejections: 400 `document-too-many-pages` when `pages` is over 600; 400 `validation-failed` when `pages` is not a positive integer or is sent for a kind that has no pages.
- The document: `{id, name, mediaType, sizeBytes, pages, conversationId, createdBy, createdAt}`; `pages` and `conversationId` are null when unknown. `analysisId` is gone.
- `POST /documents/{id}/attach` (AttachDocument) body `{conversationId}`: 200 with the document; the same conversation again is 200; 409 `document-in-another-conversation` when it belongs to another; 404 `document-not-found`.
- `DELETE /documents/{id}` (DeleteDocument): 204; 404 `document-not-found`. Removes the record and the bytes.
- `DELETE /conversations/{conversationId}/documents` (DeleteConversationDocuments): 204 always, also when there are none.
- Removed with every consumer: `POST /documents/{id}/link` (LinkDocument), `GET /analyses/{id}/documents` (ListAnalysisDocuments), the `analysis_id` column, the documents removed with an analysis and their count in the delete preview, the MCP tool that lists an analysis's documents.
- A sweep deletes documents with no conversation older than the typed option `Documents:UnattachedRetention` (default 24 hours).
- Titration does not know conversations: `conversationId` is an opaque id of the Assistant service, scoped by Organization like everything else.

**Assistant service**

- `POST /conversations/{id}/turns` keeps `documents: [documentId]` (at most ten). When the turn is accepted, each document is attached to the conversation in Titration; 409 `document-in-another-conversation` and 404 `document-not-found` reject the turn.
- A stored turn's `documents` is `[{id, name, mediaType, sizeBytes, pages}]` (it was a list of ids), in `GET /conversations/{id}` and in the `turn` event.
- The step of a read by the document reader carries `documentId`.
- The turn context lists the documents attached to this message and, apart, the other documents of the conversation; the reader may read any of them.
- `sources` gains `citations: [{id, documentId, page, quote}]`: `id` is short and unique inside the turn (`c1`, `c2`), `page` is the 1-based page of a PDF or null, `quote` is the cited text. ADR 0018 is amended for both changes.
- The Assistant links a reference as `/documents/<documentId>?page=<n>&cite=<citationId>` (`page` and `cite` left out when there is none); the web opens it on the right instead of navigating.
- Deleting conversations records, in the same transaction, a pending removal of their documents; a worker calls Titration until it answers 204.

**Web**

- What is open on the right lives in the address of the conversation page: `document=<id>`, `page=<n>`, `cite=<id>`. Close removes them; what was open before is remembered while the page stays open.
- Unsent documents are deleted when their chip is removed and when the person leaves the page without sending.

## Notes for `/execute`

- The validations of `02-conversation-owns-documents` tickets 01, 02 and 03 each run `dotnet test` in the worktree: run those three one at a time.
- The browser validations of epics 03 and 04 choose files with `mcp__playwright__browser_file_upload`; the validator agent must have that tool before phase B.
- The existing `DocumentView` of `@helios/ui` (the reading grid of the earlier pages) is not touched; the new component is `DocumentViewer`.

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `packages/ui` | The document chip, documents in `Composer` and `StartComposer`, the frame of the panel, the document view (pdf.js behind an adapter) | `.agents/skills/ui/SKILL.md`, `packages/ui/README.md`, `packages/ui/src/components/composer/`, `start-composer/`, `split/`, `attach/`, `context-chip/`, `queued-message/`, `rich-text/`; `docs/design/mockups/conversation-first/project/conversation-first.css` (the `.cv-filechip`, `.cv-composer__files`, `.cv-composer__why`, `.cv-dv*`, `.cv-artf__head` rules) |
| `services/titration` | A document belongs to a conversation, pages, delete, sweep, the analysis link removed | `.agents/skills/backend/SKILL.md`, `services/titration/README.md` (Documents), `Titration.Api/Documents/`, `Titration.Application/Documents/`, `Titration.Domain/Documents/`, `Titration.Infrastructure/Documents/`, `Titration.Infrastructure/Database/Migrations/014_documents.sql`, `Titration.Tests/Documents/`, `Titration.Infrastructure/Analyses/NpgsqlAnalysisRemover.cs` |
| `services/mcp` | The tool that lists an analysis's documents is removed | `services/mcp/Titration/DocumentTools.cs` |
| `services/assistant` | Stored turn documents, the conversation's documents in the turn context, attach on send, removal with the conversation, citations from the reader | `services/assistant/README.md`, `src/conversation/send-turn/`, `src/conversation/infrastructure/document-reader-tool.ts`, `titration-document-library.ts`, `system-prompt.ts`, `strands-event-mapper.ts`, `postgres-conversation-store.ts`, `src/conversation/delete-conversations/`, `src/conversation/turn.ts`, `.agent/agents/document-reader.md`, `.agent/agents/assistant.md`, `migrations/0011_turn_documents.sql` |
| `apps/web` | Attach in both composers, the thread, the queue, the panel, page links | `apps/web/README.md`, `src/pages/conversation/` (`ConversationPage.tsx`, `ConversationComposer.tsx`, `StartAsk.tsx`, `ConversationQueue.tsx`), `src/shell/` (`AssistantConversation.tsx`, `AssistantTurnDocuments.tsx`, `AssistantAnswerView.tsx`, `trace.ts`, `useStartConversation.ts`), `src/stores/assistant.ts`, `src/stores/documents.ts`, `src/services/documents/`, `src/services/assistant/assistant.contract.ts` |
| `docs/decisions` | ADR 0018 amended (turn documents, citations); a new record for the document view and for a document belonging to a conversation | `docs/decisions/0018-assistant-contract.md`, `0020-…`, `0033-conversations-list-rename-delete.md` |

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-ui-parts` | The chip, the composer with documents, the frame of the panel and the document view exist in `@helios/ui`, each with its stories | 5 |
| `02-conversation-owns-documents` | A document belongs to a conversation and dies with it; a turn keeps what its chips need; the analysis link is gone | 5 |
| `03-attach-and-send` | Attach works on Start and in a conversation, with every state, and the thread shows the chips | 3 |
| `04-document-on-the-right` | A chip opens its document on the right; one thing at a time; every kind and state of the document | 2 |
| `05-cited-passage` | The answer links the page and the link opens it with the passage highlighted | 2 |

## Design gaps recorded

Decided with the owner on the proposal canvas "Conversation · proposal 2026-11-23" (deleted) and folded into the canvas "Titration · conversation first" version 47 and `docs/design/modules/01-conversation/brief.md` v3, commit `8c189430` on the branch. Row 219 closed. Rows added to `docs/design/05-pending.md` (commit `692c5b3c`): 256 (Word and Excel, issue #411), 257 (several things open on the right, issue #412), 258 (zoom, search, download; dropping or pasting a file).

## Open questions

None. The briefing does not end with open questions.
