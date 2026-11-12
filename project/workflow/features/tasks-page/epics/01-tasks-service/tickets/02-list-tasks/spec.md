# Ticket 02 · List tasks with status, search and counts

Feature: `tasks-page` · Epic: `01-tasks-service` · Size: M · Depends on: `01-tasks-service/01-store-create-get`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/tasks-page/brief.md`, section "Contract", row `ListTasks`
- The Tasks feature folder written by ticket 01 in `services/titration`
- `services/titration/Titration.Application/Organizations/` (the Organization's clock)

## Requirement

`ListTasks` (`GET /tasks?status=&q=`): the tasks of the caller in the Organization, of one status, optionally matching a text, with the counts the page shows.

- `status` is `open`, `in-progress` or `done`; absent means `open`.
- `q` keeps the tasks whose line, reference label or origin page contains it, case-insensitive; blank or absent keeps all.
- The answer is `{ items, counts: { open, inProgress, done }, toDo, dueTomorrow }`. Items are tasks without `activity`. `counts` are the caller's tasks per status and ignore `q`; `toDo` is open plus in progress; `dueTomorrow` is how many to-do tasks are due on the Organization's tomorrow.
- Order: tasks with a date first, earliest date first, then the rest newest first; for `done`, most recently done first.
- Every match is returned; there is no cap.

## Acceptance

1. A new open task appears in `GET /tasks` and not in `GET /tasks?status=done`; `counts.open` and `toDo` each grow by one.
2. `q` matches the line, the reference label and the origin page, in any letter case; a text that matches nothing gives no items and the same counts.
3. A to-do task due tomorrow raises `dueTomorrow` by one; marking it done lowers it again.
4. A task created with `X-User-Id: daniel` is not in the list of the default person and does not change their counts.
5. A task of another Organization never appears.
6. A dated task comes before an undated one.
7. An unknown `status` answers 400 `task-invalid`.
8. The OpenAPI document names `ListTasks`.

## Constraints

- One query handler; the Organization and the person filter every read.
- Logs carry the Organization and the person id, never the search text.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- A `view` or person parameter: there is one person; Team waits for Identity.
- Paging or a cap.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
