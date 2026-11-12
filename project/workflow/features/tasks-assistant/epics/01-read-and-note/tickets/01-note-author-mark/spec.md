# Ticket 01 · Notes and edits made through the Assistant

Feature: `tasks-assistant` · Epic: `01-read-and-note` · Size: S · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 19)
- `.agents/skills/backend/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/tasks-assistant/brief.md` (decisions and "Contract")
- `services/titration/Titration.Application/Tasks/AddTaskNote/`, `UpdateTask/`, `TaskDto.cs`; `Titration.Api/Tasks/TasksEndpoints.cs`; `Titration.Infrastructure/Tasks/`; `Titration.Infrastructure/Database/Migrations/030_tasks.sql`; `Titration.Tests/Tasks/`
- `services/titration/README.md` (the operation list) and ADR `docs/decisions/0015-openapi-contract-titration-web.md`

## Requirement

`AddTaskNote` and `UpdateTask` accept an optional `via` whose only value is `assistant`. The Activity lines they write (`note`, and one `edited` per changed field) keep it and every read of the task answers it on those lines; a line written without it answers `via` null. The person stays the author of the line. Stored in a new migration (the next free number). The OpenAPI document and the README's operation list carry the field.

## Acceptance

1. `POST /tasks/{id}/notes` with `{"text": "x", "via": "assistant"}` answers as a note does today and `GET /tasks/{id}` shows the last Activity line with kind `note`, the person's name and `via` `assistant`.
2. The same request without `via` yields a line whose `via` is null.
3. `PUT /tasks/{id}` changing the line with `via: assistant` yields an `edited` line with `via` `assistant`.
4. `via` with any other value is rejected with 400 and nothing is written.

## Constraints

- Validation at the edge; one handler per action (ADR 0005); every query scoped to the Organization.
- No change to `SetTaskStatus`.
- Words (rule 9): Assistant, Conversation, Plan, Organization; never "chat", "tenant"; "Task" only for people's tasks.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The web (ticket 05) and the MCP tools (ticket 03).
- An author other than the person; deleting notes.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
