# Ticket 04 · The task: head, facts, About, Details and Activity

Feature: `tasks-page` · Epic: `02-tasks-page` · Size: M · Depends on: `02-tasks-page/03-list-and-views`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 13)
- `.agents/skills/ui/SKILL.md`
- `docs/design/modules/07-tasks/brief.md` and the artboards `Main`, `Point-At` (the detail at rest), `Task-Done` in `docs/design/mockups/tasks/`
- `/home/andres/Helios/titration/.claude/workflow/features/tasks-page/brief.md` (decisions 2, 3, 4; "Contract", the Activity kinds)
- `apps/web/src/pages/tasks/` as ticket 03 left it; `apps/web/src/shell/href.ts`, `apps/web/src/pages/home/when.ts` (how times are written)

## Requirement

With `task=<id>` in the address the right side shows that task, read from the service, as the `Main` artboard draws it:

- Head: the label "Task", the line as the title; under it the status control Open · In progress · Done showing the task's status, and on the right Edit and "Do it with the assistant" (disabled). The control and Edit are drawn here; what they do is wired by `04-status-and-notes/01` and `03-create-and-edit/02`.
- Facts: For (the person's name), By when (the date, with " · tomorrow" in the warning form when due tomorrow; "No date" without one), From ("Created by hand", or "From the Ask bar · <page>" with the page when the origin names one).
- About: for a reference, its kind icon, kind word and name, and Open, a link to the reference's `href` inside the app. For none, "Not about anything in the app · Point it at something" (the action is wired by `03-create-and-edit/02`).
- Details: the text, when there is any; the section is absent otherwise.
- Activity, oldest first, each line with the person's name in bold and the time: `created` → "created this by hand" or "created this from the Ask bar"; `note` → "added a note: “<text>”"; `started` → "started on it"; `done` → "marked it done"; `reopened` → "reopened this"; `edited` → its text. Under it the "Add a note" field with Add (wired by `04-status-and-notes/01`).
- A done task shows the green band under the status control: "Done by <name> · <when>" and Reopen; the version and "Open that version" only when the reference carries a version.
- The task opens directly from its address (a reload, a link from Home), selecting the filter of its status when the address names none.

## Acceptance

1. Choosing a row shows the task's line as the title, the status control on the task's status, Edit, and a disabled "Do it with the assistant".
2. For says "Maya Okafor"; By when says "No date" for an undated task and contains "tomorrow" for one due tomorrow; From says "Created by hand" for a task made by hand and "From the Ask bar · Reports" for one whose origin is the Ask bar on Reports.
3. About shows the kind and name of the reference and Open; Open leads to the reference's address inside the app. A task with no reference shows "Not about anything in the app" and "Point it at something".
4. Details shows the text when the task has it and no Details heading when it does not.
5. Activity lists the lines oldest first with the wording above; a note written through the service shows as "added a note: “…”".
6. A done task shows "Done by Maya Okafor" with a time and a Reopen button, and no version. A done task whose reference carries version "1.2" also shows that version and "Open that version".
7. Opening `/tasks?task=<id>` of a done task directly shows the task with Done selected in the list filter.

## Constraints

- Library parts and store reads only; times in the person's local zone, written as the rest of the app writes them.
- Never show a paragraph excerpt or a figure: the reference is generic.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Changing status, adding a note, editing, Point it at something (later tickets): the controls render and do nothing harmful.
- A task that does not exist, loading and error (ticket 05).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
