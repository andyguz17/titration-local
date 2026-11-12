# Ticket 02 · Writing a section in Visual, saved as the person writes

Feature: `report-workbook` · Epic: `04-editor-visual` · Size: L · Depends on: `04-editor-visual/01-report-frame`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/report-workbook/brief.md` (Decisions, API contract)
- `docs/modules/03-report/report-workbook/brief.md` (where it disagrees with the feature brief, the feature brief wins)
- `AGENTS.md` (rules 1, 2, 9, 10, 13)
- `.agents/skills/ui/SKILL.md`
- `docs/decisions/` ADR 0012, 0013, 0015
- `docs/design/modules/03-report/brief.md` v3 (walkthrough, States, Decision log)
- `apps/web/README.md`
- `docs/design/mockups/report/`: `Editor.dc.html`
- `docs/design/modules/03-report/brief.md` walkthrough point 5, pattern 3 (Visual | Source)
- `packages/ui/src/components/`: `toolbar`, `rich-text` (`rich-text.tsx`, `markdown-blocks.ts`), `document-view`; `packages/ui/README.md`
- `apps/web/src/stores/reports.ts`

## Requirement

The Visual view of a section is a writing surface, not the code editor: the person writes prose with paragraphs, headings, bold, italic, bulleted and numbered lists and links, and what is stored is the section's Markdown source. The toolbar reads Paragraph (paragraph, heading), B, I, bulleted list, numbered list, link, then "Insert" with Number, Table, Figure (wired by ticket 03) and Key numbers disabled with "Later". The surface is a component of `@helios/ui` (a rich text writing surface the library does not have yet; build it there with its story and tests, on the library's tokens) and the page mounts it. The text saves itself through Update section text 800 ms after the last change and when the section loses focus; the section head says "Saving…" and then "Saved". A save that fails keeps the text on screen and says "Could not save" with Retry; leaving the section or the view with unsaved text keeps it in the store and saves it. Under the text the hint line reads "Numbers are never typed: type = or use Insert, and pick one from the run."

## Acceptance

Observable statements; the validator checks them from the outside, once the whole feature is implemented.

1. Text written in a section is there after a reload, with its bold, heading and list as written.
2. The stored `source` of the section is Markdown: a heading written with the toolbar is stored as a `#`-style heading, bold as `**…**`, a list as list lines.
3. The section row stops saying "Empty" once it has text and says it again when the text is removed.
4. While the service does not answer, the text stays, "Could not save" and Retry show; Retry saves once the service answers.
5. Changing to Document and back within 800 ms of typing loses nothing.
6. Key numbers is disabled with "Later". The surface works in dark.

## Constraints

- The feature brief (Decisions, API contract) binds: nothing is seeded; no report, analysis or run is inserted by a migration, a fixture loaded at start or sample code.
- Vocabulary (AGENTS.md rule 9): Assistant, Conversation, Plan, Organization, data as of; never chat, tenant, import or sync.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.
- A control of a later feature is rendered in its place, disabled, with the word "Later" (a choice in a list reads "Later release"); it never opens anything.
- Build only what the artboards draw; an undrawn state is reported as BLOCKED, never decided in code. Artboard copy that would be untrue in the product is replaced by honest existing wording and named in the report.
- Reports actions go through `can()` in `apps/web/src/shell/permissions.ts` (add `reports.*` actions beside `analyses.*`).
- `@helios/ui/code` (the code editor) is not used for prose.
- If the surface needs a new dependency in `packages/ui`, name it and its licence in the report; prefer what the workspace already has.
- The Markdown written must round-trip: reading a stored source and saving it unchanged produces the same source.
- Tests: the component's tests in `packages/ui`, and `apps/web/src/pages/reports/SectionWriting.test.tsx` (autosave timing with fake timers, the failed save and Retry, unsaved text across views).

## Out of scope

- Tokens, tables and figures inside the text (ticket 03).
- The Source view (epic 05).
- Comments, selection Ask.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web` and `@helios/ui check` and `pnpm --filter @titration/web` and `@helios/ui test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- No hex colour, no hand-written interactive element where `@helios/ui` has one, no custom CSS in a page (ui skill checks).
- Nothing committed; the report lists the files touched.
