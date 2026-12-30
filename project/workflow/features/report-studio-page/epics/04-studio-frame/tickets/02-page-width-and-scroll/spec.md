# Ticket 02 · Page width and scroll

Feature: `report-studio-page` · Epic: `04-studio-frame` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 11, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/report-studio-page/brief.md` and `docs/modules/03-report/report-studio-page/brief.md` (S1, S9, the second and third Acceptance statements, "What this changes in what is built")
- `.agents/skills/ui/SKILL.md`
- `docs/design/modules/03-report/brief.md`; boards R2 `Report-Parts.dc.html` and R3 `Report-Screen.dc.html` in `docs/design/mockups/conversation-first/project/`; in `conversation-first.css` the rules `.px-doc1` (760 px, centred) and `.px-fixed` ("a board at the height of a real screen": the panel's body scrolls, thin scrollbar)
- `packages/ui/src/components/document-view/document-report.tsx` (`DocumentPaper`, 920 px today), its stories, fixture and test; `packages/ui/src/components/artifact-panel/artifact-panel.tsx` (a head that stays and a body that scrolls)
- `apps/web/src/pages/conversation/ReportPanel.tsx`, `ReportPaper.tsx`, `ReportSource.tsx`, `ReportVersionView.tsx`, `ConversationPage.tsx`, `apps/web/src/shell/Shell.tsx`

## Requirement

The page of paper of a report sits in its panel as boards R2 and R3 draw it. It is 760 px wide at most and centred in the panel; in a narrower panel it takes the panel's width. Nothing else takes width from it. The application keeps the height of the screen: a report longer than the panel scrolls inside the panel, with a thin scrollbar, and the conversation scrolls on its own. The top bar, the report's header, the line under it with the version, and the composer stay where they are while either scrolls.

## Acceptance

1. Given a report open on the right and a panel wider than the page, the page of paper is 760 px wide and the space on its left equals the space on its right inside the panel.
2. Given a panel narrower than 760 px plus its padding, the page is as wide as the panel allows and never wider than 760 px.
3. Nothing stands beside the page in the panel: no column of parts, no list.
4. Given a window 900 px high and a report longer than the panel, the document does not grow past the window (no scrollbar on the window) and the report's panel scrolls inside.
5. The scrollbar of the report's panel is thin.
6. Scrolling the report's panel moves the page only: the top bar, the report's header, the version line, the conversation and the composer keep their place.
7. The conversation scrolls on its own; scrolling it does not move the report.
8. The same holds with Source shown.
9. `@helios/ui`: the page of paper's width has a story and a test at the new width.

## Constraints

- Rule 9 vocabulary; no user-visible text is added by this ticket.
- Rule 10: the width, the centring and the scroll are those of R2 and R3; no new control (no "back to top", no width switch).
- The page of paper is the kit's (`DocumentPaper` in `packages/ui`); the width is set there or through it, not by a style of the web's own.
- No mocked data, no example data and no compared magic strings in product code.
- The analysis panel, the playbook studio and the document panel keep their layout and their scroll.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The places for text, typed text, the outline and the bar of a block (epics 05 and 06).
- The label in the top bar (ticket 01) and the composer's lines (ticket 03).
- The report's header, Visual | Source, the version line and the Source block (`report-from-one-analysis`, built).
- The printed page and Export PDF (`report-export-pdf`).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check`, `pnpm --filter @helios/ui test`, `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
