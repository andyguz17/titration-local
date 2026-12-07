# Ticket 02 · Attach on Start

Feature: `conversation-documents` · Epic: `03-attach-and-send` · Size: M · Depends on: `03-attach-and-send/01-attach-in-conversation`

## Read first

- `docs/modules/01-conversation/conversation-documents/brief.md` ("Scope", "Behaviour", scenarios S1 and S3)
- `/home/andres/Helios/titration/.claude/workflow/features/conversation-documents/brief.md` ("Contracts fixed by this analysis": Assistant service, Web; "Decisions from the briefing" 7) and `/home/andres/Helios/titration/.claude/workflow/features/conversation-documents/epics/03-attach-and-send/epic.md` (scenario S4; "Notes for the tickets", `01-attach-in-conversation` and `02-attach-on-start`)
- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md` ("Rules fixed by the design", "Component library", "Composition", "Checks")
- `apps/web/README.md` ("Layers", "Rules", "Stores", "Conversation pages")
- `docs/design/modules/01-conversation/brief.md` ("Walkthrough and why" point 5 with its paragraphs; "Patterns fixed here": the composer)
- Artboards in `docs/design/mockups/conversation-first/project/`: `Attach-Start.dc.html` (C20), and for the states it shares with a conversation `Attach-Several.dc.html` (C11), `Attach-Uploading.dc.html` (C12), `Attach-Refused.dc.html` (C13), `Attach-Failed.dc.html` (C14)
- `packages/ui/src/components/start-composer/start-composer.tsx` with what `01-ui-parts/02-composer-documents` added (`ComposerDocuments` for the row of chips, `ComposerRefusals` with `ComposerRefusal` for the lines of refused files, `onAttach`, `note`, `ComposerFootnote` for the line under the composer), and `DocumentChip` with `documentChipDetail`
- `apps/web/src/pages/conversation/StartAsk.tsx`, `StartPage.tsx`, `useDataDateNote.ts`
- `apps/web/src/shell/useStartConversation.ts`, `apps/web/src/shell/startToConversation.ts`, `apps/web/src/stores/assistant.ts` (`startConversation`, `ask`)
- What ticket `01-attach-in-conversation` built: `apps/web/src/stores/documents.ts` (the Start set and the set of a conversation), `apps/web/src/services/documents/index.ts`, `apps/web/src/pages/conversation/ConversationComposer.tsx`
- `apps/web/src/shell/StartPage.test.tsx`

## Requirement

Attach works on Start exactly as in a conversation, as `Attach-Start` draws it. `StartAsk` uses the place of ticket 01 with the Start set, and every rule of ticket 01 holds unchanged: the order of the refusals and their four lines ("<name> was not attached. Attach takes a PDF, an image or text.", "<name> was not attached. A document can be up to 32 MB.", "<name> was not attached. A PDF can be up to 600 pages.", "<name> was not attached. A message takes up to 10 documents."), the chip reading "Uploading…" with its remove control cancelling the upload, "Did not upload · Try again", the remove control deleting the document, and Send disabled while a document is uploading or failed, and without text. No rule is written a second time for Start.

The note. The quiet note of the Start composer shows the data date when nothing is attached, as today, and "PDF, image or text" when something is.

The line. While something is attached the line shows under the composer: "The document stays in this conversation. It is not added to your data." for one document, "Documents stay in this conversation. They are not added to your data." for more than one. With nothing attached there is no line.

The first message. `startConversation` and `useStartConversation` take the ready documents with their details, as `ask` does since ticket 01 (only the ids go to the service), and the first turn of the new conversation carries them, also when the conversation could not be created and the question is kept in a conversation not created yet. Sending clears the Start set and its refusal lines. The move from Start to the conversation (the composer travelling down) is unchanged. A starter tile sends its sentence as today, without documents.

Leaving. Leaving Start without sending deletes its unsent documents, the way ticket 01 deletes those of a conversation. Nothing opens on the right on Start.

`apps/web/README.md` ("Conversation pages": Start) says that Attach works on Start, what the note reads, and that leaving deletes what was not sent.

## Acceptance

1. On Start, Attach in the composer is enabled. Choosing `discharge-policy-2026.pdf` and `ward-board.png` shows two chips in the composer: "discharge-policy-2026.pdf" with "PDF · 12 pages" and "ward-board.png" with a second line starting with "Image · ", each with its control "Remove <name>".
2. With nothing attached the note of the composer is the data date ("Data as of …") or empty, as before this ticket; with something attached it reads "PDF, image or text" and shows no data date. A unit test named `Start > shows what Attach accepts in place of the data date while a document is attached` covers it.
3. With one document attached the line under the composer reads "The document stays in this conversation. It is not added to your data."; with two, "Documents stay in this conversation. They are not added to your data."; with none there is no line (`Start > shows the line under the composer while a document is attached`).
4. Choosing `budget.xlsx` on Start shows no chip and the line "budget.xlsx was not attached. Attach takes a PDF, an image or text."; attaching an accepted file next removes it.
5. Send is disabled on Start while a document is uploading or failed, and without text (`Start > holds Send on Start while a document is uploading or failed`).
6. Sending a typed message with documents attached changes the address to `/conversations/<id>`, and the first turn of that conversation carries those documents (`Start > sends the first message with its documents`).
7. Removing a chip on Start deletes the document (`DELETE /api/titration/documents/<id>` answers 204); leaving Start with a document attached and not sent deletes it and it is then 404 in the Titration service (`Start > deletes the unsent documents when the person leaves Start`).
8. Coming back to Start after leaving shows the composer with no chip and the note as with nothing attached.
9. Nothing opens on the right on Start, and the address stays `/` while documents are attached.
10. The existing tests of the move from Start to the conversation still pass; `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` exit 0.

The named tests live in `apps/web/src/shell/StartPage.test.tsx`.

## Constraints

- Pages are library parts plus store reads (`.agents/skills/ui/SKILL.md`): `StartComposer` with the parts of epic 01; no hand-written interactive element, no hex colour. The two greps of the skill's "Checks" return nothing for the files this ticket touches.
- One set of rules: Start reuses what ticket 01 built; a rule changed here is changed for both composers. The limits are the decided ones and nothing else: 32 MB, 600 pages, ten documents.
- Copy is exactly as quoted above (rule 10). Vocabulary (rule 9): the Assistant, a conversation, a document; never "chat". The playbooks button stays as it is ("No playbooks", disabled).
- The data date is never invented: the note with nothing attached is exactly what `useDataDateNote` gives today.
- The web calls the Titration service through `/api/titration` and never calls HFS. Layer rules of `apps/web/README.md` hold (`apps/web/src/shell/boundary.test.ts`): only `shell/` imports `react-router`.
- No change to the Titration service or the Assistant service. The web logs nothing about documents.
- Rule 2: list in the report every caller and test of `startConversation` and `useStartConversation` that was checked (the starter tiles of `WaysToStart.tsx` among them). Rule 20: the test that asserts Attach is drawn disabled on Start is changed here, not kept.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The chips above the message in the thread and "Read the document" in the progress line (ticket `03-documents-in-thread`).
- Opening a document on the right (epic `04-document-on-the-right`); it never opens on Start.
- Links to a page and the highlighted passage (epic `05-cited-passage`).
- Word and Excel (pending row 256, issue #411), dropping or pasting a file (pending row 258).
- The playbooks button and the questions of installed playbooks that `Attach-Start` draws (`conversation-playbook-questions`).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets (nothing new is logged by this ticket).
- Nothing committed; the report lists the files touched.
