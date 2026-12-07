# Epic 03 · Attach and send

Feature: `conversation-documents` · Status: see `state.json`

## Goal

Attach works. On Start and in a conversation a person adds one or several documents, sees each as a chip while it uploads and when it is ready, is told why a file was not accepted, can try a failed upload again or remove it, and sends the message with its documents. The thread shows the chips above the message, also after a reload and on a message that waits, and the progress line says the document was read.

## Why this is one testable unit

A person does it all in the web app with the sample files of `packages/ui/fixtures/documents/`: attach, look, remove, send, reload.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py conversation-documents up
```

Open: http://localhost:5374. Ready when: Start shows "What are we working on today?".

## Scenarios

### S1 · Attach in a conversation, send, reload

- Given: a conversation with one answered message
- When: the person presses Attach, chooses `discharge-policy-2026.pdf`, types "According to this policy, what is the target for tests pending at discharge? Say the page." and sends; then reloads the page
- Then: before sending, a chip reads "discharge-policy-2026.pdf" and "PDF · 12 pages" with a remove control, the note reads "PDF, image or text" and the line under the composer reads "The document stays in this conversation. It is not added to your data."; after sending, the chip sits above the message in the thread with no remove control, the answer mentions 15%, and the line above the answer starts with "Read the document"; after the reload the chip is still above the message

### S2 · Files that are not accepted

- Given: a conversation
- When: the person attaches a file named `budget.xlsx` and a PDF of more than 32 MB
- Then: no chip appears and the composer shows "budget.xlsx was not attached. Attach takes a PDF, an image or text." and "<name> was not attached. A document can be up to 32 MB."; attaching `action-list.txt` next removes those lines and shows a chip reading "Text" and its size

### S3 · Remove before sending

- Given: a chip in the composer
- When: the person presses its remove control and sends a message
- Then: the chip is gone, the note no longer reads "PDF, image or text", and the message in the thread has no chip

### S4 · Attach on Start

- Given: Start
- When: the person attaches `discharge-policy-2026.pdf` and `ward-board.png`, types a question and sends
- Then: on Start both chips sit in the composer ("PDF · 12 pages" and "Image" with its size), the note reads "PDF, image or text" instead of the data date, and the line "Documents stay in this conversation. They are not added to your data." shows under the composer; after sending, the conversation opens with both chips above the message and the line above the answer starts with "Read"

### S5 · A message that waits keeps its documents

- Given: a conversation where the Assistant is working on an answer
- When: the person attaches `action-list.txt`, types a message and sends it
- Then: the message waits with its chip shown; when it is sent, the chip sits above it in the thread

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-attach-in-conversation` | L | `01-ui-parts/02-composer-documents`, `02-conversation-owns-documents/02-document-delete` | The conversation composer: choose files, refuse what is not accepted, upload with the page count, uploading and failed with Try again, remove deletes, Send waits, the message carries its documents |
| `02-attach-on-start` | M | `03-attach-and-send/01-attach-in-conversation` | The same on Start: the chips, the note, the line; the first message carries its documents; leaving Start without sending deletes them |
| `03-documents-in-thread` | M | `02-conversation-owns-documents/04-turn-document-details`, `03-attach-and-send/01-attach-in-conversation` | Chips above the message in the thread, after a reload and on a waiting message; "Read the document" in the progress line |

## Notes for the tickets

UI rules: `.agents/skills/ui/SKILL.md` (pages are library parts plus store reads; no hand-written interactive elements; the two greps of the skill return nothing). Design: `docs/design/modules/01-conversation/brief.md` point 5 and its paragraphs; artboards C5, C11, C12, C13, C14, C20. The contracts are in the feature folder's `brief.md`.

