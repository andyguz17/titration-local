# Ticket 02 · The web's tasks service and store

Feature: `tasks-page` · Epic: `02-tasks-page` · Size: S · Depends on: `01-tasks-service/05-search-references`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 13)
- `.agents/skills/ui/SKILL.md`
- `docs/decisions/0013-web-app-architecture.md`, `0015-openapi-contract-titration-web.md`
- `/home/andres/Helios/titration/.claude/workflow/features/tasks-page/brief.md`, section "Contract"
- The model: `apps/web/src/services/transforms/index.ts` and its test, `apps/web/src/stores/transforms.ts` with its fixture and test, `apps/web/src/services/titration/index.ts`, `apps/web/src/services/http/index.ts`, `apps/web/src/services/http/identity.ts`, `apps/web/src/stores/session.ts`

## Requirement

- `apps/web/src/services/tasks/`: one typed function per action of the contract (`listTasks`, `getTask`, `createTask`, `setTaskStatus`, `addTaskNote`, `updateTask`, `searchTaskReferences`) through the titration client, with types taken from the generated OpenAPI types. `createTask` sends an idempotency key as the other creations do.
- The titration client sends the session person's id as `X-User-Id` on every request, the way the identity headers already do for the other services, so the service and the web agree on who the person is.
- `apps/web/src/stores/tasks`: a zustand store holding the status filter, the search text, the loaded list with its counts, `toDo` and `dueTomorrow`, the open task, and the load state of each (idle, loading, ready, failed); actions to load, retry, open a task, and to apply the answer of a command (create, status, note, update) to the list, the counts and the open task without a reload. A fixture for tests.

## Acceptance

1. `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green, with tests of the service functions (path, method, body, headers) and of the store (load, failure and retry, a status change moving a task between filters and updating `toDo`).
2. The folder boundary test of the shell still passes: pages do not call `services/http` directly and the shell does not import pages.
3. With the stack up, a request the web sends to `/api/titration/tasks` carries `X-Organization-Id` and `X-User-Id: maya`.

## Constraints

- Types come from the generated contract; no hand-written copy of the task shape.
- The existing requests of other pages keep working with the added header.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Any page or component.
- `X-User-Role`.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
