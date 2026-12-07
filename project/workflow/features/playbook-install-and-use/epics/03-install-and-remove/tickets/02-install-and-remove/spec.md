# Ticket 02 · Install and remove a playbook

Feature: `playbook-install-and-use` · Epic: `03-install-and-remove` · Size: L · Depends on: `02-catalog-in-the-service/04-catalog-endpoints`, `03-install-and-remove/01-view-door-reuses-identical`

## Read first

- `docs/modules/12-playbooks/playbook-install-and-use/brief.md`
- `/home/andres/Helios/titration/.claude/workflow/features/playbook-install-and-use/brief.md` (decisions 2, 6, 7, 8; "Contracts fixed here": Titration endpoints, Persistence, Logs)
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 20)
- `.agents/skills/backend/SKILL.md`
- `docs/decisions/0011-*.md` (every primary key starts with `organization_id`), `docs/decisions/0037-views-made-by-the-assistant.md` (point 6), the ADR written by `01-decision-and-authoring/01-adr`
- `/home/andres/Helios/titration/.claude/workflow/features/playbook-install-and-use/epics/02-catalog-in-the-service/tickets/04-catalog-endpoints/spec.md` and `03-requirements-checker/spec.md` (the catalog endpoints and the checker this ticket builds on), and the Playbooks code those tickets left in `services/titration` (the endpoints file, the application folder, the tests folder)
- `/home/andres/Helios/titration/.claude/workflow/features/playbook-install-and-use/epics/03-install-and-remove/tickets/01-view-door-reuses-identical/spec.md` and the door in `services/titration/Titration.Application/Analyses/CreateView/`
- `services/titration/Titration.Application/Analyses/Data/IViewWriter.cs`, `services/titration/Titration.Infrastructure/Hfs/HfsViewWriter.cs` (removing a view)
- The newest module, to imitate: `services/titration/Titration.Api/Tasks/TasksEndpoints.cs`, `Titration.Application/Tasks/`, `Titration.Infrastructure/Tasks/`, `Titration.Infrastructure/Database/Migrations/030_tasks.sql`, `Titration.Tests/Tasks/` (endpoint tests, handler tests, `TasksOpenApiTests.cs`)
- Persistence and concurrency tests to imitate: `services/titration/Titration.Tests/Analyses/PageAnalysesPersistenceTests.cs`, `ConcurrentBlockWritesPersistenceTests.cs`, `AnalysesMigrationsTests.cs`
- `services/titration/Titration.Application/Errors/` (how a rejection becomes 404, 409, 422, 502, 503 with `{ code, message, correlationId }`)
- `services/titration/playbooks-samples/example-lab-reports-by-status/` and `example-missing-data/`
- `services/titration/README.md` (the Playbooks section the earlier tickets wrote; "Errors"; the paragraph on `X-Organization-Id`)

## Requirement

Two commands, `InstallPlaybook` and `RemovePlaybook`, exactly as the brief's contracts name their endpoints and answers, and the `installed` state in the catalog reads.

`POST /playbooks/{id}/install` (no body), for the Organization of the request, in this order:
1. An id the catalog does not hold: 404, the same answer `GET /playbooks/{id}` gives.
2. Already installed: 409 `already-installed`.
3. The requirements are checked again fresh against HFS, never from a kept result. Any requirement missing: 409 `requirements-not-met`. The data could not be checked: 503 `requirements-unchecked`.
4. Every file in the playbook's `views/` is asked through the playbook way of the view door (ticket 01), one after another in file-name order. A name taken by a different view: 409 `view-name-taken`. Any other reason a view is not made (the door's `invalid-definition`, `no-data`, `not-answerable`, HFS not reachable): 502 `views-not-made`.
5. The row is written in `installed_playbooks` with the playbook's `version` and the time, and the answer is 200 with the playbook's detail, the body `GET /playbooks/{id}` gives: `state` `installed` and `installedAt`.

On any failure after step 4 began (a view refused, the row not written), every view **this** install created is removed again; a view it reused is left untouched; no row exists.

`DELETE /playbooks/{id}/install`: deletes the row and answers 204; 204 also when the playbook was not installed; 404 for an id the catalog does not hold. No view is removed or changed.

Catalog reads: `GET /playbooks` and `GET /playbooks/{id}` answer `state` `installed` for a playbook that has a row for the Organization of the request, and the detail carries `installedAt`.

## Acceptance

