# Ticket 01 · The document chip

Feature: `conversation-documents` · Epic: `01-ui-parts` · Size: M · Depends on: none

## Read first

- `docs/modules/01-conversation/conversation-documents/brief.md` ("Scope", "Behaviour", "States", "Components from `@helios/ui`")
- `/home/andres/Helios/titration/.claude/workflow/features/conversation-documents/brief.md` (decisions 1, 4, 5) and `/home/andres/Helios/titration/.claude/workflow/features/conversation-documents/epics/01-ui-parts/epic.md` (S1, "Notes for the tickets": the library conventions and `01-document-chip`)
- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md` ("Rules fixed by the design", "Procedure for a UI change", "Component library", "Checks")
- `packages/ui/README.md` ("Assistant parts", "Work on it")
- `docs/decisions/0012-helios-ui-component-library.md` (inferred states)
- `docs/design/modules/01-conversation/brief.md`, "Walkthrough and why" point 5 with its paragraphs "Several documents" and "When attaching does not go straight through", and point 6, paragraph "One thing on the right at a time"
- Artboards in `docs/design/mockups/conversation-first/project/`: `Attach.dc.html` (C5, the removable chip), `Attach-Answer.dc.html` (C6, the chip above a message, no remove control), `Attach-Several.dc.html` (C11, the three kinds), `Attach-Uploading.dc.html` (C12), `Attach-Failed.dc.html` (C14), `Attach-Open.dc.html` and `Attach-Cited.dc.html` (`.cv-filechip--on`, the open one), `Document-Image.dc.html` (C16), `Document-Text.dc.html` (C17)
- CSS reference `docs/design/mockups/conversation-first/project/conversation-first.css`: `.cv-filechip`, `.cv-filechip > .icon`, `.cv-filechip strong`, `.cv-filechip small`, `.cv-filechip small a`, `.cv-filechip button`, `.cv-filechip--on`, `.cv-spin` with its `prefers-reduced-motion` block
- `packages/ui/src/components/attach/` (`attach.tsx`, `attach.stories.tsx`, `attach.test.tsx`): the control of the earlier design; it holds the accepted media types, the accepted extensions, the 32 MB limit and `formatFileSize`
- `packages/ui/src/components/context-chip/context-chip.tsx` and `packages/ui/src/components/spinner/spinner.tsx` (how a chip and a spinner are built here; how motion stops under reduced motion), `packages/ui/src/icons/` (`FileIcon`, `FileTextIcon` and the set's procedure), `packages/ui/src/index.ts`

## Requirement

`@helios/ui` gains the chip of a document, `DocumentChip`, in `packages/ui/src/components/document-chip/`. It is the one drawing of a document attached to a message, in the composer and in the thread.

The chip shows an icon by kind (`pdf`, `image`, `text`), the name of the document in bold and one second line under it. The consumer gives: the name, the kind, the second line already worded, the state (`ready`, `uploading`, `failed`), whether the document is the one open on the right, and three optional callbacks: remove, try again and open.

- Ready: the second line is the one given, for example "PDF · 12 pages".
- Uploading: a spinner named "Uploading" takes the place of the icon and the second line reads "Uploading…" (one ellipsis character). The spinner is still under `prefers-reduced-motion: reduce`.
- Failed: the second line reads "Did not upload · Try again", where "Try again" is a control that calls the try-again callback.
- Open: the chip carries the accent border and its soft ring (`.cv-filechip--on`).
- The root element of the chip carries `data-slot="document-chip"`, and `data-open` when it is the open one; a chip that is not open has no `data-open`.
- With a remove callback the chip has a control named "Remove <name>" ("Remove Discharge policy 2026.pdf"). Without one there is no remove control: that is the chip of the thread.
- With an open callback the whole chip is a button that opens the document. The remove control and Try again stay separate controls inside it; pressing either never opens the document.

A helper, `documentChipDetail`, words the second line from the kind, the number of pages and the size in bytes:

- a PDF: "PDF · 12 pages"; "PDF · 1 page" for one page; "PDF" alone when the number of pages is unknown
- an image: "Image · 1.2 MB"
- text: "Text · 4 KB"

Sizes are worded by `formatFileSize`, unchanged in wording.

The library also says what a document is, so the web does not repeat it. Exported from the `document-chip` folder:

- `documentKind(mediaType)`: `application/pdf` is `pdf`; `image/png`, `image/jpeg`, `image/gif`, `image/webp` are `image`; `text/plain`, `text/markdown`, `text/csv` are `text`; anything else is no kind (`null`)
- `DOCUMENT_MEDIA_TYPES` (those eight media types), `DOCUMENT_EXTENSIONS` (`.pdf`, `.png`, `.jpg`, `.jpeg`, `.gif`, `.webp`, `.txt`, `.md`, `.markdown`, `.csv`), `DOCUMENT_ACCEPT` (both lists joined for the `accept` of a file picker) and `DOCUMENT_MAX_BYTES` (32 MB)
- `formatFileSize`, and the type `DocumentKind`

These are moved out of `attach`, not copied.

The earlier control `Attach` (`Attach`, `AttachRow`, `AttachItem`, `AttachError`, `AttachEntry`, `rejectionReason`, `ATTACH_DEFAULT_LABEL`, `ATTACH_MAX_BYTES`, `ATTACH_REJECT_TYPE`, `ATTACH_REJECT_SIZE`) had no consumer outside `packages/ui/src/components/attach/` when this ticket was written (`apps/mvp` has its own). Check again across the whole repository (rule 2). With none, remove the folder `packages/ui/src/components/attach/` with its stories and tests, its export line in `packages/ui/src/index.ts`, its sentence in `packages/ui/README.md` and any mention in the component table of `.agents/skills/ui/SKILL.md`. If a consumer exists, leave `Attach` in place, make it read the moved constants, and say so in the report.

## Acceptance

1. `DocumentChip`, `documentChipDetail`, `documentKind`, `DOCUMENT_MEDIA_TYPES`, `DOCUMENT_EXTENSIONS`, `DOCUMENT_ACCEPT`, `DOCUMENT_MAX_BYTES` and `formatFileSize` are exported from `@helios/ui`.
2. Storybook has, under the title "Assistant/DocumentChip", the stories `Pdf` ("Discharge policy 2026.pdf", "PDF · 12 pages"), `Image` ("Ward board.png", "Image · 1.2 MB"), `Text` ("Action list.txt", "Text · 4 KB"), `Removable` (a control named "Remove Discharge policy 2026.pdf"; pressing it reports in the Actions panel), `Uploading` (the spinner and "Uploading…", with the remove control), `Failed` ("Did not upload · Try again", with the remove control; Try again reports in the Actions panel), `Open` (the accent border; pressing the chip reports in the Actions panel) and `PagesUnknown` ("PDF" alone), the last one tagged `inferred`. They render in light and dark with the theme's colours.
3. The second line is worded as the requirement says, "PDF · 1 page" and "PDF" alone included. A unit test named `DocumentChip > words the second line for a PDF, an image and text` covers it.
4. Each of the eight accepted media types gives its kind and any other gives none. A unit test named `DocumentChip > maps each accepted media type to its kind` covers it.
5. A chip with no remove callback has no remove control; with one, the control is named "Remove <name>" and calls back once. A unit test named `DocumentChip > has a remove control named after the document only when it can be removed` covers it.
6. Try again exists only in the failed state and calls back once. A unit test named `DocumentChip > offers Try again only when the upload failed` covers it.
7. With an open callback, pressing the chip (pointer, Enter or Space) opens; pressing Remove or Try again does not. A unit test named `DocumentChip > opens from the chip and never from Remove or Try again` covers it.
8. The spinner does not turn under reduced motion. A unit test named `DocumentChip > keeps the spinner still under reduced motion` covers it.
9. No file under `packages/ui/src/components/document-chip/` contains a hex colour.
10. `packages/ui/README.md` ("Assistant parts") and the component table of `.agents/skills/ui/SKILL.md` name `DocumentChip`. With no consumer left, `packages/ui/src/components/attach/` does not exist and neither file names `AttachRow` or `AttachItem`.
11. The root element of the chip carries `data-slot="document-chip"`, with `data-open` only when it is the open one. A unit test named `DocumentChip > marks its root with the slot and with data-open only when open` covers it.
12. `pnpm --filter @helios/ui check`, `pnpm --filter @helios/ui test` and `pnpm --filter @helios/ui build` exit 0.

## Constraints

- Library conventions: `document-chip.tsx`, `document-chip.stories.tsx`, `document-chip.test.tsx` in the folder; `data-slot` on the parts as the other components have; export from `packages/ui/src/index.ts`.
- Copy is literal from the artboards: "Uploading…", "Did not upload · Try again", "Remove <name>", the middle dot with a space on each side. Sentence case. Rule 9: never "chat"; it is the Assistant and a Conversation.
- Colours only from the theme contract: the icon in the accent text colour, the open border in the accent with its soft ring. No hex, no new colour token.
- Icons come from `@helios/ui/icons`. An icon the artboards draw and the set lacks is added through the set's own procedure (`pnpm --filter @helios/ui icons`), not drawn inline.
- Every control is reachable with the keyboard and shows the focus ring of the tokens. A chip that opens a document is one button; the controls inside it are not nested inside that button in the accessibility tree in a way that makes them unreachable.
- A long name is cut with an ellipsis inside the chip; the chip never grows past its container (`max-width: 100%` of `.cv-filechip`).
- Rule 10: only what the artboards draw. `PagesUnknown` is not drawn and is tagged `inferred` (ADR 0012); every other story is drawn.
- Rule 20: the tests guard the rules above (wording, kinds, which control does what, reduced motion), not markup.
- No design-system `preview.html` exists for this part, so no fidelity fixture is required; say so in the report.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The row of chips inside a composer, the lines of refused files and a working Attach (`01-ui-parts/02-composer-documents`).
- Uploading, refusing a file, retrying an upload, deleting a document: the web's (`03-attach-and-send`). The chip only reports the press.
- The limits of 600 pages and ten documents, and the sentences of a refused file: the web's.
- The chips above a message in the thread and on a waiting message (`03-attach-and-send/03-documents-in-thread`). Any change in `apps/web` or `apps/mvp`.
- What opens when a chip is pressed (`04-document-on-the-right`).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check`, `pnpm --filter @helios/ui test` and `pnpm --filter @helios/ui build` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched, what was checked for consumers of `Attach`, and says that no fidelity fixture applies.
