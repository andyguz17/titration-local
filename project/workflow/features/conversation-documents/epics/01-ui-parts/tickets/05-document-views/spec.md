# Ticket 05 · The view of a text and of an image, and the states of the view

Feature: `conversation-documents` · Epic: `01-ui-parts` · Size: M · Depends on: `01-ui-parts/04-pdf-view`

## Read first

- `docs/modules/01-conversation/conversation-documents/brief.md` ("Scope", "States", "Components from `@helios/ui`")
- `/home/andres/Helios/titration/.claude/workflow/features/conversation-documents/brief.md` (decision 6) and `/home/andres/Helios/titration/.claude/workflow/features/conversation-documents/epics/01-ui-parts/epic.md` (S4, "Notes for the tickets": the library conventions and `05-document-views`)
- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md` ("Rules fixed by the design", "Procedure for a UI change", "Component library", "Checks")
- `packages/ui/README.md` ("Assistant parts", "Work on it")
- `docs/decisions/0012-helios-ui-component-library.md` (inferred states) and the record `docs/decisions/00NN-document-viewer-pdfjs.md` that ticket 04 wrote
- `docs/design/modules/01-conversation/brief.md`, "Walkthrough and why" point 6, paragraph "The document in its other states"
- Artboards in `docs/design/mockups/conversation-first/project/`: `Document-Loading.dc.html` (C15), `Document-Image.dc.html` (C16), `Document-Text.dc.html` (C17), `Document-Scan.dc.html` (C18), `Document-Error.dc.html` (C19)
- CSS reference `docs/design/mockups/conversation-first/project/conversation-first.css`: `.cv-dv`, `.cv-dv--center`, `.cv-dv__text`, `.cv-dv__img`, `.cv-dv mark`, `.cv-dv__bar` with `cv-dv-pulse` and its `prefers-reduced-motion` block, `.cv-dv__note`, `.cv-dv__msg` with its `p` and `small` rules, `.cv-pill-btn`
- `packages/ui/src/components/document-viewer/` as ticket 04 left it (`document-viewer.tsx`, `document-viewer.stories.tsx`, `document-viewer.test.tsx`, `pdfjs-adapter.ts`, the matching of a quote, the file with the fixed colours of a page)
- `packages/ui/src/components/artifact-panel/` (ticket 03: `ArtifactPanel`, `ArtifactPanelHead`, `ArtifactPanelPages`, `ArtifactPanelNote`), `packages/ui/src/components/document-chip/` (ticket 01: `DocumentKind`), `packages/ui/src/components/button/button.tsx`
- `packages/ui/fixtures/documents/` (`ward-board.png`, `action-list.txt`, `discharge-policy-2019-scanned.pdf`, `discharge-policy-2026.pdf`, and their README)

## Requirement

`DocumentViewer` of `@helios/ui` shows every kind of document this feature accepts and every state the artboards draw. One entry point chooses by the kind of the document (`pdf`, `image`, `text`); a PDF is shown as ticket 04 built it.

- **Text** (C17). The content as it is, in the fixed-width face of the theme, on the paper of a page; long lines wrap and the line breaks of the file are kept. Markdown and CSV are not rendered: their characters are shown as they are. An optional passage is highlighted by its quote, drawn as `mark` elements inside the viewer as in a PDF, with the same matching: whitespace and line breaks that differ between the quote and the text do not prevent the match; a quote that is not found highlights nothing and is reported through the same callback. There are no pages.
- **Image** (C16). The image whole, fitted to the panel and centred, never drawn larger than its own size. Its accessible name is the name of the document. There is never a highlight and there are no pages.
- **Loading** (C15). While the document is fetched: a page of grey lines. The view is marked busy (`aria-busy`). The lines pulse, and are still under `prefers-reduced-motion: reduce`.
- **Not shown** (C19). When the document cannot be shown: "This document cannot be shown right now." and, smaller, "It is still attached to this conversation, and the Assistant's answer is not affected.", with a button "Try again" that calls back.
- **A scan** (C18). The page is shown as ticket 04 shows it, and the caller, told by the view that the page is a scan, puts "This page is a scan, so the passage cannot be highlighted." in the quiet line of the frame (`ArtifactPanelNote`). The view draws no note of its own.

The caller says which state the view is in (ready, loading, not shown); the view fetches nothing.

## Acceptance

1. Storybook has, under "Assistant/DocumentViewer", beside the stories of ticket 04, each inside `ArtifactPanel`:
   - `Text`: `action-list.txt` under the head "Action list.txt", "Text · 4 KB · attached to this conversation", Close only. The text is in a fixed-width face and the three lines of point 2 ("Follow-up of pending results stays with the discharging service. Hospital Medicine pilots a weekly list from October.") are highlighted.
   - `Image`: `ward-board.png` whole under the head "Ward board.png", "Image · 1.2 MB · attached to this conversation", Close only.
   - `Loading`: the page of grey lines under the head "Discharge policy 2026.pdf", "PDF · 12 pages · attached to this conversation", Close only.
   - `Scan`: `discharge-policy-2019-scanned.pdf` on page 3 under the head "Discharge policy 2019, scanned.pdf", "PDF · 9 pages · attached to this conversation", "Page 3 of 9", with "This page is a scan, so the passage cannot be highlighted." in the quiet line.
   - `NotShown`: "This document cannot be shown right now.", "It is still attached to this conversation, and the Assistant's answer is not affected." and the button "Try again", under the head "Discharge policy 2026.pdf", Close only. Try again reports in the Actions panel.
2. A text is shown as it is: Markdown and CSV characters are not turned into headings, lists or tables, and the line breaks stay. A unit test named `DocumentViewer > shows a text as it is, Markdown and CSV included` covers it.
3. A quote is highlighted in a text although the text breaks it across lines, and a quote that is not there highlights nothing and is reported. A unit test named `DocumentViewer > highlights a quote in a text across line breaks and says when it is not there` covers it.
4. An image is named after its document and is never highlighted, even when a passage is given. A unit test named `DocumentViewer > names the image after its document and never highlights it` covers it.
5. While loading the view is busy and shows no document. A unit test named `DocumentViewer > is busy while the document loads` covers it.
6. The loading lines do not move under reduced motion. A unit test named `DocumentViewer > keeps the loading lines still under reduced motion` covers it.
7. A document that cannot be shown offers Try again, which calls back once. A unit test named `DocumentViewer > offers Try again when the document cannot be shown` covers it.
8. The kind decides the view: a PDF by pages, a text as text, an image as an image. A unit test named `DocumentViewer > chooses the view by the kind of the document` covers it.
9. The tests of ticket 04 still pass with their names.
10. Hex colours still appear in exactly one file under `packages/ui/src/components/document-viewer/`: the text and the loading page use the fixed colours of a page that ticket 04 declared.
11. `packages/ui/README.md` says that `DocumentViewer` shows a PDF, a text and an image, and names its loading and not-shown states.
12. The highlight of a text is `mark` elements inside the viewer; an image and a text with no passage have none. A unit test named `DocumentViewer > draws the highlight of a text as mark elements inside the viewer` covers it.
13. `pnpm --filter @helios/ui check`, `pnpm --filter @helios/ui test` and `pnpm --filter @helios/ui build` exit 0.

## Constraints

- One `DocumentViewer`: the kinds and the states are added to the entry point of ticket 04, in its folder; no second component and no second quote matching. `pdfjs-adapter.ts` stays the only file that imports `pdfjs-dist`.
- The kind is the `DocumentKind` of ticket 01; nothing here maps media types again.
- Copy is literal from the artboards, as quoted above, the apostrophe of "the Assistant's" written as the plain character. Sentence case. Rule 9: never "chat"; it is the Assistant and a Conversation.
- The paper, ink and highlight of a text and of the loading page are the fixed values ticket 04 declared once; nothing adds a hex elsewhere. Everything around them, the not-shown message and its button come from the theme contract. The button is the library's `Button`.
- The fixed-width face is the theme's mono font; the library loads no font.
- The image keeps its proportions; no zoom, no search, no download (pending row 258).
- Try again is reachable with the keyboard, with the focus ring of the tokens. The text can be selected and scrolls with the keys.
- The stories use the sample documents of `packages/ui/fixtures/documents/` and put the view inside `ArtifactPanel` (ticket 03). No second head is drawn.
- Rule 10: the five stories are drawn (C15 to C19). A state added beyond them is tagged `inferred` (ADR 0012).
- Rule 20: the tests guard the rules above, not markup or copy. No wall-clock bounds in tests.
- No design-system `preview.html` exists for this part, so no fidelity fixture is required; say so in the report.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The existing `DocumentView` (`packages/ui/src/components/document-view/`), the reading grid of the analysis and report pages: untouched.
- The PDF view, `countPdfPages`, the adapter, the decision record and the sample documents (`01-ui-parts/04-pdf-view`): used, not changed, except what the single entry point needs.
- The frame, its head, the quiet line and Close (`01-ui-parts/03-panel-frame`).
- Fetching a document, deciding that it loads or cannot be shown, trying again, showing the scan note in the product (`04-document-on-the-right/02-document-shown`). Any change in `apps/web`.
- A document the Assistant cannot read: it is said in the Assistant's answer and has no state here.
- Word and Excel (pending row 256, issue #411).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check`, `pnpm --filter @helios/ui test` and `pnpm --filter @helios/ui build` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- No protected health information in a story or a test.
- Nothing committed; the report lists the files touched and says that no fidelity fixture applies.
