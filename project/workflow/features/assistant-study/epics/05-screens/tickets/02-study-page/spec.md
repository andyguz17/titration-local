# Ticket 02 · The page Study

Feature: `assistant-study` · Epic: `05-screens` · Size: L · Depends on: `05-screens/01-charts-in-the-library`, `04-insights/02-insights-in-reads`

Worktree: `/home/andres/Helios/titration/.claude/worktrees/assistant-study` (branch `feat/assistant-study`). Every path below is relative to it unless it is absolute.

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 11, 13, 19, 20)
- `.agents/skills/ui/SKILL.md`
- `docs/modules/13-study/assistant-study/brief.md`
- `docs/design/modules/13-study/brief.md` and its boards `docs/design/mockups/conversation-first/project/Study.dc.html`, `Study-Conversation.dc.html`, `Study-Question.dc.html`
- `apps/web/src/shell/router.tsx:20-75`, `shell/entries.ts:54-104`, `shell/pageKind.ts` (routes, the menu and its entries)
- `apps/web/src/services/assistant/index.ts`, `assistant.contract.ts`, `services/http/index.ts:22` (how the web calls the Assistant; types are hand-written)
- `apps/web/src/pages/conversations/` and `pages/library/` with their states and tests (the model of a page)
- `apps/web/src/stores/organization-clock.ts`, `pages/library/formatUpdated.ts` (dates)

## Requirement

Add the page at `/study` with its entry "Study" in the foot of the menu, above Data. It draws the board `Study`: the four figures with their week of columns; the choice of period; the rail "Needs attention" with Everything and the six insights in their three groups; the panel of the period as the grid of squares, whose title is the period, or the picked insight with its urgency, what it found, its cost and its rule; the line that says what the square under the pointer is; and the Conversations, the most urgent first, with their flags, questions, the growth of their context and their size at the end. Picking an insight lights its squares and keeps only its Conversations; picking it again, or Everything, clears it. The picked insight and the period are in the address. A row opens `/study/<conversation>`. States as the boards `Study-Off`, `Study-Empty`, `Study-Error` and the product's loader.

## Acceptance

Observable statements; the validator checks them from the outside.

1. The menu has "Study" and it opens `/study` with the title "Study".
2. With questions recorded, the figures, the six insights in three groups and the list of Conversations are shown.
3. Picking "Slow" changes the panel's title to "Slower than usual", shows the tag "Watch", and the list says how many are flagged.
4. Reloading with an insight picked keeps it picked.
5. With the record off the page says so and shows no figures.
6. A Conversation deleted by its person is listed with the mark "Deleted by the person".

## Constraints

- Copy uses the brief's words: question, the person waited, the Assistant thinks, using a tool, Conversation, Organization. Never turn, cycle, trace, request, chat or tenant on a screen.
- The page is library parts plus a store; no hand-rolled table, button or chart in the page.
- The list of Conversations is virtualized; no visible cap on rows.
- The page shows the Organization of a Conversation only when the period has more than one Organization.
- A failed read always says so on the page, with Try again.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- "Connect an agent" (epic 06).
- The screens of a Conversation and of a question (tickets 03 and 04).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; no test of colours, borders, shadows or class names.
- `pnpm --filter @helios/ui check`, `pnpm --filter @helios/ui test`, `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no mocked data or examples in product code.
- Nothing committed; the report lists the files touched.
