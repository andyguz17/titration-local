# Ticket 04 · The view of a PDF

Feature: `conversation-documents` · Epic: `01-ui-parts` · Size: L · Depends on: `01-ui-parts/03-panel-frame`

## Read first

- `docs/modules/01-conversation/conversation-documents/brief.md` ("Scope", "Behaviour", "States", "Components from `@helios/ui`")
- `/home/andres/Helios/titration/.claude/workflow/features/conversation-documents/brief.md` (decisions 2, 5, 6; "Contracts fixed by this analysis", the citation `{id, documentId, page, quote}`) and `/home/andres/Helios/titration/.claude/workflow/features/conversation-documents/epics/01-ui-parts/epic.md` (S4, "Notes for the tickets": the library conventions and `04-pdf-view`)
- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md` ("Rules fixed by the design", "Procedure for a UI change", "Component library", "Checks")
- `packages/ui/README.md` ("Assistant parts", "Entry points", "Work on it")
- `docs/decisions/0012-helios-ui-component-library.md` (inferred states; an engine behind an adapter), `docs/decisions/0030-echarts-behind-a-chart-adapter.md` (ADR 0030, the charts adapter: the pattern to follow), `docs/decisions/README.md` (the index and the next free number)
- `docs/design/modules/01-conversation/brief.md`, "Walkthrough and why" point 6 with its paragraphs "The document on the right" and "The document in its other states" (the pages look as the document has them in both themes; no zoom, search or download)
- Artboards in `docs/design/mockups/conversation-first/project/`: `Attach-Open.dc.html` (C9: page 1, the cover) and `Attach-Cited.dc.html` (C10: page 4 with the passage highlighted)
- CSS reference `docs/design/mockups/conversation-first/project/conversation-first.css`: `.cv-dv` (the fixed paper, ink, rule and highlight values and the ground of the view), `.cv-dv__sheet`, `.cv-dv mark`, `.cv-dv__pg`
- `packages/ui/src/components/document-view/document-view.tsx`: the existing `DocumentView`, the reading grid of the earlier analysis and report pages. Read it only to know it is a different thing; it is left exactly as it is
- `packages/ui/src/components/chart/echarts/` and `packages/ui/src/components/code-editor/engines/` (how an engine sits behind an adapter here and how its tests fake it), `packages/ui/tsdown.config.ts`, `packages/ui/vitest.config.ts`, `packages/ui/package.json`, `packages/ui/src/index.ts`
- `packages/ui/src/components/artifact-panel/` (ticket 03: `ArtifactPanel`, `ArtifactPanelHead`, `ArtifactPanelBody`, `ArtifactPanelPages`, which the stories put the viewer inside)

## Requirement

`@helios/ui` gains the viewer of a document, `DocumentViewer`, in `packages/ui/src/components/document-viewer/`, for a PDF. Ticket 05 adds the other kinds and states to the same entry point.

**The view.** `DocumentViewer` for a PDF takes the bytes of the file (a `Blob` or an `ArrayBuffer`), the page to show and, optionally, a passage to highlight: the page and the quoted text (`{page, quote}`, the shape of a citation). It draws the pages of the document one under another, each as the document has it.

- It reports the number of pages once the document is read, and the page in view as the person scrolls, so the head can read "Page 4 of 12".
- Asking for a page scrolls to that page.
- A page is drawn only when it comes into view. Every page of the document can be reached; there is no cap on the pages shown.
- The highlight marks the text of the quote on its page. It is drawn as `mark` elements over or in the text of the page, so it can be found from outside as `mark` inside the viewer. Whitespace and line breaks that differ between the quote and the text of the page do not prevent the match.
- When the quote is not found on the page, nothing is highlighted and the view says so through a callback; the caller decides what to show.
- A page with no text at all is a scan: the view reports it for that page through a callback.
- The pages keep the document's own colours in light and dark. The paper, ink and highlight colours of a page are fixed values, not theme tokens.

**Counting pages.** `countPdfPages(file)` takes a `File` or a `Blob` and gives the number of pages. The web calls it before uploading.

**pdf.js behind an adapter.** `pdfjs-dist` becomes a dependency of `packages/ui`. One module, `packages/ui/src/components/document-viewer/pdfjs-adapter.ts`, is the only file of the repository that imports it; the view and `countPdfPages` talk to the adapter. The adapter is the seam the tests fake.

**The decision record.** `docs/decisions/00NN-document-viewer-pdfjs.md`, with the next free number at the time of writing and its row in `docs/decisions/README.md`. It covers: the adapter; the worker set-up; pages drawn only as they come into view, with no cap on the pages shown; the pages keeping the document's own colours in both themes; the highlight found by matching the cited text in the text of the page.

**The sample documents.** Synthetic, with no protected health information, committed under `packages/ui/fixtures/documents/` with a short `README.md` that names each file and says how it was made. Each file stays under 300 KB. Later epics validate with these files: the names and the sentences are exactly these.

| File | What it holds |
|---|---|
| `discharge-policy-2026.pdf` | 12 pages with real text. Page 1 is the cover of C9: "Northgate Health", "Discharge policy 2026", "Approved by the Laboratory Stewardship Committee" and the contents (Purpose, Scope, Targets, Responsibilities, Review). Page 4 is the page of C10: the headings "3 Targets", "3.1 Discharge summary", "3.2 Tests pending at discharge", "3.3 Follow-up", and under 3.2 the sentence "No more than 15% of discharges may leave with at least one test still pending." |
| `discharge-policy-2025.pdf` | 10 pages with real text. Page 3 holds the sentence "No more than 18% of discharges may leave with at least one test still pending." |
| `discharge-policy-2019-scanned.pdf` | 9 pages that are images only, with no text layer. Page 3 pictures the page of `Document-Scan.dc.html` ("3. Targets", "No more than 20% of discharges may leave with at least one test still pending.") |
| `ward-board.png` | A synthetic picture of a ward board, for the image view of ticket 05 |
| `action-list.txt` | The text of artboard C17, below, exactly |

`action-list.txt`:

```
Laboratory Stewardship Committee
Action list, September 2026

