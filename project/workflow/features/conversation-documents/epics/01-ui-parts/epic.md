# Epic 01 · Parts in `@helios/ui`

Feature: `conversation-documents` · Status: see `state.json`

## Goal

The parts this feature needs and the library does not have exist in `@helios/ui`, each with its stories, in light and dark: the chip of a document in every state, the composers holding chips and the lines of refused files, the frame of the panel on the right, and the view of a document (a PDF by pages with a highlighted passage, a text, an image, loading, a scan, not shown).

## Why this is one testable unit

Someone without code knowledge opens Storybook, sees each part on its own, compares it with the artboards C5 and C9 to C20, and switches the theme. No page of the product and no service is needed.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py conversation-documents up
```

Open: Storybook at http://localhost:6206. Ready when: the sidebar of Storybook lists the stories.

## Scenarios

### S1 · The document chip

- Given: Storybook open on the document chip stories
- When: the person looks at each story in light and dark
- Then: a chip shows a document icon, the name in bold ("Discharge policy 2026.pdf") and "PDF · 12 pages" under it; the image story reads "Image · 1.2 MB" and the text story "Text · 4 KB"; the removable story has a control named "Remove Discharge policy 2026.pdf"; the uploading story shows a spinner and "Uploading…"; the failed story reads "Did not upload · Try again" where Try again is a control; the open story has the accent border

### S2 · The composers with documents

- Given: Storybook open on the composer story with documents and the Start composer story with a document
- When: the person looks at them
- Then: the chips sit inside the composer above the text; the quiet note reads "PDF, image or text"; the refused-files story shows, above the text, "Budget 2026.xlsx was not attached. Attach takes a PDF, an image or text." and "Ward scans.pdf was not attached. A document can be up to 32 MB."; in the uploading story Send is disabled

### S3 · The frame of the panel

- Given: Storybook open on the panel stories
- When: the person presses Close
- Then: the head shows an icon, the title "Discharge policy 2026.pdf", the muted subtitle "PDF · 12 pages · attached to this conversation", a place with "Previous page", "Page 4 of 12" and "Next page", and Close; pressing Close reports it in the Actions panel

### S4 · The document view

- Given: Storybook open on the document view stories
- When: the person looks at each and presses "Next page" on the PDF story
- Then: the PDF story draws the pages of the sample policy and one sentence on page 4 is highlighted ("No more than 15% of discharges may leave with at least one test still pending."); Next page moves to page 5 and the head reads "Page 5 of 12"; the text story shows the file in a fixed-width face with lines highlighted; the image story shows the image whole; the loading story shows a page of grey lines; the scan story shows the page and "This page is a scan, so the passage cannot be highlighted."; the not-shown story reads "This document cannot be shown right now." with Try again

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-document-chip` | M | none | `DocumentChip`: name, second line, icon by kind; removable, uploading, failed with Try again, open, and as a control that opens the document |
| `02-composer-documents` | M | `01-ui-parts/01-document-chip` | `Composer` and `StartComposer` take a row of chips, the lines of refused files and a working Attach; Send can be made to wait |
| `03-panel-frame` | M | none | `ArtifactPanel`: the frame of what opens on the right of `Split`, with its head (icon, title, subtitle, a place for controls, Close) |
| `04-pdf-view` | L | `01-ui-parts/03-panel-frame` | `DocumentViewer` for a PDF: pages drawn with pdf.js behind an adapter, drawn as they come into view, previous and next, go to a page, highlight a passage; counting the pages of a file; the sample documents |
| `05-document-views` | M | `01-ui-parts/04-pdf-view` | `DocumentViewer` for text and for an image, and its states: loading, a scan that cannot be highlighted, not shown with Try again |

## Notes for the tickets

Library conventions (every ticket): a folder per component under `packages/ui/src/components/<name>/` with `<name>.tsx`, `<name>.stories.tsx`, `<name>.test.tsx` and, where the design system has a preview, `<name>.fixture.tsx`; export from `packages/ui/src/index.ts`; the "Assistant parts" section of `packages/ui/README.md` and the component table of `.agents/skills/ui/SKILL.md` list the new part. States no artboard draws are tagged `inferred` in Storybook (ADR 0012). Colours only from the theme contract; no hex in components except where this note says so. The CSS reference is `docs/design/mockups/conversation-first/project/conversation-first.css`: `.cv-filechip*`, `.cv-spin`, `.cv-composer__files`, `.cv-composer__why`, `.cv-send[disabled]`, `.cv-artf`, `.cv-artf__head`, `.cv-artf__t`, `.cv-round`, `.cv-dv*`. Copy is literal from the artboards.

`01-document-chip` (artboards C5, C6, C11, C12, C14, C16, C17):
- Props carry: name, kind (`pdf`, `image`, `text`), the second line already worded by a helper, state (`ready`, `uploading`, `failed`), `open` (marked with the accent border), and callbacks for remove, try again and open. Without a remove callback there is no remove control (the thread). With an open callback the chip is a button that opens the document; the remove and Try again controls stay separate controls inside it and never trigger open.
- A helper words the second line: a PDF "PDF · 12 pages" ("PDF · 1 page" for one; "PDF" alone when the pages are unknown); an image "Image · 1.2 MB"; text "Text · 4 KB". Sizes use the same wording as the existing `formatFileSize` of `attach`. Uploading reads "Uploading…"; failed reads "Did not upload · Try again".
- The kind comes from the media type: `application/pdf` is pdf; `image/png`, `image/jpeg`, `image/gif`, `image/webp` are image; `text/plain`, `text/markdown`, `text/csv` are text. Export that mapping and the list of accepted media types and extensions so the web does not repeat them (the existing constants live in `attach`; move what is shared, do not duplicate).
- The root element of the chip carries `data-slot="document-chip"`, and `data-open` when it is the open one. The remove control is named "Remove <name>". The spinner is still under `prefers-reduced-motion`.
- The existing `Attach`, `AttachRow`, `AttachItem` of the earlier design: check for consumers across the repo; if none remains outside its own folder, remove the component with its stories and tests and its rows in the README and the skill table, keeping the shared constants where the chip now exports them.

