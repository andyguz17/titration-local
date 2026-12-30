# Ticket 01 · The place for text and the typed text

Feature: `report-studio-page` · Epic: `05-places-and-typing` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 11, 12, 13, 20)
- `.agents/skills/ui/SKILL.md` (procedure, the component table to keep current) and `packages/ui/README.md` (fixture, stories, tests, fidelity)
- `docs/decisions/0012-helios-ui-component-library.md`
- `/home/andres/Helios/titration/.claude/workflow/features/report-studio-page/brief.md` (decisions 2 and 3; settled by logic 2, 5, 6, 8, 16) and `docs/modules/03-report/report-studio-page/brief.md` (Behaviour, S2, S3, Acceptance)
- Boards: `docs/design/mockups/conversation-first/project/Report-Parts.dc.html` and `Report-Text.dc.html`; pictures `docs/modules/03-report/report-studio-page/reference/Report-Parts.png`, `Report-Text.png`; the decided option `/home/andres/Helios/titration/.claude/workflow/features/report-studio-page/proposal/Text-A-Typed.png`
- Styles: `docs/design/mockups/conversation-first/project/conversation-first.css`, the rules `.px-slot`, `.px-slot .icon`, `.px-typed`, `.px-typed p:last-of-type`, `.px-typed__by`
- What exists and is extended: `packages/ui/src/components/document-view/document-report.tsx` (`DocumentPaper`, `DocumentToWrite`, the page's text sizes) with its `document-report.fixture.tsx`, `document-report.stories.tsx`, `document-report.test.tsx`; `packages/ui/src/components/rich-text/` and `rich-text-writer/` (how text of a page is drawn and edited today); `packages/ui/src/icons/` (`PencilIcon`)

## Requirement

Two parts of the page of paper in `@helios/ui`, each with a fixture, stories and tests, listed in the component table of `.agents/skills/ui/SKILL.md`.

1. A place for text. One full-width line with a 1 px dashed border, a pen icon at the left and a muted sentence the caller gives; the pointer over it is the text cursor. It is reachable with the keyboard and named by its sentence. The marked slot "still to be written" of the page (`DocumentToWrite`) becomes this part: the page has one such part, not two.
2. A typed text. Paragraphs of the page inside a 1 px accent border with small corners, and the tag `Typed by you` at the top right, sitting on the border (the tag's background hides the border behind it). The last paragraph has no margin under it.
3. Both become an editing field in place. Pressing the part, or focusing it and pressing Enter, puts a field for plain paragraphs exactly where the part is, focused, holding the text the part showed (empty for a place). While the field is open the place's sentence shows as the field's hint, never as text. Leaving the field (focus going anywhere outside it) hands the caller the text as it stands, once, and the part shows again. The part does not decide whether that is a change: the caller does.
4. The same field serves a text with no border and no tag (the Assistant's text as the page draws it): that text is opened the same way and hands its text on leaving.
5. Off. With the part off (the caller says so), a place and a text show as they read but do not open: pressing does nothing, the pointer is the default one, and the place is not in the keyboard order.
6. Light and dark from the theme; colours and sizes only through the theme contract.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given the place for text in its story, then it is one full-width line with a dashed border, a pen icon and the muted sentence it was given, and its cursor is the text cursor.
2. Given the typed text in its story, then its paragraphs sit inside a 1 px accent border and the tag reads exactly `Typed by you` at the top right, on the border.
3. Given a place is pressed (or focused and Enter pressed), then an editing field is in its place, focused and empty, with the sentence as its hint; given text is typed and focus leaves, then the caller is handed that text exactly once.
4. Given a typed text is pressed, then the field holds its text; leaving without typing hands the same text back.
5. Given the part is off, then pressing a place or a text opens no field.
6. The folder of each part holds a `*.fixture.tsx`, a `*.stories.tsx` and a `*.test.tsx`; the stories show: the place, the place open for typing, the typed text, the typed text open, a text with no tag open, and the off form; states no board draws are tagged `inferred`.
7. `.agents/skills/ui/SKILL.md` lists both parts in its component table.
8. `pnpm --filter @helios/ui check`, `test`, `build` and `fidelity -- --all` are green; `pnpm --filter @titration/web check` and `test` stay green after the slot becomes the place.

## Constraints

- AGENTS.md rule 10: only what the boards and the feature brief's decisions draw. No toolbar, no formatting controls, no character count, no Save or Cancel button, no modal, no popover, no card. Typed text is plain paragraphs (settled by logic 2).
- Exact copy: the tag is `Typed by you`. The sentences of the places are not in `packages/ui`: they come from the report (written in one place on the server); stories use sample text of their own, kept in the story or fixture file, never in the component.
- AGENTS.md rule 9: Assistant, Conversation; never "chat".
- No mocked data, no example data and no compared magic strings in product code.
- A missing or wrong part is fixed in `packages/ui` with its fidelity check, never restyled in the app (skill `ui`).
- AGENTS.md rule 20: tests of `DocumentToWrite` that describe the earlier slot change or go in this ticket; no compatibility export stays behind.
- The part holds no report logic: no HTTP, no store, no knowledge of versions or of who wrote a text beyond showing the tag when asked.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Wiring to the report page, the version made on leaving, "Edited · <title>", the failure form: ticket `02-typing-in-the-page`.
- The outline and the bar of a block, also on a text: epic `06-block-under-pointer`.
- The 760 px page and the scroll: epic `04-studio-frame`.
- Formatting of typed text, more places for text, editing the title in place: pending rows 343 and 344.
- The + between blocks: `report-studio-add-part`.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` are green; `pnpm --filter @helios/ui build` and `pnpm --filter @helios/ui fidelity -- --all` are green; `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