1. Oncology presents its plan for tests pending
   at discharge at the next meeting.

2. Follow-up of pending results stays with the
   discharging service. Hospital Medicine pilots
   a weekly list from October.

3. Send-out tests are reviewed with the reference
   laboratory before the end of the quarter.

4. The target for 2027 is discussed in December.
```

**The name.** The new component is `DocumentViewer`, in its own folder `document-viewer`. The library already has a `DocumentView` (`packages/ui/src/components/document-view/`), the reading grid of the earlier analysis and report pages: it is not renamed, not reused and not changed.

## Acceptance

1. `DocumentViewer` and `countPdfPages` are exported from `@helios/ui`. `DocumentView` is still exported and nothing under `packages/ui/src/components/document-view/` or `apps/web` changed.
2. Storybook has, under "Assistant/DocumentViewer", the stories:
   - `Pdf`: `discharge-policy-2026.pdf` under the head of ticket 03 ("Discharge policy 2026.pdf", "PDF · 12 pages · attached to this conversation", "Page 1 of 12", Previous page disabled). Next page moves to page 2 and the head reads "Page 2 of 12"; scrolling changes the page the head names.
   - `CitedPassage`: the same document opened on page 4 with the sentence "No more than 15% of discharges may leave with at least one test still pending." highlighted and the head reading "Page 4 of 12". Next page moves to page 5 and the head reads "Page 5 of 12".
3. The view reports the number of pages and the page in view. A unit test named `DocumentViewer > reports the number of pages and the page in view` covers it.
4. Asking for a page shows it, forwards and backwards. A unit test named `DocumentViewer > goes to the page it is asked for, forwards and backwards` covers it.
5. A page is drawn only when it comes into view, and the last page of a long document can be reached. A unit test named `DocumentViewer > draws a page only when it comes into view, with no cap on pages` covers it.
6. A quote is highlighted on its page although the page breaks it across lines and spaces it differently. A unit test named `DocumentViewer > highlights a quote that the page breaks across lines` covers it.
7. A quote that is not on the page highlights nothing and is reported once. A unit test named `DocumentViewer > says when the quote is not on the page and highlights nothing` covers it.
8. A page with no text is reported as a scan. A unit test named `DocumentViewer > reports a page with no text as a scan` covers it.
9. `countPdfPages` gives 12, 10 and 9 for the three sample PDFs. A unit test named `countPdfPages > counts the pages of the sample documents` covers it.
10. The sample documents hold what the table says: the sentence of 2026 on its page 4, the sentence of 2025 on its page 3, and no text on any page of the scanned one. A unit test named `Sample documents > hold the cited sentences on their pages and no text in the scan` covers it, reading the committed files through the adapter.
11. `packages/ui/fixtures/documents/` holds exactly the five files of the table and a `README.md` that names the five; none is over 300 KB; `action-list.txt` is the text above.
12. `pdfjs-dist` is a dependency in `packages/ui/package.json`, and `packages/ui/src/components/document-viewer/pdfjs-adapter.ts` is the only file under `packages/ui/src` and `apps/web/src` that imports it.
13. `docs/decisions/` has one record whose file name ends in `-document-viewer-pdfjs.md`, listed in `docs/decisions/README.md`; it speaks of the adapter, the worker, pages drawn as they come into view, the document's own colours in both themes, and the highlight by matching the cited text.
14. Hex colours appear in exactly one file under `packages/ui/src/components/document-viewer/`: the one that declares the fixed colours of a page once, with a comment that says why they are not theme tokens.
15. `packages/ui/README.md` and the component table of `.agents/skills/ui/SKILL.md` name `DocumentViewer` and `countPdfPages`.
16. The highlight is `mark` elements inside the viewer, and there is none when nothing is highlighted. A unit test named `DocumentViewer > draws the highlight as mark elements inside the viewer` covers it.
17. `pnpm --filter @helios/ui check`, `pnpm --filter @helios/ui test` and `pnpm --filter @helios/ui build` exit 0.

## Constraints

- Library conventions: `document-viewer.tsx`, `document-viewer.stories.tsx`, `document-viewer.test.tsx` in the folder (the tests that read the sample files may sit in a second test file of the same folder, with the test environment they need); `data-slot` on the parts; export from `packages/ui/src/index.ts`.
- `pdfjs-dist` is the only new dependency, pinned as the other dependencies of the package are, and it enters through `pdfjs-adapter.ts` alone. A consumer that never shows a document does not load it with the rest of the library; the record says how the worker reaches an app.
- Tests run without a browser canvas: everything about the view fakes the adapter. Only acceptance 9 and 10 read the committed files, through the real adapter, for page counts and text; no page is painted in a test. No wall-clock bounds in tests.
- No cap on pages (owner's rule): a page off screen costs nothing, and every page stays reachable.
- The fixed paper, ink, rule and highlight values are declared once, in one file of the folder, with a comment that says why (a document page looks the same in both themes; the artboard CSS does the same under `.cv-dv`). Everything around the pages (the ground of the view, borders, focus rings) comes from the theme contract.
- The view has no head, no page stepping of its own and no Close: those are `ArtifactPanel`'s (ticket 03). The stories put the view inside `ArtifactPanel` with `ArtifactPanelPages`. No second head is drawn.
- The pages are reachable with the keyboard: the scrolling region can take focus and scrolls with the keys, with the focus ring of the tokens. The highlight is `mark` elements.
- No zoom, no search inside the document, no download (pending row 258).
- Sample documents are synthetic: an invented hospital ("Northgate Health"), no person's name, no patient data (rule 12 of `AGENTS.md` applies to fixtures). Nothing generated at build time is committed besides the five files and their README.
- Copy in the stories is literal from C9 and C10. Sentence case. Rule 9: never "chat".
- Rule 10: both stories are drawn. A state added beyond them is tagged `inferred` (ADR 0012).
- Rule 20: the tests guard the rules above, not markup.
- No design-system `preview.html` exists for this part, so no fidelity fixture is required; say so in the report.
- Follow the existing structure of the workspace; state the new dependency in the report.

## Out of scope

- Text, image, loading, the scan note and the document that cannot be shown (`01-ui-parts/05-document-views`).
- The frame, its head, page stepping and Close (`01-ui-parts/03-panel-frame`).
- Fetching a document, opening it from a chip or a page link, the address of the page, what the web shows when a quote is not found (`04-document-on-the-right`, `05-cited-passage`). Any change in `apps/web`.
- Refusing a PDF over 600 pages: the web's, with `countPdfPages` (`03-attach-and-send`).
- The existing `DocumentView` (`packages/ui/src/components/document-view/`, used by `apps/web/src/pages/analyses/AnalysisDocument.tsx` and `apps/web/src/pages/reports/ReportDocument.tsx`): untouched. Not renamed, not reused, not moved.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check`, `pnpm --filter @helios/ui test` and `pnpm --filter @helios/ui build` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- No protected health information and no secret in a fixture, a story or a test.
- Nothing committed; the report lists the files touched, the new dependency with its version, the number of the decision record, and says that no fidelity fixture applies to the new view.
