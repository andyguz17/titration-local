# Ticket 02 · The page of paper, the linked number, the slot and the Sources line

Feature: `report-artifact` · Epic: `04-page-pieces` · Size: M · Depends on: `01-design-to-repo/01-fold-proposal-boards`

## Read first

- `AGENTS.md` (rules 1, 9, 10, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/report-artifact/brief.md` (decisions 1, 6 and 7, the Givens on the analysis deleted) and `docs/modules/03-report/report-artifact/brief.md` ("Components from `@helios/ui`": the three gaps)
- `.agents/skills/ui/SKILL.md` (the steps, the component table to update), `packages/ui/README.md` ("Work on it", Fidelity, Rules), `docs/decisions/0012-helios-ui-component-library.md`
- Design: `docs/design/mockups/conversation-first/project/Report.dc.html` and `Report-Source-Deleted.dc.html` (until epic 01 lands they are in `/home/andres/Helios/titration/.claude/workflow/features/report-artifact/proposal/project/`); the board's classes `.cv-doc`, `.cv-doc__title`, `.cv-doc__by`, `.cv-val`, `.cv-doc__gone`, `.cv-doc__todo`, `.cv-doc__srcs` in `conversation-first.css`
- The code to extend: `packages/ui/src/components/document-view/` (`DocumentView`, `DocumentTitle`, `DocumentByline`, `DocumentSection`, `DocumentProse`, `DocumentSources`), `packages/ui/src/components/rich-text/` (`RichText`, `markdown-blocks.ts`, `rich-text.samples.ts`), `packages/ui/src/components/figure/`, and `markdown-source/` for how `{{ref}}` and `::figure` lines are already read in Markdown

## Requirement

`@helios/ui` draws the report's page by extending `DocumentView` and `RichText`; no parallel component is built.

1. **The page of paper.** A part inside `DocumentView`'s family (`DocumentPaper`) that is the page of the report inside the artifact panel: it uses the panel's width up to 920 px, centred, with the board's paper: a 1 px surface-border outline, the small radius, the content background, the surface shadow, the board's paddings (36 px top, 44 px sides, 40 px bottom) and the board's type: title 24 px on 30 px / 600 in the strong text colour, the "Prepared by" line 12 px on 16 px muted, section heads 15 px on 20 px / 600 with 26 px above and 8 px below, paragraphs 14 px on 23 px with 12 px below. It uses tokens only and is the same in light and dark.
2. **The linked number.** `DocumentNumber` renders a link (`a`) with a thin 1 px accent underline, tabular figures, the text of the number, and the title "From <analysis>, version N" (analysis name and number are props). It takes `href` or a `render` for a router link and opens the analysis on the version the report uses (the caller gives the address: in a conversation `/conversations/<this conversation>?analysis=<id>&version=<n>`, from `/library/reports/<id>` the analysis's Library address; epic 05). Its form for a deleted analysis is not a link: a muted `span` with the text `source deleted` (no title, no underline, no href).
3. **The section still to be written.** `DocumentToWrite` renders the text it is given in a dashed muted slot: 1 px dashed outline, the small radius, 10 px by 12 px padding, muted text 13 px.
4. **The Sources line at the end of the page.** `DocumentSourcesLine`: the word "Sources" as a label and, under it, the sentence it is given; two forms are drawn by the app's text, not by the part: "Every underlined number and the figure come from the analysis <name as a link>, version N · data as of <date>" and, for a deleted analysis, "The analysis <name> was deleted. Its numbers and its figure are no longer shown." The name is a link in the first form only. The existing `DocumentSources` (the earlier appendix) is left as it is.
5. **RichText reads the report's Markdown.** `RichText` gains the props `numbers` and `toWrite`/`renderFigure` described below and keeps rendering Markdown with the same sanitising as today (raw HTML parsed and then sanitised with the GitHub schema; no `innerHTML`).
   - A token `{{name.field}}` or `{{name.field#N}}` in running text becomes a `DocumentNumber`. The caller gives `numbers`: a map from the token's text (`name.field` or `name.field#N`) to either `{text, analysis, version, href}` (a number to show) or `{deleted: true}` (the deleted form). A token with no entry in the map is left as the plain text `{{...}}` it was written as (no crash, no number invented).
   - A line `::to-write "…"` on its own becomes a `DocumentToWrite` with the quoted text. An unterminated quote leaves the line as plain text.
   - A line `::figure <identity> · title "…"` on its own is handed to `renderFigure(identity, title)` and what the caller returns is drawn in its place; without `renderFigure` the line is left as plain text. Drawing the figure is ticket 03.
   - Tokens and lines inside a code fence or inline code are plain text.
   - Streaming `RichText` (the incremental path of the existing tests) keeps working when the text holds these tokens.

## Acceptance

Observable statements; the validator checks them from the outside.

1. `DocumentPaper` is at most 920 px wide and shrinks with a narrower panel; its paddings, radius, outline and type are the board's, in light and dark, with no hex colour in the part.
2. `DocumentNumber` is an `a` whose `title` is exactly "From <analysis>, version N"; it has the accent underline and tabular figures; in the deleted form it is a `span` with the text `source deleted`, no `a` and no `title`.
3. `DocumentToWrite` shows its text in a dashed outlined slot.
4. `DocumentSourcesLine` shows "Sources" and the sentence it is given, with a link for the name only when the caller puts one.
5. `RichText` given `Prepared by` text, a paragraph with `{{weekly.rate}}` and `{{weekly.rate#2}}` and a map holding the first as a number and the second as deleted, draws one underlined link with the title "From <analysis>, version N" and one `source deleted`; a third token with no entry stays as written.
6. `RichText` given the line `::to-write "Points for the committee, still to be written."` draws the dashed slot with that text; given a `::figure` line and a `renderFigure`, draws what it returns; given neither prop, draws plain text.
7. Tokens inside a code fence stay plain; `<script>` and other raw HTML the sanitiser removes today is still removed.
8. Every new part has a fixture, a story in light and dark and a test, in its component folder; the component table of `.agents/skills/ui/SKILL.md` has the new rows (page of paper, linked number, slot, Sources line, and the new `RichText` props).

## Constraints

- ADR 0012 and the ui skill: component folder with `*.fixture.tsx`, `*.stories.tsx` and `*.test.tsx`; the existing fixtures of `DocumentView`, `RichText` and `Figure` keep passing the fidelity check in both themes (`pnpm --filter @helios/ui fidelity -- --all`, needs Chrome). The new parts have no design-system preview; they are compared with the board at review, as whole screens are (ADR 0012), and their stories are the reference. Tag a story `inferred` only where the board is silent.
- Colours and sizes only through the theme contract; focus ring from tokens on the link; keyboard reachable.
- Copy is exactly as above ("From <analysis>, version N", `source deleted`, "Sources"). Vocabulary: AGENTS.md rule 9.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The figure's slot, caption and lines (ticket 03).
- What the report page does with these parts: header, versions, Source view, the page of the report in `apps/web` (epic 05).
- Resolving a token's value: the caller gives it.
- Typing in the document, comments, the bar on a selected passage.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check`, `pnpm --filter @helios/ui test` and `pnpm --filter @helios/ui build` are green; the fidelity check passes for `DocumentView`, `RichText` and `Figure` in both themes.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