`01-attach-in-conversation` (`apps/web`):
- One place holds what is attached and not yet sent, per composer: one set for Start and one per conversation. Each entry: a local id, the name, the kind, the size, the pages, its state (`uploading`, `ready`, `failed`) and the document id once uploaded. The existing `stores/documents.ts` and `services/documents` are rewritten to this; nothing of the analysis link remains in them.
- Choosing files, in order: (1) a file whose media type or extension is not accepted is refused with "<name> was not attached. Attach takes a PDF, an image or text."; (2) over 32 MB: "<name> was not attached. A document can be up to 32 MB."; (3) a PDF is counted with `countPdfPages`; over 600: "<name> was not attached. A PDF can be up to 600 pages."; a PDF that cannot be counted (damaged, protected) is uploaded without pages and its chip reads "PDF"; (4) files beyond ten in the composer: "<name> was not attached. A message takes up to 10 documents." The lines stay until the next attach or the next send. Accepted files are attached even when others in the same pick were refused.
- Upload: `POST /api/titration/documents` with `file` and, for a counted PDF, `pages`. While it runs the chip reads "Uploading…" and its remove control cancels the request. A 415, 413 or 400 `document-too-many-pages` from the service turns into the matching refusal line and no chip. Any other failure, the network, or 503 leaves the chip as "Did not upload · Try again"; Try again uploads the same file again.
- Remove: an entry that has a document id is deleted with `DELETE /api/titration/documents/{id}`; a failure of that call is ignored (the sweep removes it). Leaving the conversation page with unsent entries deletes them the same way.
- Send is disabled while any entry is uploading or failed, and as today without text. Sending passes the ready documents to `ask` with their details (id, name, media type, size, pages), so the message shows its chips at once, before the service answers; only the ids are sent to the service. It then clears the composer's entries and its refusal lines.
- A turn rejected with 409 `document-in-another-conversation` or 404 `document-not-found` shows as the existing failed-message state of the conversation; no new copy.
- The note of the composer reads "PDF, image or text" while the composer has at least one entry and is empty otherwise. The line under the composer shows while the composer has an entry or the conversation has a turn with documents: singular for one document in the composer or, with none in the composer, always singular; plural "Documents stay in this conversation. They are not added to your data." when the composer holds more than one.
- A message sent while the Assistant works waits with its document ids: `queueMessage`, `sendWaitingNow`, `sendNextWaiting` and `WaitingMessage` carry them.
- Tests (vitest): the refusal rules in their order, the three states of an entry, Try again, remove calling delete, Send waiting, the queue carrying documents.

`02-attach-on-start` (`apps/web`):
- `StartAsk` uses the same place with the Start set and the same rules. The note of the Start composer shows the data date when nothing is attached and "PDF, image or text" when something is. The line shows under the composer while something is attached.
- `startConversation` and `useStartConversation` take the document ids; the first turn of the new conversation carries them. The move from Start to the conversation (the composer travelling down) is unchanged.
- Leaving Start without sending deletes its unsent documents. Nothing opens on the right on Start.
- Tests: the first message carrying its documents; the note switching; the deletion on leaving.

`03-documents-in-thread` (`apps/web`):
- `AssistantTurnDocuments` draws one `DocumentChip` per document of the turn, above the person's message, right-aligned, wrapping, from the turn's stored `documents` (name, media type, size, pages). The in-memory names map is removed. The order in `AssistantConversation` becomes: the chips, the question, the trace line; `apps/web/README.md` says so.
- A waiting message (`ConversationQueue`) shows its chips above its text; the library's `QueuedMessage` gets a place for them if it has none.
- The progress line: when the finished steps of a turn include reads by the document reader, the line that reads "Worked for N s" reads "Read the document · worked for N s" for one distinct document and "Read N documents · worked for N s" for several, counted by the distinct `documentId` of those steps (the field epic 02, ticket `04-turn-document-details`, adds to them). The live line while it works is unchanged. This lives where `trace.ts` builds that line.
- Chips in the thread have no remove control. Opening a document from a chip is epic 04; until then the chip is not a control.
- Tests: the chips from a stored turn; the line for one and for several documents; a turn with no documents draws nothing.
