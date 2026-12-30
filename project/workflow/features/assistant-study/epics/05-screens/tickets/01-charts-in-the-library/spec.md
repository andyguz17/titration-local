# Ticket 01 · The four charts of Study in the component library

Feature: `assistant-study` · Epic: `05-screens` · Size: L · Depends on: `01-design-and-decisions/01-boards-and-design-brief`

Worktree: `/home/andres/Helios/titration/.claude/worktrees/assistant-study` (branch `feat/assistant-study`). Every path below is relative to it unless it is absolute.

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 11, 13, 19, 20)
- `.agents/skills/ui/SKILL.md`
- `docs/modules/13-study/assistant-study/brief.md`
- `docs/design/modules/13-study/brief.md` and its boards `docs/design/mockups/conversation-first/project/Study.dc.html`, `Study-Conversation.dc.html`, `Study-Question.dc.html`
- `packages/ui/src/components/activity-log/`, `assistant-panel/trace.tsx`, `table/table.tsx`, `list-detail/list-detail.tsx`, `tabs/segmented.tsx` (what exists to compose from)
- `docs/decisions/0030-echarts-behind-a-chart-adapter.md`
- `docs/design/mockups/conversation-first/project/conversation-first.css`, between the markers "study"

## Requirement

Add to `@helios/ui` the four parts the boards draw that the library lacks, each a component with its story: **the grid of squares** (one square per item in blocks by day, a shade from four steps of a value, a mark for a failed item, a set of lit items in a given colour with the rest dimmed, the item under the pointer reported to the page); **the layered chart** (parts stacked over ordered points, bands with a name along it, a mark at a point, a picked point with its total); **the lanes over time** (named lanes, steps placed by start and length, a number on each, a preview under the pointer, a picked step, a mark on a failed one); **the rail of insights** (rows in groups by urgency with a count and a flag in the urgency's colour, one picked). Motion as the boards show it; with motion reduced nothing moves and nothing is hidden.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Each of the four has a story in Storybook that shows it with the data of its board.
2. Each is usable by keyboard: a square, a point, a step and a row can be reached and picked, and has a name for assistive technology.
3. With `prefers-reduced-motion` no animation runs and every mark is shown.

## Constraints

- The look is the board's: colours from tokens, no hex, no new radius; a picked row is a tint, never an accent line at its side.
- The three urgency colours are used for flags and lit items only.
- The layered chart goes through the chart adapter of ADR 0030 if the adapter can draw it as the board does; otherwise it is drawn as the grid and the lanes are, and the report says why.
- Thousands of squares must stay smooth: the grid does not re-render every square when the pointer moves.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Reading data: the components take values.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; no test of colours, borders, shadows or class names.
- `pnpm --filter @helios/ui check`, `pnpm --filter @helios/ui test`, `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no mocked data or examples in product code.
- Nothing committed; the report lists the files touched.
