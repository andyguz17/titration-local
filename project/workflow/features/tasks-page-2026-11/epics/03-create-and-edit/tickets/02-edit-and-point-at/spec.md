# Ticket 02 · Edit a task and point it at something

Feature: `tasks-page` · Epic: `03-create-and-edit` · Size: M · Depends on: `03-create-and-edit/01-new-task-form`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 13)
- `.agents/skills/ui/SKILL.md`
- The artboards `Edit-Task` and `Point-At` in `docs/design/mockups/tasks/`
- `/home/andres/Helios/titration/.claude/workflow/features/tasks-page/brief.md` (decision 5; "Contract", row `UpdateTask`)
- `apps/web/src/pages/tasks/` as the earlier tickets left it (the form of ticket 01 is reused, not copied)

## Requirement

- Edit: the Edit button of a task opens the form of New task in its place (`view=edit` in the address), with the label "Edit task", the task's line as the title, the fields filled with the task (About closed on its thing, or "Nothing in particular"), For disabled, and the buttons Save and Cancel. The task stays selected in the list. Save sends `UpdateTask` with the four fields and returns to the task, which shows the new values and the new Activity lines; the row in the list follows. With the line empty, Save shows "Write what to do." and sends nothing. Cancel returns to the task unchanged. A done task can be edited too.
- Point it at something: on a task about nothing, choosing "Point it at something" replaces the About line, in place, with the typeahead focused and a Cancel link beside the About label; the rest of the task (facts, Details, Activity) does not move. Choosing a thing sends `UpdateTask` with that reference and the task's other three fields as they are; About then shows the thing with Open and Activity gains "pointed it at <name>". Cancel or Escape restores the line.
- A failed request keeps the form or the typeahead as it was and shows the failure the way the New task form does.

## Acceptance

1. Edit shows the form filled with the task's line, details and date, About closed on the task's thing with ×, For "Maya Okafor" disabled, Save and Cancel; the address contains `view=edit`.
2. Changing the line and saving shows the new line as the title and in the list row, and Activity ends with "Maya Okafor changed the line".
3. Clearing About with × and saving shows "Not about anything in the app" and Activity ends with "pointed it at nothing".
4. Save with nothing changed returns to the task with no new Activity line.
5. Save with the line emptied shows "Write what to do."; Cancel then returns to the task with its line intact.
6. "Point it at something" opens the typeahead in place with Cancel; the facts and Activity are still visible; Cancel restores "Not about anything in the app · Point it at something".
7. Choosing a thing there shows it in About with Open, with no other page shown in between, and Activity ends with "pointed it at <name>".

## Constraints

- One form for New and Edit. No modal.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Deleting a task; changing who it is for; editing a note.
- The Assistant editing a task.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
