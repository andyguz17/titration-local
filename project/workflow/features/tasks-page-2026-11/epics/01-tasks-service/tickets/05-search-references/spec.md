# Ticket 05 · Search things a task can point at

Feature: `tasks-page` · Epic: `01-tasks-service` · Size: M · Depends on: `01-tasks-service/01-store-create-get`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/tasks-page/brief.md`, section "Contract", row `SearchTaskReferences`, and decisions 3 and 7
- The Tasks feature folder in `services/titration` (ticket 01)
- How the service already lists its things by name: `services/titration/Titration.Application/Analyses/`, `Titration.Application/Transforms/`, `Titration.Application/Sources/` and their readers in `Titration.Infrastructure/`

## Requirement

`SearchTaskReferences` (`GET /tasks/references?q=`): the things of the Organization whose name contains the text, case-insensitive, as `{ items: [ { kind, id, label } ] }`. Kinds, in this order: `analysis`, `transform`, `source`; inside a kind, by name. `label` is the name the thing shows in its own list; `id` is the id its own page opens with. A blank or absent `q` gives no items. Every match is returned; there is no cap. The Tasks feature reads the other features through their existing readers or queries; it does not copy their tables or their data, and it does not return links (the web builds them).

A thing that is added to the product later (reports, hooks) joins this search in its own feature; nothing is reserved for it here.

## Acceptance

1. With an analysis named N in the Organization, a `q` taken from the middle of N in another letter case returns an item `{ "kind": "analysis", "id": <its id>, "label": N }`.
2. The same holds for a transform (`transform`) and a source (`source`) that exist.
3. A text shared by an analysis and a transform returns the analysis before the transform.
4. A blank `q` and a `q` nothing contains return `{ "items": [] }` with 200.
5. Another Organization gets none of these things.
6. The path `/tasks/references` is not read as a task id: it never answers `task-not-found`.
7. The OpenAPI document names `SearchTaskReferences`.

## Constraints

- One query handler, scoped to the Organization. Logs carry the Organization, the person id and the number of matches, never the text.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- CDS hooks (another service), reports (not built), pages (the web knows them).
- A search index, ranking, paging or a cap.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
