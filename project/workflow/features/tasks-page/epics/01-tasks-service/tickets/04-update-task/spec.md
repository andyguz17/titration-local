# Ticket 04 · Update a task

Feature: `tasks-page` · Epic: `01-tasks-service` · Size: S · Depends on: `01-tasks-service/03-status-and-notes`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/tasks-page/brief.md`, section "Contract", row `UpdateTask`, and decision 5
- The Tasks feature folder in `services/titration` (tickets 01 and 03)

## Requirement

`UpdateTask` (`PUT /tasks/{id}`, body `{ line, details, dueOn, reference }`): the four things a person may correct, sent whole. The handler compares each with what is stored and adds one `edited` Activity line per field that changed, in this order and with these texts: "changed the line", "changed the details", "changed the date", then "pointed it at <label>" when the reference is new or different, or "pointed it at nothing" when it was removed. Nothing changed: 200 with no new line. The same validation as `CreateTask`. A task in any status can be updated; status, origin, the people and the Done record are untouched. This is the one action the Assistant will reuse later; nothing of the Assistant is built here.

## Acceptance

1. Changing only the line answers 200 with the new line and one new Activity line, kind `edited`, text "changed the line".
2. Changing the details and the date together adds two lines, "changed the details" then "changed the date"; `dueTomorrow` follows the new date.
3. Giving a reference to a task without one adds "pointed it at <label>"; replacing it with another adds the same text with the new label; sending `reference` null adds "pointed it at nothing".
4. Sending the stored values again answers 200 and adds no line.
5. A blank line answers 400 `task-line-required`, a line over 200 characters 400 `task-line-too-long`, a bad date or reference 400 `task-invalid`; the task is unchanged after each.
6. An unknown task or one of another Organization answers 404 `task-not-found`.
7. The status and `done` of a done task are unchanged by an update.
8. The OpenAPI document names `UpdateTask`.

## Constraints

- One command handler. Logs carry the Organization, the person id, the task id and which fields changed; never their content.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- A partial (PATCH) form, changing who the task is for, deleting.
- Any tool or endpoint for the Assistant.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
