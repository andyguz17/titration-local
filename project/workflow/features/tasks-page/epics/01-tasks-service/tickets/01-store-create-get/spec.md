# Ticket 01 · Store tasks, create one and read it

Feature: `tasks-page` · Epic: `01-tasks-service` · Size: L · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/tasks-page/brief.md`, sections "Decisions from the briefing" and "Contract" (the contract is binding, field by field)
- `docs/modules/07-tasks/tasks-page/brief.md`
- `docs/decisions/0005-cqrs-and-clean-boundaries.md`, `0011-postgresql-for-service-persistence.md`, `0014-titration-service.md`, `0015-openapi-contract-titration-web.md`
- `services/titration/README.md`
- The Documents feature as the model of a small aggregate end to end: `services/titration/Titration.Api/Documents/`, `Titration.Application/Documents/`, `Titration.Domain/Documents/`, `Titration.Infrastructure/Documents/`, `Titration.Tests/Documents/`
- `services/titration/Titration.Infrastructure/Database/Migrations/` (the next number is 029), `Titration.Api/Idempotency/`, `Titration.Api/Organizations/RequestOrganizationContext.cs`, `Titration.Application/Home/IOrganizationContext.cs`

## Requirement

A Tasks feature folder in `services/titration` with the task as its aggregate, persisted in PostgreSQL, and the two first actions of the contract: `CreateTask` (`POST /tasks`) and `GetTask` (`GET /tasks/{id}`).

- The table carries the Organization id first in its primary key and stores the task, its reference (kind, label, href, optional id, optional version), its origin, who it is for, who created it, the Done record and the Activity lines in order. The person columns hold the person's id as plain text: no people table, no foreign key. Nothing is seeded.
- The caller context names the person of the request as an id and a display name: the id from `X-User-Id`; without the header the development default, id `maya`, name "Maya Okafor"; an id with no known name uses the id as its name. Extend the existing context; do not add a second one, and keep what already reads `UserName` working.
- `CreateTask` sets `status` `open`, `assignedTo` and `createdBy` to the caller, `createdAt`, and one `created` Activity line. `dueTomorrow` is computed on the Organization's clock.
- The OpenAPI document gains both operations and the task schemas with the names of the contract.

## Acceptance

1. `POST /tasks` with a line, no date and no reference answers 201 with the task of the contract: `status` `open`, `assignedTo` and `createdBy` `{ "id": "maya", "name": "Maya Okafor" }`, `reference` null, `done` null, `dueTomorrow` false, one Activity line of kind `created`.
2. A reference `{ kind, label, href, id, version }` and an origin `{ "kind": "ask-bar", "page": "<name>" }` sent at creation come back unchanged from `GET /tasks/{id}`.
3. A task due on the Organization's tomorrow answers `dueTomorrow` true; one due any other day, false.
4. A blank line answers 400 `task-line-required`; a line over 200 characters, 400 `task-line-too-long`; a date that is not an ISO day such as `2026-11-12`, an origin kind outside the two, or a reference without kind, label or an `href` beginning with `/` answers 400 `task-invalid`. Without `Idempotency-Key` the answer is 400 `idempotency-key-required`; the same key twice creates one task.
5. `GET /tasks/{id}` answers 404 `task-not-found` for an unknown id and for a task of another Organization.
6. With `X-User-Id: daniel` the created task is for `{ "id": "daniel", "name": "daniel" }`.
7. The task is still there after the service restarts.
8. `GET /openapi/v1.json` names `CreateTask` and `GetTask`.

## Constraints

- One handler per action, named as the contract names them; validation at the edge; errors with the stable codes above in the service's error shape.
- Every handler logs the Organization, the person id and the task id. Never log the line, the details, a note or a reference label: they are free text a person writes.
- Forward-only SQL migration, applied at start-up like the others. No data migration, no sample rows.
- "Task" is only for people (rule 9); never "tenant".
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Listing, status changes, notes, update, the reference search (tickets 02 to 05).
- A people table, roles, `X-User-Role`.
- Looking a version up in another feature.

## Definition of done

- Tests for the new behaviour pass (handler tests with fakes, endpoint tests, the OpenAPI test) and the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
