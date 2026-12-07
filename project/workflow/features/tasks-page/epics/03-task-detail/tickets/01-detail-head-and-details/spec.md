# Ticket 01 · The head of a task and its Details

Feature: `tasks-page` · Epic: `03-task-detail` · Size: M · Depends on: none

Worktree: `/home/andres/Helios/titration/.claude/worktrees/tasks-page` (branch `feat/tasks-page`). Paths below are relative to it.

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md`
- `docs/modules/07-tasks/tasks-page/brief.md`
- `docs/design/modules/07-tasks/brief.md` ("Walkthrough and why" point 3, Decision log 2026-11-23)
- `docs/design/mockups/conversation-first/project/Tasks.dc.html` and `docs/design/mockups/conversation-first/project/conversation-first.css`
- `docs/design/05-pending.md` rows 239 and 240
- `apps/web/README.md`, `packages/ui/README.md`
- `apps/web/src/pages/tasks/TaskDetail.tsx`, `apps/web/src/pages/tasks/TaskForm.tsx`, `apps/web/src/pages/tasks/rows.ts`
- `apps/web/src/shell/TaskDetail.test.tsx`, `apps/web/src/shell/TaskStatusNotes.test.tsx`
- `apps/web/src/stores/assistant.ts` (`startAsking`)

## Requirement

The detail of a task follows the artboard where it draws something and keeps the rest. Head: the task's text; under it "Created by <who created it> · <when>", the time written the way the Activity lines write theirs; the actions "Ask the Assistant" (the button that today says "Do it with the assistant", same behaviour: a conversation about this task opens beside the page, disabled when the Assistant is off), Edit and the Open · In progress · Done control, all three unchanged in behaviour. Then a section "Details" with four lines: For (the person), Due (the date as `YYYY-MM-DD`, or "No date"), Status (the state as a muted tag: "Open", "In progress" or "Done") and From (what it shows today). The longer text of a task, which today sits under a heading "Details", shows as a paragraph right under the head with no heading. The band of a done task with Reopen and the Activity section stay as they are. In the form to create or edit a task the field "By when" is labelled "Due".

## Acceptance

Observable statements; the validator checks them from the outside.

1. The head shows the task's text and a line that begins "Created by Maya Okafor ·" followed by a time.
2. The head has a button "Ask the Assistant"; no control on the page says "Do it with the assistant".
3. A section headed "Details" lists For "Maya Okafor", Due with the date as `YYYY-MM-DD` or "No date", Status with the state's tag, and From.
4. Changing the status with the control changes the tag under Status and the row's tag without reloading.
5. A task with a longer text shows it under the head; the word "Details" appears once as a heading.
6. Edit, the done band with Reopen, Activity and adding a note work as before; the form's date field is labelled "Due".

## Constraints

- The owner's rule for this feature: the artboard is a guide. What it draws is built as drawn; what exists today and it does not draw stays exactly as it works (pending row 239). Do not remove or redesign anything this ticket does not name.
- A page is library parts plus store reads: a missing or wrong part is fixed in `packages/ui` with its story and fidelity check, never restyled in the app (`ui` skill). The web reads `@helios/ui` from `packages/ui/dist`: build the library before looking at the page.
- Tokens only, sentence case, no decorative icons; the two greps of the `ui` skill's Checks return nothing new.
- The label "Do it with the assistant" changes wherever the Tasks page shows it and in the documents that quote it; the Ask bar's rows keep their words.
- English in every file; vocabulary of AGENTS.md rule 9 (the Assistant, a Conversation; never "chat").
- Find every caller, consumer and test of what you touch (AGENTS.md rule 2) and list what you checked in the report.
- Tests only for what AGENTS.md rule 20 lists; a test that the change contradicts changes or goes in this ticket.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.
- Never start, stop or kill a stack; never commit the port shift. Ports of this feature: web 5374, titration 5362, catalog 6206.

## Out of scope

- The reference of the task ("About" today): tickets 03 and 04.
- A "Mark as done" button: the status control covers it (Decision log 2026-11-23).
- Turning Activity into Notes (pending row 240).
- A conversation page.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
