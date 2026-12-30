# Ticket 03 · The screen of one Conversation

Feature: `assistant-study` · Epic: `05-screens` · Size: M · Depends on: `05-screens/02-study-page`

Worktree: `/home/andres/Helios/titration/.claude/worktrees/assistant-study` (branch `feat/assistant-study`). Every path below is relative to it unless it is absolute.

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 11, 13, 19, 20)
- `.agents/skills/ui/SKILL.md`
- `docs/modules/13-study/assistant-study/brief.md`
- `docs/design/modules/13-study/brief.md` and its boards `docs/design/mockups/conversation-first/project/Study.dc.html`, `Study-Conversation.dc.html`, `Study-Question.dc.html`
- `apps/web/src/pages/tasks/TasksLanding.tsx`, `TaskDetail.tsx` (a page that opens an item by its address)

## Requirement

Add `/study/<conversation>` as the board `Study-Conversation` draws: the path back to Study; the title and whose Conversation it is; Export, which downloads the Conversation; its four figures; on the left what needs attention in it, by urgency, and its questions in order with the bar of how the wait was spent; on the right how the context grew as the layered chart with its questions along it, and under it the picked moment as one bar with each part's tokens and share and how much was reused from the cache or paid in full. Picking a point or a finding moves the picked moment. A question opens `/study/<conversation>/<question>`.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Opening a Conversation from Study shows its title, its figures, its questions and the chart.
2. Picking another point changes the heading and the numbers of the bar under the chart.
3. Export downloads a file whose name ends in `.jsonl`.
4. An address of a Conversation that is not in the record shows the product's not found state with the way back to Study.

## Constraints

- Copy uses the brief's words: question, the person waited, the Assistant thinks, using a tool, Conversation, Organization. Never turn, cycle, trace, request, chat or tenant on a screen.
- The five parts keep the board's colours and order.
- A failed download says so on the page.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The screen of a question (ticket 04).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; no test of colours, borders, shadows or class names.
- `pnpm --filter @helios/ui check`, `pnpm --filter @helios/ui test`, `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no mocked data or examples in product code.
- Nothing committed; the report lists the files touched.
