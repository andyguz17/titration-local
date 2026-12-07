# Ticket 02 · The composers with documents

Feature: `conversation-documents` · Epic: `01-ui-parts` · Size: M · Depends on: `01-ui-parts/01-document-chip`

## Read first

- `docs/modules/01-conversation/conversation-documents/brief.md` ("Scope", "Behaviour", "States", "Components from `@helios/ui`")
- `/home/andres/Helios/titration/.claude/workflow/features/conversation-documents/brief.md` (decisions 1, 4, 5, 7) and `/home/andres/Helios/titration/.claude/workflow/features/conversation-documents/epics/01-ui-parts/epic.md` (S2, "Notes for the tickets": the library conventions and `02-composer-documents`)
- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md` ("Rules fixed by the design", "Procedure for a UI change", "Component library", "Checks")
- `packages/ui/README.md` ("Assistant parts", "Work on it")
- `docs/decisions/0012-helios-ui-component-library.md` (inferred states)
- `docs/design/modules/01-conversation/brief.md`, "Walkthrough and why" point 5 with its paragraphs "Several documents" and "When attaching does not go straight through", and "Patterns fixed here" (the composer)
- Artboards in `docs/design/mockups/conversation-first/project/`: `Attach.dc.html` (C5), `Attach-Several.dc.html` (C11), `Attach-Uploading.dc.html` (C12), `Attach-Refused.dc.html` (C13), `Attach-Failed.dc.html` (C14), `Attach-Start.dc.html` (C20)
- CSS reference `docs/design/mockups/conversation-first/project/conversation-first.css`: `.cv-composer__files`, `.cv-composer__why` with its `p` and `strong` rules, `.cv-composer__data`, `.cv-send[disabled]`, `.cv-fine`, `.cv-fine--start` (where a class is defined more than once the last rule counts)
- `packages/ui/src/components/composer/` (`composer.tsx`, `composer.stories.tsx`, `composer.test.tsx`, `composer.fixture.tsx`): `Composer`, `ComposerBox`, `ComposerInput`, `ComposerTools`, `ComposerTool`, `ComposerSubmit`
- `packages/ui/src/components/start-composer/` (`start-composer.tsx`, `start-composer.stories.tsx`, `start-composer.test.tsx`): `StartComposer`, with `note`, `attachDisabled` and `sendDisabled` today
- `packages/ui/src/components/document-chip/` (ticket 01: `DocumentChip`, `documentChipDetail`, `DOCUMENT_ACCEPT`), `packages/ui/src/index.ts`
- The consumers to keep working (rule 2): `apps/web/src/pages/conversation/ConversationComposer.tsx`, `apps/web/src/pages/conversation/StartAsk.tsx`

## Requirement

Both composers of `@helios/ui` can hold documents, say why a file was refused and open the file picker.

`Composer` gains these parts, in `packages/ui/src/components/composer/composer.tsx`:

- `ComposerDocuments`: the row of chips. It sits inside the box, above the input; chips wrap onto more rows.
- `ComposerRefusals` with `ComposerRefusal`: the lines of refused files, inside the box above the input. `ComposerRefusals` is one `role="status"` region; each `ComposerRefusal` is one line that shows the name of the file in bold and then the caller's text that says why ("was not attached. Attach takes a PDF, an image or text.").
- `ComposerAttach`: the Attach tool. Pressing it opens the file picker, which takes several files and accepts the media types and extensions of `DOCUMENT_ACCEPT`. The chosen files reach the caller as a list of `File`, through `onAttach`; the picker is reset so the same file can be chosen again. The component keeps no list and refuses nothing: every chosen file is handed over.
- `ComposerNote`: the quiet note in the tools row, between Attach and Send ("PDF, image or text").
- `ComposerFootnote`: the small centred line under a composer. Its text is the caller's: "The document stays in this conversation. It is not added to your data." for one document and "Documents stay in this conversation. They are not added to your data." for several.

`ComposerSubmit` can already be disabled: that is how Send waits while a document is uploading or failed. Nothing changes in it.

`StartComposer` gains the same two places above the draft (one for the chips, one for the lines of refused files) and `onAttach`, which makes its Attach tool open the same file picker with the same rules. It keeps `note`, `attachDisabled` and `sendDisabled`; with `attachDisabled` the picker cannot be opened. `ComposerFootnote` goes under it as under `Composer`.

A composer with no documents and no refused files looks and behaves exactly as today.

## Acceptance

1. `ComposerDocuments`, `ComposerRefusals`, `ComposerRefusal`, `ComposerAttach`, `ComposerNote` and `ComposerFootnote` are exported from `@helios/ui`.
2. Storybook has, under "Assistant/Composer", these stories, each with Attach, the note "PDF, image or text" and Send:
   - `WithDocument`: one removable chip "Discharge policy 2026.pdf" / "PDF · 12 pages" above the draft "Does our rate of tests pending at discharge meet the target in this policy?", and under the composer "The document stays in this conversation. It is not added to your data."
   - `WithDocuments`: three removable chips, "Committee minutes, September.pdf" / "PDF · 6 pages", "Ward board.png" / "Image · 1.2 MB", "Action list.txt" / "Text · 4 KB", above the draft "Did the committee agree on who follows up?", and under the composer "Documents stay in this conversation. They are not added to your data."
   - `DocumentUploading`: the chip in its uploading state and Send disabled
   - `RefusedFiles`: no chip and, above the input, the two lines "Budget 2026.xlsx was not attached. Attach takes a PDF, an image or text." and "Ward scans.pdf was not attached. A document can be up to 32 MB.", each name in bold
   - `DocumentFailed`: the chip in its failed state and Send disabled
3. Storybook has, under "Assistant/StartComposer", the story `WithDocument`: one removable chip "Discharge policy 2026.pdf" / "PDF · 12 pages" above the draft, the buttons "Attach" and "2 playbooks", the note "PDF, image or text", Send, and under the composer "The document stays in this conversation. It is not added to your data."
4. Choosing files in the picker of `ComposerAttach` calls `onAttach` once with those files, and the same file can be chosen again right after. A unit test named `Composer > hands the chosen files to Attach and lets the same file be chosen again` covers it.
5. The picker takes several files and accepts exactly the exported media types and extensions. A unit test named `Composer > opens a file picker for several files of the accepted kinds` covers it.
6. The refused files are one status region with one line per file. A unit test named `Composer > announces each refused file in one status region` covers it.
7. `StartComposer` with `onAttach` hands the chosen files over in the same way, and with `attachDisabled` Attach cannot be pressed. A unit test named `StartComposer > hands the chosen files to Attach unless Attach is disabled` covers it.
8. The existing tests of `Composer` and `StartComposer` still pass, the cases `StartComposer > sends the draft on Enter and from Send and never a blank one`, `StartComposer > disables Send when the host says so` and `StartComposer > lets a menu of the host take Enter` among them.
9. All the stories render in light and dark with the theme's colours; no file under `packages/ui/src/components/composer/` or `packages/ui/src/components/start-composer/` contains a hex colour.
10. `packages/ui/README.md` ("Assistant parts") and the component table of `.agents/skills/ui/SKILL.md` name `ComposerDocuments` and `ComposerAttach`.
11. `pnpm --filter @helios/ui check`, `pnpm --filter @helios/ui test` and `pnpm --filter @helios/ui build` exit 0.

## Constraints

- The chips are `DocumentChip` of ticket 01 and the accepted kinds are its exported constants; nothing is repeated here.
- One file picker behaviour, written once and used by both composers. The picker's input is not a tab stop of its own: the Attach button is the control, reachable with the keyboard and named "Attach".
- The library hands files over and stops there. No upload, no size or kind check, no list of documents kept in the component.
- Copy is literal from the artboards, as quoted above. The reasons of a refused file and the line under the composer are the caller's text; the component words nothing. Sentence case. Rule 9: never "chat"; it is the Assistant and a Conversation.
- Colours only from the theme contract; no hex. The refusal lines are body text with the name in the strong text colour (`.cv-composer__why`), not the destructive colour.
- `Composer` and `StartComposer` keep working unchanged for their consumers in `apps/web` (rule 2: list in the report what was checked). The existing props and parts keep their names.
- Rule 10: every story of this ticket is drawn (C5, C11, C12, C13, C14, C20). A state added beyond them is tagged `inferred` (ADR 0012).
- Rule 20: the tests guard the picker's rules and the status region, not markup or copy.
- No design-system `preview.html` draws these states, so no new fidelity fixture is required; `composer.fixture.tsx` keeps passing as it is. Say so in the report.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- `DocumentChip` itself and the accepted kinds (`01-ui-parts/01-document-chip`).
- Uploading, refusing a file (kind, 32 MB, 600 pages, ten documents), retrying, deleting a document, when the note and the line under the composer show: the web's (`03-attach-and-send`). Any change in `apps/web`.
- Dropping or pasting a file (pending row 258).
- The playbooks button of Start (`conversation-playbook-questions`).
- The chips above a message in the thread and in the queue (`03-attach-and-send/03-documents-in-thread`).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check`, `pnpm --filter @helios/ui test` and `pnpm --filter @helios/ui build` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched, what was checked in `apps/web`, and says that no new fidelity fixture applies.
