# Ticket 03 · Where it comes from

Feature: `tasks-page` · Epic: `03-task-detail` · Size: M · Depends on: `01-task-passage/01-reference-passage`, `03-task-detail/02-quoted-passage-part`

Worktree: `/home/andres/Helios/titration/.claude/worktrees/tasks-page` (branch `feat/tasks-page`). Paths below are relative to it.

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md`
- `docs/modules/07-tasks/tasks-page/brief.md`
- `docs/design/modules/07-tasks/brief.md` ("Walkthrough and why" point 3, Decision log 2026-11-23)
- `docs/design/mockups/conversation-first/project/Tasks.dc.html` and `docs/design/mockups/conversation-first/project/conversation-first.css`
- `docs/design/05-pending.md` rows 239 and 240
- `apps/web/README.md`, `packages/ui/README.md`
- `apps/web/src/pages/tasks/TaskDetail.tsx`, `apps/web/src/pages/tasks/TaskForm.tsx`, `apps/web/src/pages/tasks/AboutField.tsx`, `apps/web/src/pages/tasks/rows.ts`
- `apps/web/src/services/tasks/index.ts`, `apps/web/src/stores/tasks.ts`, `apps/web/src/shell/currentPage.ts`

## Requirement

The section that shows what a task points at is headed "Where it comes from" (today "About"). Three cases. A reference with a quote: the `ListDetailPassage` part with the quote, the reference's label as the name, the small text "<Kind> · <section> · version <version>" built from the pieces the reference has (the kind as the word the page already uses for it, capitalised: Report, Analysis, Page), and the action "Open at this passage", which goes to the reference's link. A reference without a quote: what the section shows today (the label, the same small text, the action "Open"). No reference: the section is not shown at all; the detail no longer offers "Point it at something", which stays in the Edit form (About). Editing a task without touching About keeps its quote and section; pointing it at something else in the form clears them.

## Acceptance

Observable statements; the validator checks them from the outside.

1. A task whose reference has a quote shows, under "Where it comes from", the quote, the label, "Report · Findings · version 1.0.0" (for kind report, section Findings, version 1.0.0) and a button "Open at this passage".
2. With a section and no version the small text is "Report · Findings"; with neither it is "Report".
3. A task whose reference has no quote shows the label and a button "Open", and no `blockquote`.
4. A task without a reference shows no "Where it comes from" heading and no "Point it at something".
5. Nothing on the page is headed "About" in the detail.
6. After Edit changes only the task's text and saves, the quote and the section are still shown.
7. The task handed to the Assistant as the open item carries the quote when there is one.

## Constraints

- The owner's rule for this feature: the artboard is a guide. What it draws is built as drawn; what exists today and it does not draw stays exactly as it works (pending row 239). Do not remove or redesign anything this ticket does not name.
- A page is library parts plus store reads: a missing or wrong part is fixed in `packages/ui` with its story and fidelity check, never restyled in the app (`ui` skill). The web reads `@helios/ui` from `packages/ui/dist`: build the library before looking at the page.
- Tokens only, sentence case, no decorative icons; the two greps of the `ui` skill's Checks return nothing new.
- Never show the quote in a log or an error text.
- English in every file; vocabulary of AGENTS.md rule 9 (the Assistant, a Conversation; never "chat").
- Find every caller, consumer and test of what you touch (AGENTS.md rule 2) and list what you checked in the report.
- Tests only for what AGENTS.md rule 20 lists; a test that the change contradicts changes or goes in this ticket.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.
- Never start, stop or kill a stack; never commit the port shift. Ports of this feature: web 5374, titration 5362, catalog 6206.

## Out of scope

- Opening the report at the section (next ticket): here the button only goes to the stored link.
- A reference that no longer exists (pending row 236).
- Creating a task with a quote from a page.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
