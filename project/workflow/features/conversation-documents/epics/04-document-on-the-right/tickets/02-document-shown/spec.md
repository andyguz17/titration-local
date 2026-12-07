# Ticket 02 · The document shown

Feature: `conversation-documents` · Epic: `04-document-on-the-right` · Size: M · Depends on: `04-document-on-the-right/01-open-and-close`, `01-ui-parts/05-document-views`

## Read first

- `docs/modules/01-conversation/conversation-documents/brief.md` ("Scope", "States": Loading, Error, Unavailable)
- `/home/andres/Helios/titration/.claude/workflow/features/conversation-documents/brief.md` ("Contracts fixed by this analysis": the document of the Titration service, Web; "Decisions from the briefing" 6) and `/home/andres/Helios/titration/.claude/workflow/features/conversation-documents/epics/04-document-on-the-right/epic.md` (scenarios S1, S2, S3, S4, S5; "Notes for the tickets", `02-document-shown`)
- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md` ("Rules fixed by the design", "Component library", "Composition", "Checks")
- `apps/web/README.md` ("Layers", "Rules", "Stores", "Conversation pages")
- `docs/design/modules/01-conversation/brief.md`, "Walkthrough and why" point 6 with its paragraphs "The document on the right" and "The document in its other states"
- `docs/design/modules/00-shell/brief.md`, "Walkthrough and why" point 4 (the split: the conversation in 440 px, the artifact the rest with its own header)
- Artboards in `docs/design/mockups/conversation-first/project/`: `Attach-Open.dc.html` (C9: the head of a PDF on page 1, Previous page disabled), `Attach-Cited.dc.html` (C10: the head on page 4; its highlight is not this ticket), `Document-Loading.dc.html` (C15), `Document-Image.dc.html` (C16), `Document-Text.dc.html` (C17), `Document-Scan.dc.html` (C18: the head only; its line is epic 05), `Document-Error.dc.html` (C19)
- `docs/design/05-pending.md` row 258 (zoom, search, download)
- `services/titration/README.md` (Documents: `GET /documents/{id}/content` answers the bytes with the stored `Content-Type`; a document of another Organization is 404 `document-not-found`)
- `apps/web/src/pages/conversation/ConversationPage.tsx` and the panel built by ticket `01-open-and-close` (the address parameters `document`, `page`, `cite`, its hook under `apps/web/src/shell/`, `apps/web/src/shell/ConversationDocumentPanel.test.tsx`)
- `apps/web/src/services/documents/index.ts` and `index.test.ts`, `apps/web/src/services/http/index.ts` (`titrationHttp`, base `/api/titration`, with the interceptor that adds the Organization and the person), `apps/web/src/services/http/identity.ts` (`identityHeaders`), `apps/web/src/services/http/types.ts` and `client.ts` (`download` answers text today; reading bytes is an addition to this layer)
- `apps/web/src/stores/documents.ts` (after epic 03), `apps/web/src/shell/routeParams.ts` (`useWriteQueryParam` replaces the history entry), `apps/web/src/stores/theme.ts`
- The parts built by epic 01 in `packages/ui/src/components/`: `ArtifactPanel`, `ArtifactPanelHead`, `ArtifactPanelBody`, `ArtifactPanelPages` (Previous page, "Page n of N", Next page) and `ArtifactPanelNote` (the quiet line, used by epic 05) (`01-ui-parts/03-panel-frame`); `DocumentViewer` in `document-viewer/` for a PDF (`01-ui-parts/04-pdf-view`), for text and an image, and its loading and not-shown states (`01-ui-parts/05-document-views`). The library's older `DocumentView` (`document-view/`) is another component and is not used or touched, the helper that words a chip's second line and the mapping from media type to kind (`01-ui-parts/01-document-chip`); the sample documents in `packages/ui/fixtures/documents/`

## Requirement

The document that is open on the right is fetched and shown as its kind.

The head. The icon of the kind (PDF, image, text), the document's name, and under it the muted subtitle "<second line of the chip> · attached to this conversation": "PDF · 12 pages · attached to this conversation", "Image · 1.2 MB · attached to this conversation", "Text · 4 KB · attached to this conversation". For a PDF that is shown, the head also holds, through `ArtifactPanelPages`, "Previous page", the text "Page n of N" and "Next page", with n and N as the view reports them; Previous page is disabled on the first page and Next page on the last. An image and a text have no page stepping, and no document has it while it is loading or not shown (artboards C15 and C19). Close is always there (ticket `01-open-and-close`).

The content. The bytes come from `GET /api/titration/documents/{id}/content`, asked through the web's HTTP layer with the identity headers it adds; the address of the service is never given to an element as a plain `src`. A document is fetched once while the conversation page is open: going back to a document already fetched, from its chip or with Close, shows it without asking again. Nothing is kept after the page is left.

While it is fetched the panel shows the loading state of `DocumentViewer` (the page of grey lines, `aria-busy`).

When it cannot be fetched (the network, a 404, a 503 or any other failure) the panel shows the not-shown state: "This document cannot be shown right now." and, smaller, "It is still attached to this conversation, and the Assistant's answer is not affected.", with the button "Try again". Try again fetches again: the loading state, then the document or the not-shown state again.

By kind:

- A PDF, through `DocumentViewer`, on the page the address names (`page=<n>`, page 1 when there is none). Stepping with Previous page and Next page, and scrolling the pages, change the page in view: the head follows, and `page` in the address is replaced with it without adding a history entry, so a reload opens the same page and the browser's Back never walks through pages.
- A text (plain, Markdown, CSV), through the text view: as it is, in a fixed-width face, nothing rendered.
- An image, through the image view: whole; an image larger than the panel is fitted to it and a smaller one is not enlarged.

The pages, the text and the image keep the document's own colours in the dark theme: the paper and the ink are the same in both themes.

Nothing here reads `cite`: the highlighted passage and the scan line (`ArtifactPanelNote`) are epic 05; a `mark` the viewer draws for a passage is not this ticket's to add or to remove. The web logs nothing about documents.

`apps/web/README.md` ("Conversation pages", "Stores", and the `services/` rows of "Layers" if a function is added) describes how the content is fetched and kept, the states and the `page` parameter.

## Acceptance

1. Opening `discharge-policy-2026.pdf` (12 pages) shows in the panel's head "discharge-policy-2026.pdf", "PDF · 12 pages · attached to this conversation", "Page 1 of 12", a disabled "Previous page", an enabled "Next page" and "Close"; the first page is drawn.
2. Between the click that opens a document not fetched yet and its content, the panel shows the loading state (an element with `aria-busy="true"`) and no page stepping (unit test `document shown > shows the loading state while the content is fetched`; the validation observes `aria-busy` in the browser).
3. Pressing "Next page" three times from page 1 reads "Page 4 of 12", the page drawn is the one with the heading "3.2 Tests pending at discharge", the address carries `page=4`, and the browser's history has no new entry.
4. Scrolling the pages to the end reads "Page 12 of 12" with "Next page" disabled, and the address carries `page=12`, with no new history entry.
5. An address with `document=<the PDF>` and `page=4` opens it reading "Page 4 of 12"; without `page` it opens on page 1 (unit test `document shown > opens a PDF on the page the address names and on page 1 without one`).
6. Opening `action-list.txt` shows the head "action-list.txt" and "Text · <size> · attached to this conversation", no "Previous page", "Next page" or "Page n of N", and the text of the file as it is ("Laboratory Stewardship Committee", "Action list, September 2026") in a fixed-width face.
7. Opening `ward-board.png` shows the head "ward-board.png" and "Image · <size> · attached to this conversation", no page stepping, and the image whole inside the panel: no part of it outside the panel, and not drawn larger than its own size. The image element's source is not an address of the service.
8. After a reload with the image open, the image is open and shown again.
9. Each document is asked from `/api/titration/documents/{id}/content` once while the page is open: opening the PDF, then the text, then the PDF again makes two requests, not three (unit test `document shown > fetches the content of a document once while the page is open`; the validation counts the requests).
10. The request carries `X-Organization-Id`, `X-User-Id` and `X-User-Role` (unit test `documents service > reads the content of a document as bytes with the identity headers`, in `apps/web/src/services/documents/index.test.ts`).
11. A fetch that fails shows "This document cannot be shown right now." and "It is still attached to this conversation, and the Assistant's answer is not affected." with "Try again" and no page stepping; pressing "Try again" fetches again and shows the document when that fetch succeeds (unit test `document shown > shows the not-shown state when the fetch fails and Try again fetches again`).
12. A 404 and a 503 from the service show the same not-shown state (unit test `document shown > shows the not-shown state when the service answers 404 or 503`).
13. The head of each kind, with its subtitle, and page stepping only for a PDF that is shown (unit tests `document shown > shows the head of a PDF with its pages and page stepping`, `document shown > shows the head of an image with its size and no page stepping`, `document shown > shows the head of a text with its size and no page stepping`).
14. The page in view replaces `page` in the address and adds no history entry (unit test `document shown > replaces the page in the address when the page in view changes, with no new history entry`).
15. In the dark theme the text of a text document and the paper under it have the same colours as in the light theme.
16. The panel has no control to zoom, to search inside the document or to download it, and the browser console holds no message that names a document.
17. The unit tests named `document shown > …` live in `apps/web/src/shell/ConversationDocumentShown.test.tsx`, under `describe("document shown")`. `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` exit 0.

## Constraints

- The page is library parts plus store reads: `ArtifactPanelHead`, `ArtifactPanelBody`, `ArtifactPanelPages`, `DocumentViewer` and its states. No hand-written interactive element and no hex colour; the two greps of `.agents/skills/ui/SKILL.md` ("Checks") return nothing for `apps/web/src/pages/conversation` and `apps/web/src/shell`. The fixed colours of a document page live in the library part, never in the app. A missing or wrong part is fixed in `packages/ui` and stated in the report.
- The content is fetched through `/api/titration` with the identity headers, by a function of `apps/web/src/services/documents/` over `titrationHttp`; the page reaches it through a store (pages never call the HTTP client; services never import React; only `shell/` imports `react-router`; `apps/web/src/shell/boundary.test.ts` stays green). Reading bytes instead of text is an addition to `services/http/`, stated in the report with its test.
- Fetched content is held in memory for the open page only: no browser storage, no cache that outlives the page. An object address made for an image is released when it is no longer shown.
- `pdfjs-dist` is not imported by `apps/web`: a PDF is drawn only through `DocumentViewer`. The web's tests do not draw pages; they fake `DocumentViewer` or its adapter seam, as the library's own tests do.
- The page number written to the address replaces the entry (`replace`), and only `page` changes: `document` and `cite` stay as they are. `cite` is never read here.
- No zoom, no search inside the document, no download (pending row 258). One thing open at a time (ticket `01-open-and-close`); the memory of what was open is not changed by this ticket and stays written so an analysis or a report can be an entry later, without building those.
- Copy is exactly the artboards': "attached to this conversation", "Previous page", "Page n of N", "Next page", "This document cannot be shown right now.", "It is still attached to this conversation, and the Assistant's answer is not affected.", "Try again" (rule 10). The strings the library parts already hold are not repeated in the app. Vocabulary (rule 9): the Assistant, a conversation, a document; never "chat".
- The web logs nothing about documents: no file name, no document id and no content in the console or in any log.
- Rule 2: list in the report the callers and tests of every existing file touched. Rule 20: tests guard the rules (the head by kind, fetch once, the two failure paths and Try again, the page parameter in and out), not markup; tests of `services/documents` and `stores/documents` that this ticket changes are changed here.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The highlighted passage, the scan line "This page is a scan, so the passage cannot be highlighted." and a page link in an answer opening the panel (epic 05, `05-cited-passage/02-page-links`).
- Several things open at once, as tabs or otherwise (issue #412).
- The controls of an analysis or a report in the head of the panel (`analysis-artifact`, `report-artifact`).
- Zoom, search, download; rendering Markdown or a CSV as a table.
- The parts themselves (`ArtifactPanel`, `DocumentViewer`, pdf.js and its adapter: epic 01); opening, the mark and Close (ticket `01-open-and-close`).
- Any change to the Titration service.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing new is logged; no file name, document id or content reaches a log.
- Nothing committed; the report lists the files touched.
