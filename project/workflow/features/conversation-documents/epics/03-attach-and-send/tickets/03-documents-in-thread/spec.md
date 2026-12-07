# Ticket 03 · Documents in the thread

Feature: `conversation-documents` · Epic: `03-attach-and-send` · Size: M · Depends on: `02-conversation-owns-documents/04-turn-document-details`, `03-attach-and-send/01-attach-in-conversation`

## Read first

- `docs/modules/01-conversation/conversation-documents/brief.md` ("Scope", "Behaviour", scenario S2)
- `/home/andres/Helios/titration/.claude/workflow/features/conversation-documents/brief.md` ("Contracts fixed by this analysis": Assistant service, the stored turn's `documents`; "Decisions from the briefing" 4 and the givens under the table) and `/home/andres/Helios/titration/.claude/workflow/features/conversation-documents/epics/03-attach-and-send/epic.md` (scenarios S1, S4, S5; "Notes for the tickets", `03-documents-in-thread`)
- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md` ("Rules fixed by the design", "Component library", "Composition", "Checks")
- `apps/web/README.md` ("Layers", "Rules", "Stores", "Conversation pages": the thread, the queue)
- `docs/design/modules/01-conversation/brief.md` ("Walkthrough and why" point 5 with its paragraph "Several documents"; point 6, first sentence: the Assistant says it read the document)
- Artboards in `docs/design/mockups/conversation-first/project/`: `Attach-Several.dc.html` (C11: the chips above the message, right-aligned, and "Read 2 documents · worked for 31 s"), `Attach.dc.html` (C5), `Attach-Start.dc.html` (C20)
- `packages/ui/README.md` ("Assistant parts"); `DocumentChip` of `01-ui-parts/01-document-chip` (root element `data-slot="document-chip"`) with `documentChipDetail`, which words its second line, and `documentKind`; `packages/ui/src/components/queued-message/queued-message.tsx`, `queued-message.stories.tsx`, `queued-message.test.tsx`; `packages/ui/src/components/assistant-panel/trace.tsx` (`formatWorked`)
- `apps/web/src/shell/AssistantTurnDocuments.tsx`, `AssistantTurnDocuments.test.tsx`, `apps/web/src/shell/AssistantConversation.tsx` (the order inside a turn), `apps/web/src/shell/trace.ts` (`traceLabel`, `liveText`), `trace.test.tsx`, `AssistantTrace.tsx`
- `apps/web/src/pages/conversation/ConversationQueue.tsx`, `apps/web/src/stores/assistant.ts`, `assistant.types.ts` (`WaitingMessage`, `StoredStep`), `assistant.turns.ts`
- `apps/web/src/services/assistant/assistant.contract.ts` (as `02-conversation-owns-documents/04-turn-document-details` left it: the turn's `documents` as `[{id, name, mediaType, sizeBytes, pages}]`, and `documentId` on a step of the document reader, in the stream, in the stored step and in `TurnActionStep`)
- `services/assistant/src/conversation/infrastructure/document-reader-tool.ts` and `services/assistant/src/conversation/agent-definition.ts` (`DOCUMENT_READER_TOOL`), to read only: the step of the document reader that carries `documentId`
- What ticket `01-attach-in-conversation` built: `apps/web/src/stores/documents.ts`, `ask` and `WaitingMessage` taking the documents with their details (id, name, media type, size, pages), `apps/web/src/shell/ConversationDocuments.test.tsx`

## Requirement

The thread shows the documents of each message, and the progress line says they were read, as `Attach-Several` draws it.

Chips above the message. `AssistantTurnDocuments` draws one `DocumentChip` per document of the turn, above the person's message, right-aligned and wrapping, from the turn's stored `documents` (name, media type, size, pages): the name and the second line `documentChipDetail` words ("PDF · 12 pages", "Image · 1.2 MB", "Text · 4 KB"). The chips show as soon as the message is in the thread, before the service answers, from the details ticket 01 hands to `ask` with the message, and again after a reload from what the service stored. The in-memory map of names of the documents store is removed with every reader. A turn without documents draws nothing there.

The order inside a turn in `AssistantConversation` becomes: the chips, the question, the trace line, then the rest as today. `apps/web/README.md` ("Conversation pages": the thread) says so and names `DocumentChip`.

A message that waits. A waiting message (`ConversationQueue`) shows its chips above its text, from the details its `WaitingMessage` carries; the library's `QueuedMessage` gets a place for them if it has none, with its story and its row in the library's documents. When the message is sent, its chips sit above it in the thread.

The progress line. When the finished steps of a turn include reads by the document reader, the line that reads "Worked for N s" reads instead, counted by the distinct `documentId` of those steps (the field `02-conversation-owns-documents/04-turn-document-details` adds to them):

- "Read the document · worked for N s" when one distinct document was read;
- "Read N documents · worked for N s" when several distinct documents were read (the first N is their number).

N s is what the line reads today. A turn that read no document keeps "Worked for N s". The live line while the Assistant works is unchanged. This lives where `trace.ts` builds that line.

Chips in the thread and on a waiting message have no remove control. Opening a document from a chip is epic 04's: until then the chip is not a control.

## Acceptance

1. After a message is sent with `discharge-policy-2026.pdf` attached, the thread shows, above that message and aligned to the right, a chip reading "discharge-policy-2026.pdf" and "PDF · 12 pages", with no remove control; it shows before the Assistant answers.
2. After a reload of the page the chip is still above the message, with the same two lines.
3. A message sent with two documents shows both chips above it; a turn without documents shows no chip. Unit tests named `AssistantTurnDocuments > draws one chip for each document the turn stored` and `AssistantTurnDocuments > draws nothing for a turn without documents` cover it.
4. Inside a turn the chips come first, then the question, then the trace line (`documents in the thread > puts the chips above the question and the trace line under it`).
5. When the answer to a message with one document ends, the line above the answer starts with "Read the document · worked for " followed by the time (`trace labels > reads Read the document when the turn read one document`).
6. When the Assistant read two distinct documents in a turn the line starts with "Read 2 documents · worked for " (`trace labels > reads Read N documents when the turn read several`).
7. A turn that read no document keeps "Worked for N s", and the live line while the Assistant works is unchanged (`trace labels > keeps Worked for N s when no document was read`, `trace labels > leaves the live line unchanged while a document is read`).
8. A message sent with a document while the Assistant works waits with its chip shown above its text, with no remove control on the chip; when it is sent the chip sits above it in the thread (`documents in the thread > shows the chips of a waiting message above its text`).
9. `apps/web/README.md` describes the order of a turn with the chips first and names `DocumentChip`.
10. `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` exit 0; when `QueuedMessage` changed, `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` exit 0 too.

The tests named `AssistantTurnDocuments > …` live in `apps/web/src/shell/AssistantTurnDocuments.test.tsx`, those named `trace labels > …` in `apps/web/src/shell/trace.test.tsx`, those named `documents in the thread > …` in `apps/web/src/shell/ConversationDocuments.test.tsx`.

## Constraints

- Pages are library parts plus store reads (`.agents/skills/ui/SKILL.md`): the chip is `DocumentChip`, the waiting message is `QueuedMessage`; no hand-written interactive element, no hex colour. The two greps of the skill's "Checks" return nothing for the files this ticket touches. A change to `QueuedMessage` follows the library conventions (story, test, `packages/ui/README.md`, the component table of the skill) and is stated in the report.
- Copy is exactly "Read the document · worked for N s" and "Read N documents · worked for N s" (rule 10); the time is worded by the existing `formatWorked`. No other new text. Vocabulary (rule 9): the Assistant, a conversation, a document; never "chat".
- The chips are drawn from the stored turn, never from a second request per document; the web calls the services through `/api/titration` and `/api/assistant` and never calls HFS.
- No visible cap: every document of the turn has its chip (a turn carries at most ten).
- No change to the Assistant service or its contract: the count reads the `documentId` the steps of the document reader already carry; a finished reader step without it is not counted.
- Layer rules of `apps/web/README.md` hold (`apps/web/src/shell/boundary.test.ts`).
- Rule 2: list in the report every reader of the names map, of `AssistantTurnDocuments` and of `traceLabel` that was checked. Rule 20: the tests of `AssistantTurnDocuments` that assert the comma-separated line of names are rewritten here; tests guard the rules listed under Acceptance, not markup.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- A chip that opens its document on the right, and the mark of the open chip (epic `04-document-on-the-right`).
- Links to a page in the answer and the highlighted passage (epic `05-cited-passage`).
- What the Assistant says about a document, and a document it cannot read: its own words.
- The composer, its chips and its rules (tickets `01-attach-in-conversation` and `02-attach-on-start`).
- Word and Excel (pending row 256, issue #411), dropping or pasting a file (pending row 258).
- Keeping the queue across a reload: a reload drops the waiting messages, as today.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets (nothing new is logged by this ticket).
- Nothing committed; the report lists the files touched.
