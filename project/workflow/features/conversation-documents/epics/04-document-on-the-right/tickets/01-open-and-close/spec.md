# Ticket 01 · The panel opens and closes

Feature: `conversation-documents` · Epic: `04-document-on-the-right` · Size: M · Depends on: `01-ui-parts/03-panel-frame`, `03-attach-and-send/03-documents-in-thread`

## Read first

- `docs/modules/01-conversation/conversation-documents/brief.md` ("Scope", "Behaviour", scenario S4)
- `/home/andres/Helios/titration/.claude/workflow/features/conversation-documents/brief.md` ("Contracts fixed by this analysis": Web; "Decisions from the briefing" 2b and 2c) and `/home/andres/Helios/titration/.claude/workflow/features/conversation-documents/epics/04-document-on-the-right/epic.md` (scenarios S1, S2, S3; "Notes for the tickets", `01-open-and-close`)
- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md` ("Rules fixed by the design", "Component library", "Composition", "Checks")
- `apps/web/README.md` ("Layers", "Rules", "Stores", "Conversation pages")
- `docs/design/modules/01-conversation/brief.md`, "Walkthrough and why" point 6 with its paragraphs "The document on the right" and "One thing on the right at a time", and "Patterns fixed here" (one thing on the right at a time)
- `docs/design/modules/00-shell/brief.md`, "Walkthrough and why" points 2 (the menu as a rail when an artifact is open) and 4 (the split: a column of 440 px and the rest); `docs/modules/00-shell/shell-frame/brief.md` ("The rail", "The split": the rail that appears by itself was left to the first page that shows something on the right, which is this one)
- Artboards in `docs/design/mockups/conversation-first/project/`: `Attach-Open.dc.html` (C9: just attached with nothing open, the chip marked, the rail, the narrow column) and `Attach-Cited.dc.html` (C10: the same panel opened from the thread)
- `docs/design/05-pending.md` row 257 (several things open on the right, issue #412)
- `apps/web/src/pages/conversation/ConversationPage.tsx` (today `Split` with `SplitConversation` alone), `ConversationComposer.tsx` and `ConversationQueue.tsx` with what epic 03 added (the chips of the composer and of a waiting message)
- `apps/web/src/shell/AssistantTurnDocuments.tsx` (the chips of a turn, after `03-attach-and-send/03-documents-in-thread`), `apps/web/src/shell/AssistantConversation.tsx`
- `apps/web/src/shell/useConversationAddress.ts`, `apps/web/src/shell/routeParams.ts` (`useQueryParam`, `useWriteQueryParam`), `apps/web/src/shell/router.tsx`, `apps/web/src/shell/boundary.test.ts` (only `shell/` imports `react-router`), `apps/web/src/shell/ConversationPage.test.tsx` (how the page is rendered through the router in a test)
- `apps/web/src/shell/Shell.tsx` and `apps/web/src/stores/shell.ts` (the one place that says whether the menu is full or a rail: `SidebarProvider` `open`, the person's kept choice)
- `apps/web/src/stores/documents.ts` (the unsent documents of a composer, after `03-attach-and-send/01-attach-in-conversation`), `apps/web/src/stores/assistant.ts` and `apps/web/src/services/assistant/assistant.contract.ts` (a stored turn's `documents`)
- `packages/ui/src/components/split/split.tsx` (`Split`, `SplitConversation`, `SplitArtifact`), and the parts built by epic 01: `ArtifactPanel`, `ArtifactPanelHead` and `ArtifactPanelBody` (`01-ui-parts/03-panel-frame`) and `DocumentChip` with `open` (`data-open` on its root, `data-slot="document-chip"`) and its open callback (`01-ui-parts/01-document-chip`)

## Requirement

A document of the conversation opens on the right of the conversation page, where an artifact goes. This ticket builds when the panel is there, what it holds, what marks it in the conversation and how it closes. What the panel shows inside (the pages, the text, the image, loading, not shown) is ticket `02-document-shown`; here the panel shows the document's name in its head and Close.

What is open lives in the address. The conversation page reads `document=<documentId>` from its address, with `page=<n>` and `cite=<citationId>` optional. Those two belong to the page links of epic 05: this ticket never reads their meaning and leaves them in the address untouched when they come with a `document`.

When the panel is there. `ConversationPage` shows `SplitArtifact` with `ArtifactPanel` (a region named "Document") when `document` names a document of this conversation: a document of one of its stored turns, or one attached in its composer and already uploaded. The conversation column then takes its fixed width of 440 px and the panel the rest. An id that is neither opens nothing, and `document`, `page` and `cite` are dropped from the address; that is decided once the conversation is held, never while it is still being read.

Opening. Opening a document is a navigation that adds a history entry, so the browser's Back also goes back to what the address held before. Opening from a chip sets `document` alone.

- A chip in the thread, and a chip in the composer that is ready, is a control that opens its document. A chip that is uploading or failed is not. The remove control and Try again of a chip never open it.
- Attaching opens by itself: when an upload finishes in a conversation and nothing is open on the right, that document opens. With several uploading at once, the first to finish opens and the others do not replace it. With something open, attaching changes nothing on the right. Never on Start.

One thing at a time. Opening a document while another is open replaces it. The chip whose document is open is marked (`open` on `DocumentChip`, which puts `data-open` on its root), wherever it shows: in the thread, in the composer, on a waiting message. No other chip is marked.

Close. The page keeps, in memory, the things opened on the right since it was mounted, in order. Close shows the one that was open before the current one, or removes `document`, `page` and `cite` when there is none, which gives the conversation the full width. A second Close after that one gives the full width. After a reload there is no memory: Close gives the full width. Each entry of the memory is a kind and an id, so an analysis or a report can be an entry later; only the kind for a document exists now.

Removing the chip of the open document, in the composer, closes it as Close does, and that document is never brought back by a later Close.

The rail. While a document is open the menu shows as a rail, as the Shell brief fixes for a page with an artifact; when nothing is open the menu is again what the person had chosen. This goes through the one mechanism of the frame (`Shell.tsx` and the `shell` store); the person's kept choice is not overwritten.

`apps/web/README.md` ("Conversation pages") describes the panel: the three address parameters, what opens it, the mark, Close and its memory, the rail.

## Acceptance

1. In a conversation with nothing open on the right, attaching `discharge-policy-2026.pdf` opens it once it is uploaded: the address gains `document=<its id>`, a region named "Document" shows on the right with "discharge-policy-2026.pdf" in its head and a button "Close", the chip in the composer is marked (`[data-slot="document-chip"][data-open]`), and the conversation column is 440 px wide.
2. While that document is open, attaching `action-list.txt` leaves it open: `document` does not change and the PDF's chip stays the marked one.
3. With two documents uploading at once and nothing open, exactly one opens: the first to finish. A unit test named `document on the right > opens the first upload to finish and leaves it open when another finishes` covers the order.
4. On Start, attaching opens nothing and the address gains no `document` (unit test `document on the right > opens nothing on Start`).
5. Clicking the ready chip of another document, in the composer or in the thread, replaces what is open: `document` is that document's id, the head names it, that chip is the marked one and the chip of the document that was open is no longer marked.
6. A chip that is uploading or failed opens nothing, and the remove control and Try again of a chip open nothing (unit test `document on the right > an uploading or failed chip opens nothing`).
7. After opening a document, the browser's Back returns to the address as it was before (the earlier document, or no `document` and the full width), and Forward opens it again.
8. Close with a document that was open before brings that one back; a second Close removes `document`, `page` and `cite`, the panel is gone, the conversation takes the full width and no chip is marked.
9. After a reload with a document open, the document is still open and its chip marked; Close gives the full width at once.
10. Removing the chip of the open document closes it: with nothing open before, the panel is gone and the address has no `document`; with a document open before, that one shows. A removed document is never brought back by Close (unit test `document on the right > removing the chip of the open document closes it and forgets it`).
11. An address whose `document` is not a document of this conversation shows no panel and loses `document`, `page` and `cite` (unit test `document on the right > drops a document that is not of this conversation`), and never before the conversation is held (unit test `document on the right > keeps the address while the conversation is being opened`).
12. An address with `document`, `page=4` and `cite=c1` for a document of the conversation opens that document and still carries `page=4` and `cite=c1` (unit test `document on the right > carries page and cite through untouched`).
13. While a document is open the menu is the rail; after the last Close it is full again when the person had it full, and a person who had collapsed it keeps the rail (unit test `document on the right > shows the menu as a rail only while something is open and keeps the choice of the person`).
14. The memory holds entries of a kind and an id (unit test `document on the right > Close goes back through what was opened, by kind and id`).
15. Unit tests `document on the right > opens the document the address names`, `document on the right > marks only the chip of the open document` and `document on the right > Close with nothing before gives the full width` pass. All the named tests live in `apps/web/src/shell/ConversationDocumentPanel.test.tsx`, under `describe("document on the right")`.
16. `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` exit 0.

## Constraints

- The page is library parts plus store reads: `Split`, `SplitConversation`, `SplitArtifact`, `ArtifactPanel` with `ArtifactPanelHead` and `ArtifactPanelBody`, `DocumentChip`. No hand-written interactive element and no hex colour; the two greps of `.agents/skills/ui/SKILL.md` ("Checks") return nothing for `apps/web/src/pages/conversation` and `apps/web/src/shell`. The marked chip is `[data-slot="document-chip"][data-open]`, as `DocumentChip` draws it, and the panel sits in `SplitArtifact` (`data-slot="split-artifact"`); the app adds no attribute of its own for either. A missing or wrong part is fixed in `packages/ui`, stated in the report, never restyled in the app.
- The address is the only source of what is open: no store field and no browser storage says which document is open. The memory for Close is state of the mounted page, not persisted. It is written as entries of a kind and an id so an analysis or a report can be an entry later; do not build those kinds, their rows or their panels.
- Only `shell/` imports `react-router`: reading and writing the address parameters lives in `shell/` beside `useConversationAddress`, and `apps/web/src/shell/boundary.test.ts` stays green. Pages read stores and never call the HTTP client.
- One thing open at a time: no tabs, no second panel, no list of open things (pending row 257, issue #412).
- The rail uses what `Shell.tsx` and the `shell` store already hold for the menu; no second mechanism, and nothing new is persisted.
- `page` and `cite` are never interpreted here (ticket `02-document-shown` reads `page`; epic 05 reads `cite`).
- No copy beyond what the artboards hold: the document's name and "Close" (rule 10). Vocabulary (rule 9): the Assistant, a conversation, a document; never "chat".
- Rule 2: list in the report the callers and tests of every existing file touched (`ConversationPage.tsx`, `AssistantTurnDocuments.tsx`, `ConversationComposer.tsx`, `Shell.tsx`). Rule 20: tests guard the rules (the address drives the panel, the mark, Close with and without a one-before, attach opening only when nothing is open, an unknown id dropped), not markup.
- The web logs nothing about documents.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- What the panel shows: the subtitle, the pages, the text, the image, loading, not shown, page stepping (ticket `02-document-shown`).
- The highlighted passage and a page link in an answer opening the panel (epic 05, `05-cited-passage/02-page-links`).
- Several things open at once, as tabs or otherwise (issue #412).
- The controls of an analysis or a report in the head of the panel, and their rows in the conversation (`analysis-artifact`, `report-artifact`).
- Zoom, search inside the document, download (pending row 258).
- The parts themselves (`ArtifactPanel`, `DocumentChip`: epic 01) and attaching, uploading and the chips of the thread (epic 03).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing new is logged; no file name and no document id reaches a log.
- Nothing committed; the report lists the files touched.
