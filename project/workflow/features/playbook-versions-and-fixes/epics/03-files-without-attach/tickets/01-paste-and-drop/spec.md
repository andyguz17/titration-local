# Ticket 01 · Paste and drop

Feature: `playbook-versions-and-fixes` · Epic: `03-files-without-attach` · Size: M · Depends on: none

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/playbook-versions-and-fixes/brief.md` (decisions 12 and 13, "What was found": Composer)
- `AGENTS.md` (rules 2, 9, 10, 13, 20), `.agents/skills/ui/SKILL.md`
- `docs/design/modules/01-conversation/brief.md` (documents: the walkthrough points of C5 and C9 to C20, and C22 and C23 once `01-design/01-fold-boards` is in) and the boards `docs/design/mockups/conversation-first/project/Attach-Drop.dc.html`, `Attach-Paste.dc.html` (before that ticket: `Drop-Column.dc.html` and `Paste-Image.dc.html` in the proposal folder of the feature)
- `packages/ui/src/components/composer/composer.tsx` (`ComposerInput`, `ComposerAttach`), `composer.test.tsx`, `composer.stories.tsx`; `packages/ui/src/components/start-composer/` (the three files); `packages/ui/src/components/split/split.tsx` (`SplitConversation`, the conversation column); `packages/ui/src/components/document-chip/document-media.ts` (accepted kinds)
- `apps/web/src/pages/conversation/ConversationComposer.tsx` (the conversation and the studio use it), `StartAsk.tsx`, `StartPage.tsx`, `ConversationPage.tsx`, `ComposerAttachments.tsx`
- `apps/web/src/stores/documents.ts` (`attach`: the checks, the limits, the refusal lines)

## Requirement

Today a file reaches a message only through the Attach button. When the ticket is done:

**Drop.**

1. Files dropped anywhere on the conversation column (the thread and the composer, not only the box) are attached to the composer of that conversation. On Start, files dropped anywhere on the page are attached to the composer of Start.
2. A drop hands its files to the same `attach` the Attach button calls, in the order dropped. So the accepted kinds, the 32 MB and 600 page limits, the 10 documents of a message, the uploading chip, Try again and the refusal lines are the same, with no second copy of any rule.
3. While files are dragged over the column (or over Start), it shows one plain message, as `Attach-Drop` draws it: "Drop files here" and under it "to add them to this conversation", inside a dashed outline over the column. It goes away when the drag leaves, ends or drops. It does not flicker while the pointer moves over the children of the column.
4. A drag that carries no files (selected text, a link) shows nothing and is left to the browser.
5. A drop of files on the column or on Start never opens the file in the browser or leaves the page: the browser's own handling is cancelled there.
6. While the composer is disabled, a drop attaches nothing and shows no message.

**Paste.**

7. Pasting in the composer's box with an image on the clipboard attaches the image through the same `attach`, named `Pasted image HH.mm.png`: hours and minutes of the moment of the paste in the person's local time, 24 hours, two digits each (`Pasted image 09.05.png`). An image of another kind keeps its own extension. The text of the box does not change.
8. Pasting text is unchanged. A clipboard that carries text and an image (a copied table cell, a copied paragraph of a document) pastes the text and attaches nothing.

**Where.** The composer of a conversation (the studio included) and the composer of Start. The drop target and the paste handling live in `@helios/ui` (`composer`, `start-composer`, and the conversation column where the message is drawn), with the web hosts passing the same handler they pass to Attach.

## Acceptance

1. Given a conversation, when a text file is dropped on the thread, then its chip shows in the composer and the drop event was cancelled.
2. Given a conversation, when files are dragged over the thread, then "Drop files here" and "to add them to this conversation" show; after the drag leaves or drops they are gone.
3. Given a conversation, when a `.zip` is dropped with a text file, then the text file is a chip and the line "<name> was not attached. Attach takes a PDF, an image or text." shows for the other.
4. Given a drag with no files, when it moves over the thread, then no message shows.
5. Given Start, when a file is dropped on the page, then its chip shows in the composer of Start.
6. Given an image on the clipboard, when it is pasted in the box at 14:32 local time, then a chip named `Pasted image 14.32.png` shows and the draft is unchanged.
7. Given only text on the clipboard, when it is pasted, then the paste is not cancelled and no chip appears.
8. Given a conversation making a playbook, when a file is dropped on the thread, then its chip shows.

## Constraints

- Copy exactly: `Drop files here`, `to add them to this conversation`, `Pasted image HH.mm.png`. No modal, no card, no new button. Tokens only for the outline and its tint.
- The message is announced to assistive technology once, and the Attach button stays the keyboard way: nothing here is reachable only with a pointer.
- A story for the dragged-over state in `packages/ui` and tests there for the drop, the drag with no files, the paste of an image, the paste of text and the name of a pasted image (the clock is passed in or faked; no wall-clock bound).
- File names are not logged.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The Library's ask composer (it has no Attach).
- Dropping on the artifact at the right, on the menu or on any other page; dropping folders.
- Any change to the services, the accepted kinds, the limits or the refusal lines.
- Zoom, search and download in the document panel (pending row 258).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check` and `test`, `pnpm --filter @titration/web check` and `test` are green; `pnpm --filter @helios/ui build` is run so the web serves the new components.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