`02-composer-documents` (C5, C12, C13, C14, C20):
- `Composer` gets a part for the row of chips, placed inside the box above the input, and a part for the lines of refused files (a `role="status"` region, one line per file: the name in bold, then the reason). `ComposerSubmit` already can be disabled: the stories show Send waiting.
- `StartComposer` gets the same two places, an `onAttach` for its Attach tool (today it only has `attachDisabled`) and keeps `note`.
- Attach in both composers opens a file picker that takes several files and accepts the exported media types and extensions; the component hands the chosen `File` list to its callback and resets the input so the same file can be chosen again. Uploading is not the library's work.
- The line under the composer ("The document stays in this conversation. It is not added to your data.") is the `cv-fine` line: a small part or prop, with the plural wording "Documents stay in this conversation. They are not added to your data." chosen by the caller.
- Stories: a conversation composer with one chip and the note; with three chips of the three kinds; uploading with Send disabled; refused files; failed; the Start composer with one chip and the note.

`03-panel-frame` (C9, C10, C15 to C19; `Artifact-Open` for the same frame holding an analysis):
- `ArtifactPanel` is what goes inside `SplitArtifact`: a head and a body. The head holds an icon slot, the title, one muted subtitle, a slot for controls, and Close (named "Close"). The body scrolls on its own. `analysis-artifact` will put Visual, Source, Save to Library and More in the controls slot; do not build those.
- A part for page stepping used in the controls slot: "Previous page", the text "Page 4 of 12", "Next page"; Previous is disabled on the first page and Next on the last.
- A part for one quiet line under the head (the scan note).
- `Split`, `SplitConversation` and `SplitArtifact` keep their behaviour: check their stories still pass and add a story of the split with the panel inside.

`04-pdf-view` (C9, C10):
- The new component is `DocumentViewer`, in `packages/ui/src/components/document-viewer/`. The library already has a `DocumentView` (`document-view/`), the reading grid of the earlier analysis and report pages: it is left exactly as it is, not renamed and not reused. Its stories sit inside `ArtifactPanel` (ticket 03).
- The highlight is drawn as `mark` elements over or in the text of the page, so it can be found from outside (`mark` inside the viewer).
- pdf.js (`pdfjs-dist`) is a new dependency of `packages/ui`, used only inside one adapter module of `document-viewer`; nothing else imports it (the pattern of the charts adapter, ADR 0030). Write the decision record `docs/decisions/00NN-document-viewer-pdfjs.md` (next free number) covering: the adapter, the worker set-up, pages drawn only as they come into view (no cap on pages shown), the pages keeping the document's own colours in both themes, and the highlight found by matching the cited text in the page's text.
- `DocumentViewer` for a PDF takes the bytes (a `Blob` or `ArrayBuffer`), a page to show, and an optional passage to highlight `{page, quote}`; it reports the number of pages and the page in view so the head can read "Page 4 of 12". Asking for a page scrolls to it. The highlight marks the text of the quote on that page; whitespace and line breaks between the quote and the page text do not prevent the match. When the quote is not found on the page nothing is highlighted and the view says so through a callback (the caller decides what to show).
- A page with no text at all is a scan: the view reports it for that page.
- Export `countPdfPages(file)` (a `File` or `Blob` to a number), which the web uses before uploading.
- The paper, ink and highlight colours of a document page are fixed values, not theme tokens, declared once in the component with a comment saying why (the artboard CSS does the same under `.cv-dv`).
- Sample documents, synthetic and with no protected health information, committed under `packages/ui/fixtures/documents/` with a short README naming each: `discharge-policy-2026.pdf` (12 pages with real text; page 4 holds the heading "3.2 Tests pending at discharge" and the sentence "No more than 15% of discharges may leave with at least one test still pending."), `discharge-policy-2025.pdf` (10 pages; page 3 holds "No more than 18% of discharges may leave with at least one test still pending."), `discharge-policy-2019-scanned.pdf` (9 pages that are images only, no text layer), `ward-board.png`, `action-list.txt` (the text of artboard C17). Later epics validate with these files; their names and sentences must be exactly these. Each file stays under 300 KB.
- Tests run without a browser canvas: the adapter is the seam, faked in tests; cover page stepping, go to page, the quote match across line breaks, the not-found callback, the scan report and `countPdfPages` on the sample files.

`05-document-views` (C15 to C19):
- Text: the content as it is, fixed-width, wrapping long lines, with an optional highlight by quote (the same matching as the PDF). Markdown and CSV are not rendered. No page stepping.
- Image: whole, fitted to the panel, never upscaled past its size, with an accessible name (the document's name). No highlight.
- Loading: the page of grey lines, still under reduced motion, `aria-busy`.
- Scan note: "This page is a scan, so the passage cannot be highlighted." in the quiet line of the frame.
- Not shown: "This document cannot be shown right now." and, smaller, "It is still attached to this conversation, and the Assistant's answer is not affected.", with a Try again button.
- One `DocumentViewer` entry point chooses by kind; stories for each state use the sample documents.
