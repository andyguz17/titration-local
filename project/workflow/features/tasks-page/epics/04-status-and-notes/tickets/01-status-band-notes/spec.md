# Ticket 01 · In progress, Done, Reopen and notes

Feature: `tasks-page` · Epic: `04-status-and-notes` · Size: M · Depends on: `02-tasks-page/04-task-detail`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 13)
- `.agents/skills/ui/SKILL.md`
- The artboards `Main`, `Task-Done`, `Reopened` in `docs/design/mockups/tasks/`
- `/home/andres/Helios/titration/.claude/workflow/features/tasks-page/brief.md` (decisions 4, 8; "Contract", rows `SetTaskStatus` and `AddTaskNote`)
- `apps/web/src/pages/tasks/` and `apps/web/src/stores/tasks` as the earlier tickets left them

## Requirement

- The status control of the task sends `SetTaskStatus` with the chosen status. The answer replaces the task on screen and updates the list, the filter counts, Mine's count and the summary without a reload: the row leaves the filter it no longer belongs to, and the task stays open on the right.
- Done shows the green band at once: "Done by <name> · <when>" with Reopen. Reopen sends `SetTaskStatus` with `open`: the band disappears at once, the status control shows Open, Activity gains "reopened this". Choosing Open or In progress on the control of a done task does the same with that status.
- "Add a note" with Add (and Enter in the field) sends `AddTaskNote`; the note appears as the last Activity line and the field empties. Add does nothing while the field is blank. Notes work in every status.
- A failed request leaves the task as it was and shows the failure in the task the way the page's other notices do, with nothing lost from the note field.

## Acceptance

1. Choosing In progress on an open task: the control shows In progress, Activity gains "started on it", the row is no longer under Open, In progress counts one more, the summary's to-do number is unchanged.
2. Choosing Done: the band "Done by Maya Okafor" with a time and Reopen appears, Activity gains "marked it done", the row is under Done, and Mine's count and the summary's to-do number drop by one.
3. Reopen: the band is gone, the control shows Open, Activity ends with "reopened this", the row is under Open and the to-do number is back.
4. A note typed and added is the last Activity line as "added a note: “<text>”" and is there after a reload; the field is empty after adding.
5. Add with a blank field adds nothing.
6. Everything in 1 to 4 holds after a reload of the page.

## Constraints

- One status control, the same as the list filter's look (ui skill). No confirmation step, no modal.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- A version in the band beyond what ticket `02-tasks-page/04` renders from the reference.
- "Do it with the assistant".

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
