# Ticket 02 · A task's row

Feature: `tasks-page` · Epic: `02-task-list` · Size: M · Depends on: none

Worktree: `/home/andres/Helios/titration/.claude/worktrees/tasks-page` (branch `feat/tasks-page`). Paths below are relative to it.

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md`
- `docs/modules/07-tasks/tasks-page/brief.md`
- `docs/design/modules/07-tasks/brief.md` ("Walkthrough and why" point 3, Decision log 2026-11-23)
- `docs/design/mockups/conversation-first/project/Tasks.dc.html` and `docs/design/mockups/conversation-first/project/conversation-first.css`
- `docs/design/05-pending.md` rows 239 and 240
- `apps/web/README.md`, `packages/ui/README.md`
- `packages/ui/src/components/list-detail/` (`ListDetailItem`, variant `task`, and its stories), `packages/ui/src/components/item/list-row.tsx`, `packages/ui/src/components/badge/badge.tsx`
- `apps/web/src/pages/tasks/TasksLanding.tsx`, `apps/web/src/pages/tasks/rows.ts`

## Requirement

A row of the Tasks list reads as the artboard draws it: the task's text in bold; under it one small line, "<the person it is for> · due <date>" or "<the person> · no due date"; and at the right its state as a muted tag: "Open", "In progress" or "Done". The date is written `YYYY-MM-DD`. The row no longer shows the kind icon, the kind line or the line that says where it was created.

## Acceptance

Observable statements; the validator checks them from the outside.

1. A task with a date shows "Maya Okafor · due 2026-12-01" (its date as `YYYY-MM-DD`); a task without one shows "Maya Okafor · no due date".
2. Each row carries one tag with its state: "Open" under Open, "In progress" under In progress, "Done" under Done.
3. A row shows nothing else: no "Created by hand", "From the Ask bar" or similar line.
4. The selected row is marked and the search still highlights the words it matched.
5. The library's story for the task row shows the same layout in light and dark.

## Constraints

- The owner's rule for this feature: the artboard is a guide. What it draws is built as drawn; what exists today and it does not draw stays exactly as it works (pending row 239). Do not remove or redesign anything this ticket does not name.
- A page is library parts plus store reads: a missing or wrong part is fixed in `packages/ui` with its story and fidelity check, never restyled in the app (`ui` skill). The web reads `@helios/ui` from `packages/ui/dist`: build the library before looking at the page.
- Tokens only, sentence case, no decorative icons; the two greps of the `ui` skill's Checks return nothing new.
- Dark is not drawn (pending row 211): follow `packages/ui/README.md` for a story where the design is silent.
- English in every file; vocabulary of AGENTS.md rule 9 (the Assistant, a Conversation; never "chat").
- Find every caller, consumer and test of what you touch (AGENTS.md rule 2) and list what you checked in the report.
- Tests only for what AGENTS.md rule 20 lists; a test that the change contradicts changes or goes in this ticket.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.
- Never start, stop or kill a stack; never commit the port shift. Ports of this feature: web 5374, titration 5362, catalog 6206.

## Out of scope

- The detail on the right.
- Overdue styling.
- Changing what the list endpoint returns.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` and `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
