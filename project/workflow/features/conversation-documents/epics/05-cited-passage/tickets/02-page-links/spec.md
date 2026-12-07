# Ticket 02 · A page link opens the page with the passage highlighted

Feature: `conversation-documents` · Epic: `05-cited-passage` · Size: M · Depends on: `05-cited-passage/01-reader-citations`, `04-document-on-the-right/02-document-shown`

## Read first

- `docs/modules/01-conversation/conversation-documents/brief.md` (feature brief: "Behaviour", "States", scenario S4)
- `/home/andres/Helios/titration/.claude/workflow/features/conversation-documents/brief.md`, "Contracts fixed by this analysis" (Assistant service: `sources.citations` and the link form; Web: what is open on the right lives in the address) and decision 2 of "Decisions from the briefing"
- `/home/andres/Helios/titration/.claude/workflow/features/conversation-documents/epics/05-cited-passage/epic.md`, scenarios S1 to S5 and "Notes for the tickets"; `/home/andres/Helios/titration/.claude/workflow/features/conversation-documents/epics/04-document-on-the-right/epic.md`, "Notes for the tickets" (the address parameters, Close and its memory, the page parameter)
- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md` ("Rules fixed by the design", "Composition", "Checks")
- `apps/web/README.md` ("Layers", "Rules", and what it says of links in an answer and of the conversation page)
- `docs/design/modules/01-conversation/brief.md`, "Walkthrough and why" point 6 with its paragraphs "The document on the right" and "The document in its other states", and "Patterns fixed here" (The Assistant links what it names)
- Artboards in `docs/design/mockups/conversation-first/project/`: `Attach-Answer.dc.html` (C6, the link in the answer), `Attach-Cited.dc.html` (C10, the link that is open drawn as `cv-cite`, the page with the passage in `mark`), `Attach-Several.dc.html` (C11), `Document-Text.dc.html` (C17, the cited lines of a text), `Document-Scan.dc.html` (C18, the line `cv-dv__note`); the rules `.cv-cite`, `.cv-dv mark` and `.cv-dv__note` of `conversation-first.css`
- `docs/decisions/0018-assistant-contract.md`, the amendment written by `05-cited-passage/01-reader-citations` (`sources.citations`, the link form), and `docs/decisions/0020-assistant-skills-agents-and-client-tools.md`
- `apps/web/src/shell/AssistantAnswerView.tsx` and `AssistantAnswerView.test.tsx` (the answer gives `RichText` the product's navigation today), `apps/web/src/shell/AssistantConversation.tsx`, `apps/web/src/shell/useConversationAddress.ts`, `apps/web/src/shell/boundary.test.ts`
- `apps/web/src/services/assistant/assistant.contract.ts` (`TurnSources`, `TurnRecord`, the `sources` event), `apps/web/src/stores/assistant.turns.ts`, `apps/web/src/stores/assistant.types.ts`, `apps/web/src/stores/assistant.ts`
- `apps/web/src/pages/conversation/ConversationPage.tsx` as `04-document-on-the-right/01-open-and-close` and `02-document-shown` leave it: the address parameters `document`, `page`, `cite`, the way a document is opened on the right, the memory Close uses, the head and its quiet line
- `packages/ui/src/components/rich-text/rich-text.tsx` (`onNavigate`, the in-product link) and its tests; `DocumentViewer` (its passage `{page, quote}`, the callbacks for a quote not found and for a scanned page) and the quiet line `ArtifactPanelNote`, in `packages/ui/src/components/document-viewer/` and the panel's folder, built by `01-ui-parts/04-pdf-view`, `05-document-views` and `03-panel-frame`; `packages/ui/README.md`

## Requirement

A link to a document in an answer opens that document on the right of the conversation, on its page, with the text the Assistant cited highlighted.

**The link.** `AssistantAnswerView` gives `RichText` a navigation that recognises an address starting with `/documents/`, of the form `/documents/<documentId>?page=<n>&cite=<citationId>` (`page` and `cite` may be missing). Instead of navigating, it opens that document on the right by setting `document`, `page` and `cite` in the address of the conversation page, with the mechanism `04-document-on-the-right` built; a parameter the link does not carry is not set. Any other in-product address navigates as today. A `/documents/` link whose document is not of this conversation does nothing.

**The citation.** The contract in `assistant.contract.ts` gains `sources.citations: [{id, documentId, page, quote}]`, read from the `sources` event of a streaming turn and from a turn read from the service. When `cite` is set in the address, the page finds that citation in the turns of the conversation and passes its `{page, quote}` to `DocumentViewer` as the passage to highlight; for a text document, the quote alone.

**The active link.** The link that is open is drawn as the active one (the artboard's `cv-cite`): the link whose `cite` equals the address's. No other link is drawn so.

**A scan, and a quote that is not there.** On a PDF page with no text, the line "This page is a scan, so the passage cannot be highlighted." shows in the frame's quiet line (`ArtifactPanelNote`) while a `cite` is asked for on that page. A quote not found on a page that has text: no highlight and no line. A `cite` that names no citation of the conversation: the document opens on the page the address names, with no highlight and no line.

**A second link.** Opening the same document on another page from a second link moves the open document; it is one entry for Close, not two.

**After a reload.** The citations come back with the turns, so the same link opens the same page with the same passage highlighted.

**Tests of the web.** Each of these exists and its title contains the phrase quoted, so it can be run by name:

| The title contains |
|---|
| `opens a document address on the right` |
| `navigates any other in-product address` |
| `ignores a document that is not of this conversation` |
| `passes the citation of the turn as the passage` |
| `passes the quote alone for a text document` |
| `marks the open citation link as active` |
| `shows the scan line` |
| `a missing citation highlights nothing` |
| `second link moves the open document` |

## Acceptance

Observable statements; the validator checks them from the outside.

1. In a conversation whose answer links page 4 of `discharge-policy-2026.pdf` with a citation, clicking the link keeps the address on `/conversations/<id>` and sets `document=<that document id>`, `page=4` and `cite=<the link's citation id>` in it; the product is not loaded again and no new tab opens.
2. After that click the document is open on the right: the head reads "Page 4 of 12" and a highlighted passage with text shows on the page (the sentence the Assistant cited; for the scenario's question, "No more than 15% of discharges may leave with at least one test still pending.").
3. With two documents in the message, clicking the link to `discharge-policy-2025.pdf` opens that document (its name in the head) on "Page 3 of 10" with a highlighted passage, and the chip of that document is the only one marked as open (`data-open` on its `[data-slot="document-chip"]`).
4. A link to a text document opens the text on the right with the cited lines highlighted and no page controls; the address has `document` and `cite` and no `page`.
5. A link to a page of a scanned PDF opens the document on the page the link names with nothing highlighted; when the link carries a `cite`, the line "This page is a scan, so the passage cannot be highlighted." shows under the head (unit test; the validation checks it when the Assistant writes such a link).
6. After a reload of the conversation, clicking the same link opens the same page with the same passage highlighted.
7. An in-product address that does not start with `/documents/` navigates as before; a `/documents/` link whose document is not of this conversation changes nothing: the address and what is open on the right stay as they were (unit tests).
8. The link whose `cite` equals the address's is drawn as the active one and no other is (unit test).
9. A quote not found on a page that has text, and a `cite` that names no citation, highlight nothing and show no line (unit test).
10. A second link to the same document on another page moves the open document; one Close then closes it or brings back what was open before that document (unit test).

## Constraints

- The owner's rule on the Assistant binds here too: the product decides the Assistant's tools, data and context, and never scripts what it says per scenario. The web opens what the answer links and shows what the turn stored; it never rewrites an answer, never adds a link the Assistant did not write, and never builds one from the citations. The agent files gained the link form in `05-cited-passage/01-reader-citations` and nothing scenario-specific; this ticket does not touch them.
- A quote is content of the person's document: it is kept with the turn in the store's memory and shown on the page, never logged, never put in the address (the address carries the citation's id only) and never sent anywhere else. The web logs nothing about documents.
- The contract types follow ADR 0018's amendment exactly; the web adds nothing the service does not send.
- The address is the state: `document`, `page`, `cite` on the conversation page (the feature brief's contract). No second place holds what is open. The rule for a link is the address: starts with `/documents/` opens on the right; any other in-product address navigates; no list of known pages.
- Copy is exactly "This page is a scan, so the passage cannot be highlighted." (rule 10). No other new copy; no line for a quote that is not found.
- The navigation is passed down from the shell: `packages/ui` knows nothing of the router, and outside `shell/` nothing imports `react-router` (`apps/web/src/shell/boundary.test.ts`). Pages read stores and never call the HTTP client; services never import React.
- Compose `@helios/ui` parts (`RichText`, `DocumentViewer`, `ArtifactPanelNote`); no hand-rolled markup and no new styles in the app. If drawing the active link needs something `RichText` does not offer, add the smallest prop to `RichText` in `packages/ui` with its test and story, and say so in the report; then `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` are green too.
- Vocabulary (rule 9): the Assistant, a conversation; never "chat".
- Tests guard the rules (rule 20): a `/documents/` address never leaves the conversation, another address still navigates, the passage comes from the turn's citation, the scan line shows only with a `cite` on a page without text. Not markup.
- `apps/web/README.md` says how a link to a document opens and where the highlighted passage comes from (rule 13).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The citations themselves, the link form in the agent files and what the Assistant links: `05-cited-passage/01-reader-citations`; its wording is never scripted.
- Finding and marking the quote in a page, the scan detection and the states of `DocumentViewer`: `01-ui-parts/04-pdf-view` and `05-document-views`.
- The panel, Close, chips opening a document, fetching and page stepping: `04-document-on-the-right`.
- Word and Excel (pending row 256, issue #411).
- Highlights on images: an image opens whole and never has a highlight.
- Tabs for several things on the right (pending row 257); zoom and search inside the document, download (pending row 258).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing new is logged; no quote, document name or address reaches a log.
- Nothing committed; the report lists the files touched.
