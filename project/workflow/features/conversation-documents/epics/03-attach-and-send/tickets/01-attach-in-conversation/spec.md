# Ticket 01 · Attach in a conversation

Feature: `conversation-documents` · Epic: `03-attach-and-send` · Size: L · Depends on: `01-ui-parts/02-composer-documents`, `02-conversation-owns-documents/02-document-delete`

## Read first

- `docs/modules/01-conversation/conversation-documents/brief.md` ("Scope", "Behaviour", "States", scenarios S1, S3, S5)
- `/home/andres/Helios/titration/.claude/workflow/features/conversation-documents/brief.md` ("Contracts fixed by this analysis": Titration service, Assistant service, Web; "Decisions from the briefing" 1, 3, 4, 5) and `/home/andres/Helios/titration/.claude/workflow/features/conversation-documents/epics/03-attach-and-send/epic.md` (scenarios S1, S2, S3, S5; "Notes for the tickets", `01-attach-in-conversation`)
- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md` ("Rules fixed by the design", "Component library", "Composition", "Checks")
- `apps/web/README.md` ("Layers", "Rules", "Stores", "Conversation pages", "Proxy")
- `docs/design/modules/01-conversation/brief.md` ("Walkthrough and why" point 5 with its paragraphs "Several documents" and "When attaching does not go straight through"; "How long a document lives"; "Patterns fixed here": the composer)
- Artboards in `docs/design/mockups/conversation-first/project/`: `Attach.dc.html` (C5), `Attach-Several.dc.html` (C11), `Attach-Uploading.dc.html` (C12), `Attach-Refused.dc.html` (C13), `Attach-Failed.dc.html` (C14)
- `packages/ui/README.md` ("Assistant parts") and what `01-ui-parts/01-document-chip` and `01-ui-parts/02-composer-documents` built: `DocumentChip` with `documentChipDetail` (the helper that words its second line), `documentKind`, `DOCUMENT_MEDIA_TYPES`, `DOCUMENT_EXTENSIONS`, `DOCUMENT_ACCEPT` and `DOCUMENT_MAX_BYTES`; in `packages/ui/src/components/composer/`, `ComposerDocuments` (the row of chips), `ComposerRefusals` with `ComposerRefusal` (the lines of refused files), `ComposerAttach` (the working Attach), `ComposerNote` (the quiet note) and `ComposerFootnote` (the line under the composer); `countPdfPages` of `01-ui-parts/04-pdf-view`
- `apps/web/src/pages/conversation/ConversationComposer.tsx`, `ConversationPage.tsx`, `composer-placeholder.ts`
- `apps/web/src/stores/documents.ts`, `apps/web/src/stores/documents.test.ts`, `apps/web/src/services/documents/index.ts`, `apps/web/src/services/documents/index.test.ts` (rewritten by this ticket; what `02-conversation-owns-documents/03-retire-analysis-link` already removed stays removed)
- `apps/web/src/stores/assistant.ts` (`ask` and its `documents`, `queueMessage`, `sendWaitingNow`, `sendNextWaiting`, `retry`), `apps/web/src/stores/assistant.types.ts` (`WaitingMessage`), `apps/web/src/stores/assistant.queue.test.ts`
- `apps/web/src/services/http/` (`titrationHttp`, `identityHeaders`, how a request is cancelled with a signal), `apps/web/src/shell/AssistantTurnStatus.tsx` (the existing failed-message state), `apps/web/src/shell/ConversationPage.test.tsx` (how a page test is set up in `shell/`)

## Requirement

Attach works in the composer of a conversation, as `Attach`, `Attach-Several`, `Attach-Uploading`, `Attach-Refused` and `Attach-Failed` draw it.

What is attached and not yet sent. One place holds it, per composer: one set for Start and one per conversation. Each entry has a local id, the name, the kind, the size, the pages, its state (`uploading`, `ready` or `failed`) and the document id once uploaded. The existing `stores/documents.ts` and `services/documents` are rewritten to this; nothing of the link between a document and an analysis remains in them, and the in-memory map of names goes with ticket `03-documents-in-thread`.

Choosing files. Attach in the composer is enabled and opens the file picker, which takes several files. Each chosen file is checked in this order, and the first rule it breaks refuses it with one line in the composer:

1. Its media type or extension is not accepted (accepted: PDF; PNG, JPEG, GIF, WebP; plain, Markdown and CSV text): "<name> was not attached. Attach takes a PDF, an image or text."
2. It is over 32 MB: "<name> was not attached. A document can be up to 32 MB."
3. A PDF is counted with `countPdfPages`; over 600 pages: "<name> was not attached. A PDF can be up to 600 pages." A PDF that cannot be counted (damaged, protected) is uploaded without pages and its chip reads "PDF".
4. It would be more than the tenth document in the composer: "<name> was not attached. A message takes up to 10 documents."

A refused file gets no chip. The accepted files of a pick are attached even when other files of the same pick were refused. The lines stay until the next attach or the next send, then go.

Uploading. An accepted file shows at once as a chip with its name and "Uploading…", and is uploaded with `POST /api/titration/documents` (`file` and, for a counted PDF, `pages`). The remove control of an uploading chip cancels the request. When the upload ends the chip reads its second line: "PDF · 12 pages" ("PDF · 1 page" for one, "PDF" when the pages are not known), "Image · 1.2 MB", "Text · 4 KB" (`documentChipDetail` words it).

- A 415, a 413 or a 400 `document-too-many-pages` from the service turns into the matching refusal line (kind, 32 MB, 600 pages) and no chip.
- Any other failure, the network, or a 503 leaves the chip as "Did not upload · Try again"; Try again uploads the same file again.

Remove. Every chip in the composer has its remove control ("Remove <name>"). Removing an entry that has a document id deletes the document with `DELETE /api/titration/documents/{id}`; a failure of that call is ignored (the service's sweep removes the document). Leaving the conversation page with unsent entries deletes them the same way.

Send. Send is disabled while any entry is uploading or failed, and, as today, without text; while it waits the message is neither sent nor queued, from the button or from Enter. Sending passes the ready documents to `ask` with their details (id, name, media type, size, pages), so the message shows its chips at once, before the service answers; only the ids are sent to the service. It then clears the composer's entries and its refusal lines. A turn the Assistant rejects with 409 `document-in-another-conversation` or 404 `document-not-found` shows as the existing failed-message state of the conversation; no new copy.

The note and the line. The quiet note of the composer reads "PDF, image or text" while the composer has at least one entry and is empty otherwise. The line under the composer shows while the composer has an entry or the conversation has a turn with documents:

- "The document stays in this conversation. It is not added to your data." for one document in the composer, and always when the composer has none;
- "Documents stay in this conversation. They are not added to your data." when the composer holds more than one.

A message that waits. A message sent while the Assistant works waits with its documents: `queueMessage`, `sendWaitingNow`, `sendNextWaiting` and `WaitingMessage` carry its documents with the same details, and the message is sent with them when its turn comes.

`apps/web/README.md` ("Stores", "Conversation pages": the composer) describes the place that holds what is attached, the rules of choosing, uploading, removing and sending, and that nothing of it is persisted.

## Acceptance

1. In a conversation, Attach in the composer is enabled. Choosing `discharge-policy-2026.pdf` shows a chip in the composer with "discharge-policy-2026.pdf" and "PDF · 12 pages" and a control named "Remove discharge-policy-2026.pdf"; the composer's note reads "PDF, image or text"; under the composer the line reads "The document stays in this conversation. It is not added to your data."
2. Choosing `budget.xlsx` and a PDF over 32 MB named `big.pdf` shows no chip and the two lines "budget.xlsx was not attached. Attach takes a PDF, an image or text." and "big.pdf was not attached. A document can be up to 32 MB."; choosing `action-list.txt` next removes both lines and shows a chip whose second line starts with "Text · ".
3. A file is refused by the first rule it breaks, in the order kind, size, pages, ten documents, with the lines "<name> was not attached. A PDF can be up to 600 pages." and "<name> was not attached. A message takes up to 10 documents." for the last two. A unit test named `documents store > refuses a file in this order: its kind, its size, its pages, the ten of a message` covers it.
4. The accepted files of a pick are attached when others of the same pick were refused (`documents store > attaches the accepted files of a pick that had refused ones`); a PDF that cannot be counted is uploaded without pages (`documents store > uploads a PDF that cannot be counted without its pages`); the lines stay until the next attach or the next send (`documents store > keeps the refusal lines until the next attach or the next send`).
5. A file shows as "Uploading…" until the service answers, then as ready with the service's id (`documents store > shows a file as uploading and then ready with the id of the service`); removing it while it uploads cancels the request (`documents store > removing a document that is uploading cancels the upload`).
6. A 415, a 413 and a 400 `document-too-many-pages` from the service each become their refusal line with no chip (`documents store > turns a refusal of the service into its line and leaves no chip`).
7. Any other failed upload leaves the chip reading "Did not upload · Try again", and Try again uploads the same file again (`documents store > leaves a failed upload as failed and Try again uploads the same file`).
8. Pressing "Remove <name>" on an uploaded document takes the chip away and deletes the document: `DELETE /api/titration/documents/<id>` answers 204 and the document is then 404 in the Titration service. A delete that fails is ignored (`documents store > removing an uploaded document deletes it and ignores a failed delete`).
9. Leaving the conversation page with a document attached and not sent deletes it the same way (`documents store > deletes the unsent documents of a composer when the person leaves`); what is attached in one conversation never shows in another or on Start (`documents store > keeps one set for Start and one for each conversation`).
10. Send is disabled while a document is uploading or failed, and without text (`documents in the conversation composer > holds Send while a document is uploading or failed`).
11. Sending a message with a ready document sends the message with that document: `ask` gets the document with its details (id, name, media type, size, pages), the request to the Assistant carries only its id, and the stored turn of the conversation lists it. It empties the composer: no chip, no refusal line, and the note no longer reads "PDF, image or text" (`documents in the conversation composer > sends the ready documents with the message and empties the composer`).
12. With two documents in the composer the line under it reads "Documents stay in this conversation. They are not added to your data."; with one, or with none while the conversation has a message with documents, it reads "The document stays in this conversation. It is not added to your data."; with none and no such message there is no line (`documents in the conversation composer > shows the note and the line while a document is attached and the plural line for several`, `documents in the conversation composer > keeps the line while the conversation has a message with documents`).
13. Removing the only chip and then sending a message sends it without documents.
14. A turn rejected with 409 `document-in-another-conversation` or 404 `document-not-found` shows the existing failed-message state (`documents in the conversation composer > shows a message whose document belongs to another conversation as failed`).
15. A message sent while the Assistant works waits with its documents and is sent with them (`assistant store queue > a waiting message carries its documents when it is sent`).
16. `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` exit 0.

The tests of 3 to 9 live in `apps/web/src/stores/documents.test.ts`, those of 10 to 14 in `apps/web/src/shell/ConversationDocuments.test.tsx` (new), the one of 15 in `apps/web/src/stores/assistant.queue.test.ts`.

## Constraints

- Pages are library parts plus store reads (`.agents/skills/ui/SKILL.md`): the chips (`DocumentChip`), the row (`ComposerDocuments`), the refusal lines (`ComposerRefusals`, `ComposerRefusal`), Attach (`ComposerAttach`), the note (`ComposerNote`) and the line under the composer (`ComposerFootnote`) are the `@helios/ui` parts of epic 01; no hand-written interactive element, no hex colour. The two greps of the skill's "Checks" return nothing for the files this ticket touches. A change to a library part is stated in the report.
- Copy is exactly as quoted above (rule 10); no other new text. Vocabulary (rule 9): the Assistant, a conversation, a document; never "chat".
- The web calls the Titration service through `/api/titration` with the identity headers of the http layer, and never calls HFS. Layer rules of `apps/web/README.md` hold (`apps/web/src/shell/boundary.test.ts`): pages read stores and never call the HTTP client, services never import React, only `shell/` imports `react-router`.
- The accepted kinds, the 32 MB limit and the wording of the second line come from the library (`documentKind`, `DOCUMENT_MEDIA_TYPES`, `DOCUMENT_EXTENSIONS`, `DOCUMENT_ACCEPT`, `DOCUMENT_MAX_BYTES`, `documentChipDetail`); the web does not repeat the lists. The limits are the decided ones and nothing else: 32 MB, 600 pages, ten documents; no other visible cap.
- The contracts of the feature folder's `brief.md` are built as written: upload with `pages`, `DeleteDocument`, the turn's `documents`. No change to the Titration service or the Assistant service.
- What is attached is state of the web store only: no browser storage. The web logs nothing about documents; no file name in any log.
- Rule 2: list in the report every caller and test of `useDocumentsStore`, `uploadDocument`, `ask`, `queueMessage` and `WaitingMessage` that was checked. Rule 20: the tests guard the rules listed under Acceptance, not markup; tests of the earlier store that describe behaviour this ticket changes are changed here.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Attach on Start (ticket `02-attach-on-start`); the chips in the thread and on a waiting message, and "Read the document" in the progress line (ticket `03-documents-in-thread`).
- Opening a document on the right, from a chip or by itself on attaching, and the mark of the open chip (epic `04-document-on-the-right`).
- Links to a page and the highlighted passage (epic `05-cited-passage`).
- Word and Excel (pending row 256, issue #411): refused with the line of a file that is not accepted.
- Dropping a file on the composer and pasting one (pending row 258).
- A document the Assistant cannot read: it says so in its answer, in its own words.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets (nothing new is logged by this ticket).
- Nothing committed; the report lists the files touched.
