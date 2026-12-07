# Epic 05 · The cited passage

Feature: `conversation-documents` · Status: see `state.json`

## Goal

When the Assistant answers from a document, the place it points at is a link. A click opens the document on the right on that page with the passage it cited highlighted. With several documents the link names the document. A scanned page opens without a highlight and says why.

## Why this is one testable unit

A person asks a question against a sample document in the web app and clicks the link in the answer.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py conversation-documents up
```

Open: http://localhost:5374. Ready when: Start shows "What are we working on today?".

## Scenarios

### S1 · A page link opens the page with the passage highlighted

- Given: a conversation
- When: the person attaches `discharge-policy-2026.pdf`, asks "According to this policy, what is the target for tests pending at discharge? Say the page." and clicks the link in the answer
- Then: the answer mentions 15% and holds a link whose text names page 4; the click opens the document on the right, the head reads "Page 4 of 12", and the sentence "No more than 15% of discharges may leave with at least one test still pending." is highlighted on the page; the page did not navigate away from the conversation

### S2 · Several documents

- Given: a conversation
- When: the person attaches `discharge-policy-2026.pdf` and `discharge-policy-2025.pdf`, asks "What changed in the target for tests pending at discharge between these two policies? Say the document and the page for each." and clicks the link that names the 2025 policy
- Then: the answer holds two links, each naming its document and its page; the click opens `discharge-policy-2025.pdf` on page 3 with "No more than 18% of discharges may leave with at least one test still pending." highlighted, and the 2025 chip is the one marked

### S3 · A text file

- Given: a conversation
- When: the person attaches `action-list.txt`, asks "Who follows up pending results, according to this list?" and clicks the link in the answer
- Then: the text opens on the right with the lines about follow-up highlighted

### S4 · A scanned PDF

- Given: a conversation
- When: the person attaches `discharge-policy-2019-scanned.pdf`, asks "What target does this policy set for tests pending at discharge? Say the page." and clicks the link in the answer, if the answer has one
- Then: the document opens on the page the link names, nothing is highlighted, and the line "This page is a scan, so the passage cannot be highlighted." shows under the head

### S5 · After a reload

- Given: the answer of S1
- When: the person reloads the page and clicks the link again
- Then: the same page opens with the same sentence highlighted

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-reader-citations` | L | `02-conversation-owns-documents/04-turn-document-details` | Assistant: the reader returns, with its answer, the page and the exact text it cited; the turn stores them as `sources.citations`; the Assistant knows the form of a link to a document |
| `02-page-links` | M | `05-cited-passage/01-reader-citations`, `04-document-on-the-right/02-document-shown` | Web: a link to a document opens it on the right on its page, with the citation's text highlighted; the scan line when the page has no text |

## Notes for the tickets

Design: `docs/design/modules/01-conversation/brief.md` point 6 and "Patterns fixed here" (the Assistant links what it names); artboards C6, C10, C11, C17, C18. The contracts are in the feature folder's `brief.md`. The owner's rule on the Assistant: decide its tools, data and context, never script what it says per scenario.

`01-reader-citations` (`services/assistant`):
- The model's citations are turned on for the document the reader reads: a PDF and a text document are sent so the model answers with citations (for a PDF the page and the cited text; for text the character range and the cited text). Images have none. Read the Claude API reference for citations and the types of `@anthropic-ai/sdk` and `@strands-agents/sdk` in `node_modules` before designing; do not rely on memory for field names.
- Known state: the Strands `AnthropicModel` drops the `citations` setting of a document block when it formats the request, while its response side maps citations; `AgentResult.toString()` keeps only text. Preferred way: keep the reader a subagent of the harness and enable citations at the model provider's request-formatting seam with the smallest extension. If the SDK offers no seam without copying its internals, call the Messages API from the reader tool with `@anthropic-ai/sdk`, keeping the prompt file and model of `.agent/agents/document-reader.md` and the same step events. The report and the decision record say which and why.
- The reader's result to the orchestrator: its answer and a list of citations, each `{id, documentId, page, quote}` (`page` null for text). Ids are unique inside the turn across several reads (`c1`, `c2`, …). The orchestrator's context for that tool result names each citation with its id so it can link it.
- The turn stores them in `sources.citations` and the `sources` event carries them; `GET /conversations/{id}` returns them. Merging keeps every citation (the existing dedupe by kind and id of `items` does not apply to them). A turn that read no document has no `citations` key.
- `.agent/agents/assistant.md`, where it says to link what it names, gains the form of a link to a document: `/documents/<documentId>?page=<n>&cite=<citationId>`, `page` and `cite` left out when there is none, and that with several documents in the conversation the link's text names the document. `.agent/agents/document-reader.md` keeps asking for the page or section in words. No per-scenario wording is added to either file.
- A quote is protected content of the person's document: it is stored with the turn and never logged. Logs keep ids, counts and sizes.
- ADR 0018 is amended, dated, for `sources.citations` and the link form; a short new record (or a dated section of ADR 0020) states how citations are obtained. README follows.
- Tests: the reader spec with a faked model answer carrying page and character citations; the mapper and the store specs for `sources.citations`; ids unique across two reads in a turn; nothing logged from a quote.

`02-page-links` (`apps/web`):
- `AssistantAnswerView` gives `RichText` a navigation that recognises an address starting with `/documents/`: instead of navigating, it opens that document on the right by setting `document`, `page` and `cite` in the address of the conversation page (epic 04's mechanism). Any other in-product address navigates as today. A `/documents/` link whose document is not of this conversation does nothing.
- The contract in `assistant.contract.ts` gains `sources.citations`. When `cite` is set, the page finds that citation in the turns of the conversation and passes its `{page, quote}` to `DocumentViewer` as the passage to highlight; for a text document, the quote alone.
- The link that is open is drawn as the active one (the artboard's `cv-cite`): the link whose `cite` equals the address's.
- A PDF page with no text: the scan line "This page is a scan, so the passage cannot be highlighted." shows in the frame's quiet line while a `cite` is asked for on that page. A quote not found on a page that has text: no highlight and no line.
- Opening the same document on another page from a second link moves the open document; it is one entry for Close, not two.
- Tests: the navigation for a `/documents/` address and for another address; the citation looked up from the turn; the active link; the scan line; a citation that is missing.
