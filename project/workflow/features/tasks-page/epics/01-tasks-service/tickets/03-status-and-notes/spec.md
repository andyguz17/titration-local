# Ticket 03 · Set a task's status and add a note

Feature: `tasks-page` · Epic: `01-tasks-service` · Size: M · Depends on: `01-tasks-service/01-store-create-get`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/tasks-page/brief.md`, section "Contract", rows `SetTaskStatus` and `AddTaskNote`, and the Activity kinds
- The Tasks feature folder written by ticket 01 in `services/titration`

## Requirement

Two commands on a task, each recorded in its Activity with the caller and the time, oldest first:

- `SetTaskStatus` (`PUT /tasks/{id}/status`, body `{ status }`). To `in-progress`: a `started` line. To `done`: `done` becomes `{ by: caller, at: now }` and a `done` line is added. Out of `done` to either other status: `done` becomes null and a `reopened` line is added. From `in-progress` to `open`: an `edited` line with the text "moved it back to Open". To the status it already has: 200 with the task unchanged and no new line.
- `AddTaskNote` (`POST /tasks/{id}/notes`, body `{ text }`): a `note` line with the trimmed text. Notes are allowed in every status.

Both answer the whole task. The task service records who and when; it never reads a version from another feature.

## Acceptance

1. Open to in progress answers 200 with `status` `in-progress` and Activity `created, started`.
2. To done answers 200 with `done.by` the caller and `done.at` set; Activity ends with `done`.
3. Done to open answers 200 with `done` null; Activity ends with `reopened`.
4. In progress to open adds an `edited` line whose text is "moved it back to Open".
5. Setting the status it already has answers 200 and adds no line.
6. A note answers 201; the task's Activity ends with a `note` line carrying the text and the caller; it is still there on the next `GET`.
7. A blank note answers 400 `task-note-required`; an unknown status, 400 `task-invalid`; an unknown task or one of another Organization, 404 `task-not-found` for both actions.
8. The OpenAPI document names `SetTaskStatus` and `AddTaskNote`.

## Constraints

- One command handler per action. Logs carry the Organization, the person id, the task id and the status; never the note's text.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- A version in the Done record.
- Editing or removing a note; deleting a task.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