1. Given `example-lab-reports-by-status` not installed and its requirements met, when `POST /playbooks/example-lab-reports-by-status/install` is sent, then the answer is 200, its body has `id` `example-lab-reports-by-status`, `state` `installed` and `installedAt` (an instant ending in `Z`), and one row exists in `installed_playbooks` with that Organization, playbook id, the `version` of its `playbook.json` and that time.
2. After statement 1, `GET /playbooks/example-lab-reports-by-status` shows `state` `installed` and the same `installedAt`, and its item in `GET /playbooks` shows `state` `installed`; both at once, without `?fresh=true`.
3. After statement 1, every view named in the playbook's `views/` folder exists in the Organization's HFS, tagged `from-playbook`, and is listed by `GET /analyses/views`.
4. A second `POST` for the same playbook answers 409 with `code` `already-installed`; the row and the views are as they were.
5. `POST /playbooks/example-missing-data/install` answers 409 with `code` `requirements-not-met`; no row is written, none of its views exists in HFS, and its `state` stays `missing`.
6. When the data cannot be checked (HFS not reachable during the fresh check), the answer is 503 with `code` `requirements-unchecked`; no row, no view asked.
7. When the second of two views is refused as `name-taken` by the door, the answer is 409 with `code` `view-name-taken`, the first view (created by this install) is removed again, and no row exists.
8. When a view is refused for any other reason or HFS stops answering while the views are made, the answer is 502 with `code` `views-not-made`, every view this install created is removed, and no row exists.
9. When a view was reused (it existed with an identical definition) and a later view fails, the reused view still exists afterwards.
10. When the row cannot be written after the views were made (the database fails), the views this install created are removed and the answer is the service's database failure (503 `database_unavailable`).
11. Installing again after Remove, with the views still in HFS, answers 200: the views are reused, none is written again.
12. Several installs of the same playbook sent at once for one Organization: exactly one answers 200, every other answers 409 `already-installed`, exactly one row exists, and every view of the playbook exists once.
13. `DELETE /playbooks/example-lab-reports-by-status/install` on an installed playbook answers 204; the row is gone; `state` is `ready` again and `installedAt` is null; every view of the playbook still exists in HFS. The same request again answers 204.
14. `POST` and `DELETE` on `/playbooks/no-such-playbook/install` answer 404.
15. An install made in one Organization is not seen from another: with the header of another Organization the playbook's `state` is not `installed`, its `installedAt` is null, a `DELETE` there answers 204 and leaves the first Organization's row, and the other Organization can install the same playbook (its own row).
16. A request without `X-Organization-Id` answers 400, as every Organization-scoped endpoint of the service does.
17. One structured log line per install and one per remove carries the playbook id, the version, the Organization, the outcome (`installed`, `removed`, `not-installed` for a Remove that found nothing, or the rejection code), and the duration in milliseconds; never a requirement's data, a ViewDefinition or a row. A view that could not be removed after a failed install is one warning line with the Organization, the playbook id and the view name.
18. The OpenAPI document lists both operations with the ids `InstallPlaybook` and `RemovePlaybook` and every answer code above.

## Constraints

- The endpoint paths, status codes and codes are the brief's, verbatim. No other endpoint is added (`GET /playbooks/installed` and `GET /playbooks/{id}/guide` belong to epic 05).
- Persistence: one migration with the next free number at the time of implementation (039 unless another ticket took it), creating `installed_playbooks (organization_id text, playbook_id text, version text, installed_at timestamptz)`, all not null, primary key `(organization_id, playbook_id)` (ADR 0011). No other column, no other table. Everything stored is wiped on deploy: no backfill.
- Decision (analyst): `POST /playbooks/{id}/install` takes no body and no `Idempotency-Key`; a repeated install is answered by `already-installed`.
- Decision (analyst): which of `requirements-not-met` and `requirements-unchecked` is answered follows the one rule the catalog already uses for `state` from the same fresh check: what the catalog would call `missing` is 409 `requirements-not-met`, what it would call `unchecked` is 503 `requirements-unchecked`. The fresh result replaces whatever the catalog keeps, as `GET /playbooks?fresh=true` does.
- Decision (analyst): an installed playbook reads `installed` whatever its requirements say today; `missingCount` and each requirement's own `state` keep being answered as the catalog works them out. `installedAt` is present and null when the playbook is not installed.
- Decision (analyst): installs and removes of one Organization take turns inside the service (titration runs as one instance, the premise the view door's turns already rest on), so two installs never make or remove views at the same time; the primary key is the last guard and a second writer that meets it answers `already-installed`.
- Decision (analyst): removing the views of a failed install goes through the view door's folder (`Application/Analyses/CreateView`), not from the Playbooks code straight to HFS, so the door stays the one place that writes views (ADR 0037 point 6). A removed view makes the kept list of views of the Organization be forgotten, so `GET /analyses/views` no longer lists it. When a removal itself fails, the install still answers its original failure and the warning line of statement 17 is written.
- Decision (analyst): log event names are `playbook.install` and `playbook.remove`.
- Decision (analyst): a row whose playbook the catalog no longer holds is ignored by every read; nothing cleans it.
- The requirements check goes through the checker's interface of `02-catalog-in-the-service/03-requirements-checker`; views go only through the playbook way of ticket 01. The Playbooks code never calls HFS by itself.
- CQRS: one handler per command, named `InstallPlaybook` and `RemovePlaybook`; dependencies point inwards; the endpoints stay thin.
- Organization scoping on every read and write, with the test of statement 15.
- Vocabulary of rule 9: Assistant, Conversation, Organization; never "chat", "tenant", "mapping", "import", "sync", in code, messages, logs and the README.
- Structured logs without protected health information and without secrets.
- Tests live in `services/titration/Titration.Tests/Playbooks/` in classes whose names start with `InstallPlaybook` or `RemovePlaybook` (the validation finds them by those names); the tests against PostgreSQL (the migration, statements 1, 10, 12, 13, 15) use the test containers the other persistence tests use, and the tests load the samples folder through `Playbooks:SamplesPath`.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The Playbooks page and its Install and Remove controls (epic 04); the web's generated types are regenerated there.
- What the Assistant reads of an installed playbook, `GET /playbooks/installed`, `GET /playbooks/{id}/guide`, `analyses.origin_version` and the playbook origin of an analysis (epic 05).
- Deleting or changing a view on Remove; warning about saved analyses on Remove (pending row 226).
- Who may install (pending row 234): every request with a valid Organization may.
- A newer version of an installed playbook (`playbook-update`); the row keeps the version it was installed with.
- A requirements check inside HFS (titration#463, hfs#3014).
- Any change to the samples or to the playbook format.

## Definition of done

- Tests for every acceptance statement pass (statements 6 to 10 with the door and the checker replaced by test doubles; 1, 12, 13 and 15 against PostgreSQL) and the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- `services/titration/README.md` describes both endpoints with their answers and codes, the `installed_playbooks` table, what a failed install leaves (nothing), that Remove leaves the views, and the two log lines.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
