# Ticket 01 · The head of the Tasks page

Feature: `tasks-page` · Epic: `02-task-list` · Size: S · Depends on: none

Worktree: `/home/andres/Helios/titration/.claude/worktrees/tasks-page` (branch `feat/tasks-page`). Paths below are relative to it.

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md`
- `docs/modules/07-tasks/tasks-page/brief.md`
- `docs/design/modules/07-tasks/brief.md` ("Walkthrough and why" point 3, Decision log 2026-11-23)
- `docs/design/mockups/conversation-first/project/Tasks.dc.html` and `docs/design/mockups/conversation-first/project/conversation-first.css`
- `docs/design/05-pending.md` rows 239 and 240
- `apps/web/README.md`, `packages/ui/README.md`
- `docs/design/modules/00-shell/brief.md` ("Patterns fixed here": the head of a list page)
- `apps/web/src/pages/tasks/TasksLanding.tsx`, `apps/web/src/shell/TasksNavigation.test.tsx`

## Requirement

The Tasks page has the head of a list page: the title "Tasks" and the sentence of the artboard. The line under it with the Mine and Team views, its hint and its summary ("N to do for you · N due tomorrow") is removed. The head keeps its two actions, Ask and New task. Under the head come the search, the Open · In progress · Done filter with counts, and the list, as today.

## Acceptance

Observable statements; the validator checks them from the outside.

1. The page title is "Tasks" and the sentence under it is exactly "What people were asked to follow up. A task is created where the finding is: in a report, in an analysis or in the conversation."
2. Nothing on the page says "Mine", "Team" or "Team arrives when more people can sign in", and there is no "to do for you" summary line.
3. The head has the buttons "Ask" and "New task", and New task opens the form as today.
4. The filter shows Open, In progress and Done, each with its count.

## Constraints

- The owner's rule for this feature: the artboard is a guide. What it draws is built as drawn; what exists today and it does not draw stays exactly as it works (pending row 239). Do not remove or redesign anything this ticket does not name.
- A page is library parts plus store reads: a missing or wrong part is fixed in `packages/ui` with its story and fidelity check, never restyled in the app (`ui` skill). The web reads `@helios/ui` from `packages/ui/dist`: build the library before looking at the page.
- Tokens only, sentence case, no decorative icons; the two greps of the `ui` skill's Checks return nothing new.
- The count of what waits for the person stays on the bell and on Home; do not change `toDo` or `dueTomorrow` in the service.
- English in every file; vocabulary of AGENTS.md rule 9 (the Assistant, a Conversation; never "chat").
- Find every caller, consumer and test of what you touch (AGENTS.md rule 2) and list what you checked in the report.
- Tests only for what AGENTS.md rule 20 lists; a test that the change contradicts changes or goes in this ticket.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.
- Never start, stop or kill a stack; never commit the port shift. Ports of this feature: web 5374, titration 5362, catalog 6206.

## Out of scope

- The rows (next ticket) and the detail (epic 03).
- A Mine filter, a Team view, or any listing beyond the person's tasks.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
