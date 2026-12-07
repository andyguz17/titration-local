# Epic 04 · The document on the right

Feature: `conversation-documents` · Status: see `state.json`

## Goal

A document opens on the right of the conversation, where an artifact goes. A click on its chip opens it; attaching opens it by itself when nothing is open there. One thing is open at a time, the open one is marked in the conversation, and Close brings back what was open before or gives the conversation the full width. The document shows as its kind: a PDF by pages, an image, a text; while it is fetched; and when it cannot be shown.

## Why this is one testable unit

A person does it in the web app with the sample files: attach, click chips, step pages, close, reload.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py conversation-documents up
```

Open: http://localhost:5374. Ready when: Start shows "What are we working on today?".

## Scenarios

### S1 · Attaching opens it when nothing is open

- Given: a conversation with nothing open on the right
- When: the person attaches `discharge-policy-2026.pdf`
- Then: once it is uploaded the document opens on the right: the head reads "discharge-policy-2026.pdf", "PDF · 12 pages · attached to this conversation" and "Page 1 of 12"; the first page is drawn; the chip in the composer is marked as open; the conversation column is narrow

### S2 · Step pages and close

- Given: the document open on page 1
- When: the person presses Next page three times, then Close
- Then: the head reads "Page 4 of 12" and the page shows "3.2 Tests pending at discharge"; after Close the panel is gone, the conversation takes the full width and no chip is marked

### S3 · One at a time, and Close brings back the one before

- Given: a message sent with `discharge-policy-2026.pdf` and `action-list.txt`
- When: the person clicks the PDF chip in the thread, then the text chip, then Close
- Then: the PDF opens; the click on the text chip replaces it with the text shown as it is in a fixed-width face, with no page controls, and marks the text chip instead; Close brings the PDF back; a second Close gives the full width

### S4 · An image, and a reload

- Given: a message sent with `ward-board.png`
- When: the person clicks its chip, then reloads the page
- Then: the image shows whole on the right with the head "ward-board.png" and "Image" with its size; after the reload the image is still open

### S5 · A document that cannot be shown

- Given: a document open on the right and the titration service not answering for documents
- When: the person clicks the chip of another document
- Then: the panel reads "This document cannot be shown right now." and "It is still attached to this conversation, and the Assistant's answer is not affected.", with Try again

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-open-and-close` | M | `01-ui-parts/03-panel-frame`, `03-attach-and-send/03-documents-in-thread` | The panel in the conversation page: what is open lives in the address; chips open it and are marked; attaching opens it when nothing is open; Close brings back the one before |
| `02-document-shown` | M | `04-document-on-the-right/01-open-and-close`, `01-ui-parts/05-document-views` | The open document fetched and shown by kind, with page stepping, loading and not shown with Try again |

## Notes for the tickets

Design: `docs/design/modules/01-conversation/brief.md` point 6 and its paragraphs ("The document on the right", "One thing on the right at a time", "The document in its other states"); artboards C9, C10, C15 to C19. The contracts are in the feature folder's `brief.md`. UI rules as in epic 03.

`01-open-and-close` (`apps/web`):
- What is open on the right is read from the address of the conversation page: `document=<documentId>`, with `page=<n>` and `cite=<citationId>` optional (those two are used by epic 05; this ticket carries them through untouched). Opening a document sets them with a navigation that adds a history entry; so the browser's Back also goes back.
- `ConversationPage` renders `SplitArtifact` with `ArtifactPanel` when `document` names a document of this conversation: one of a stored turn, or one attached in the composer and uploaded. An id that is neither opens nothing and the parameter is dropped.
- Close: the page keeps, in memory, the things opened on the right since it was mounted, in order. Close shows the one before the current one, or removes the parameters when there is none. After a reload there is no memory: Close gives the full width. The memory is written so an analysis or a report can be an entry later (a kind and an id), though only documents exist now.
- A chip whose document is open is marked (`open`). Chips in the thread and ready chips in the composer are controls that open their document; a chip that is uploading or failed is not.
- Attaching opens by itself: when an upload finishes in a conversation and nothing is open on the right, that document opens. With several uploading at once, the first to finish opens and the others do not replace it. Never on Start.
- Removing the chip of the open document closes it (as Close does).
- The rail: `shell-frame` shows the menu as a rail while an artifact is open; the document counts as one. Use what the frame already offers for that; do not add a second mechanism.
- Tests: the address driving the panel; the mark; Close with and without a one-before; attach opening only when nothing is open; an unknown id dropped.

`02-document-shown` (`apps/web`):
- The head: the icon of the kind, the document's name, the subtitle "<second line of the chip> · attached to this conversation", page stepping for a PDF ("Page n of N" from the view), Close.
- The content is fetched as bytes from `/api/titration/documents/{id}/content` with the identity headers the web's http layer adds (never as a plain `src`), once per document while the page is open; going back to a document already fetched does not fetch again.
- While fetching: the loading state. A failure, a 404 or a 503: the not-shown state; Try again fetches again.
- By kind: a PDF through `DocumentViewer` with the page from the address (`page`, default 1); stepping pages and scrolling update the head and replace the `page` parameter without adding history entries. A text and an image through their views. An image over the panel's size is fitted.
- The pages keep the document's colours in the dark theme.
- Nothing here reads `cite`; the highlight is epic 05.
- Logs: the web logs nothing about documents.
- Tests: the head for each kind; fetch once; the two failure paths and Try again; the page parameter in and out.
