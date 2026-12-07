# Ticket 01 · The reference of a task keeps a quote and a section

Feature: `tasks-page` · Epic: `01-task-passage` · Size: L · Depends on: none

Worktree: `/home/andres/Helios/titration/.claude/worktrees/tasks-page` (branch `feat/tasks-page`). Paths below are relative to it.

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 20)
- `.agents/skills/backend/SKILL.md`
- `docs/modules/07-tasks/tasks-page/brief.md` ("Contracts and data", scenario S3)
- `docs/design/modules/07-tasks/brief.md` ("Summary", Decision log 2026-11-23)
- `docs/decisions/0014-titration-service.md`, `docs/decisions/0015-openapi-contract-titration-web.md`
- `services/titration/README.md` ("## Tasks", the contract section and the dated changelog)
- `services/titration/Titration.Domain/Tasks/WorkTask.cs`, `services/titration/Titration.Application/Tasks/` (`TaskDto.cs`, `TaskFields.cs`, `CreateTask/`, `UpdateTask/`)
- `services/titration/Titration.Infrastructure/Tasks/`, `services/titration/Titration.Infrastructure/Database/Migrations/030_tasks.sql` to `032_*.sql`
- `services/titration/Titration.Tests/Tasks/`
- `apps/web/src/services/tasks/`, `apps/web/src/stores/tasks.fixture.ts`

## Requirement

The reference of a task (`TaskReference`) gains two optional texts: `quote`, the words the task points at, and `section`, the name of the part of the report or analysis they are in. `CreateTask` and `UpdateTask` accept them, every answer that carries a reference returns them, and they are stored. Nothing else about a task changes: the three states, the list scoped to the person, the other reference fields.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given a `POST /tasks` whose reference has `quote` and `section`, the answer is 201 and `GET /tasks/{id}` returns the reference with the same two values.
2. Given a reference without `quote` and `section` (the body every caller sends today), the task is created as before and both come back `null`.
3. `quote` and `section` are trimmed; a blank value is stored as `null`.
4. A `quote` longer than 500 characters or a `section` longer than 200 is refused with 400 and `"code":"task-invalid"`.
5. `PUT /tasks/{id}` with a reference that carries `quote` and `section` stores them; with a reference without them it clears them; with `reference: null` it clears the reference.
6. The OpenAPI document describes `quote` and `section` as nullable strings of the reference schema, and `apps/web` and `services/mcp` build and test green against it.
7. A task of another Organization is still answered 404.

## Constraints

- A new migration adds the two columns; no backfill and no data fix for stored tasks (everything stored is wiped on deploy).
- The contract change lands with every consumer in this ticket: the web's fixtures and service wrapper compile, the MCP client compiles. The web's pages do not show the new fields yet (epic 03).
- No protected health information in logs: never log the quote.
- Append a dated line to the changelog of `services/titration/README.md` and describe the two fields in its "## Tasks" section.
- English in every file; vocabulary of AGENTS.md rule 9 (the Assistant, a Conversation; never "chat").
- Find every caller, consumer and test of what you touch (AGENTS.md rule 2) and list what you checked in the report.
- Tests only for what AGENTS.md rule 20 lists; a test that the change contradicts changes or goes in this ticket.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.
- Never start, stop or kill a stack; never commit the port shift. Ports of this feature: web 5374, titration 5362, catalog 6206.

## Out of scope

- Showing the quote on the page (ticket `03-task-detail/03-where-it-comes-from`).
- The MCP tools (next ticket).
- Looking the reference up, checking that the section exists, or removing In progress.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` and `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` and `pnpm --filter @titration/mcp check` and `pnpm --filter @titration/mcp test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
