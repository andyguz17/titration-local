# Ticket 02 · A task created by the Assistant keeps its Conversation

Feature: `tasks-assistant` · Epic: `01-read-and-note` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 19)
- `.agents/skills/backend/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/tasks-assistant/brief.md` (decisions and "Contract")
- `services/titration/Titration.Application/Tasks/CreateTask/`, `TaskDto.cs`, `TaskFields.cs`, `TaskRejections.cs`; `Titration.Domain/Tasks/`; `Titration.Infrastructure/Tasks/`; `Titration.Infrastructure/Database/Migrations/030_tasks.sql` (the `origin_kind` check); `Titration.Tests/Tasks/`
- `services/titration/README.md`, ADR 0015

## Requirement

`CreateTask` accepts a third origin kind, `assistant`, with the id of the Conversation the task was approved in: `{"kind": "assistant", "conversation": "<id>", "page": null}`. The task is for the caller like every task, its Activity starts with `created` by the caller, and every read answers the origin with its `conversation`. A new migration (the next free number) widens the stored origin. The OpenAPI document and the README carry it.

## Acceptance

1. `POST /tasks` with origin kind `assistant` and a `conversation` answers 201 and `GET /tasks/{id}` shows `origin.kind` `assistant` and the same `conversation`.
2. Origin kind `assistant` without `conversation` answers 400; `by-hand` or `ask-bar` with a `conversation` answers 400; nothing is created in either case.
3. A task created by hand answers its origin as before, with no `conversation` or a null one.
4. The task appears in `GET /tasks` with that origin.

## Constraints

- titration does not call the assistant service and does not check that the Conversation exists (loose coupling, as the generic reference).
- Idempotency-Key behaviour unchanged.
- Words (rule 9): Assistant, Conversation, Plan, Organization; never "chat", "tenant"; "Task" only for people's tasks.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Showing the origin in the web (`03-confirmation-card/03-web-from-assistant`).
- The MCP tool (ticket 03).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
