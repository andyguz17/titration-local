# Ticket 03 · Library handlers

Feature: `analysis-workbook` · Epic: `01-analyses-service` · Size: M · Depends on: `01-analyses-service/02-schema-and-seed`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `docs/decisions/0005-cqrs-clean-boundaries.md`, `docs/decisions/0014-titration-service.md` (pipeline, errors, idempotency key), `docs/decisions/0015-openapi-contract-titration-web.md`
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-workbook/brief.md`, section Contract
- `services/titration/Titration.Application/Home/` and `Querying/` (query dispatcher, handler registration), `Titration.Api/Home/HomeEndpoints.cs`, `Titration.Api/OpenApi/`, `Titration.Tests/Home/`
- `services/titration/Titration.Domain/Analyses/` and `migrations/` (previous ticket)

## Requirement

The library part of the Analyses feature, named after the actions: queries `ListFolders` and `ListAnalysesInFolder`, commands `CreateFolder` and `MoveAnalysis`, each with its handler in `Titration.Application/Analyses/<Action>/`, its Npgsql reader or writer in `Titration.Infrastructure/Analyses/`, and its minimal API endpoint in `Titration.Api/Analyses/AnalysesEndpoints.cs` mapped under `/analyses` with `WithName` equal to the operation id. Since the dispatcher only knows queries today, add the command side (`ICommand`, `ICommandHandler`, dispatch) in `Titration.Application/Commanding/` following the query dispatcher's shape; handlers never call each other.

- `GET /analyses/folders` answers `{ items: Folder[] }`: `unsorted` first (name "Unsorted", `analysisCount` the analyses with no folder, `keptBy` null, `usedBy` zeros), then the folders by name; `keptBy` is the owner of most analyses in the folder (ties: the earliest created), `usedBy` the sample counts stored on the folder.
- `POST /analyses/folders` with `{ name }` creates a folder; blank or duplicate name (same Organization, case-insensitive) answers 400 `validation-failed` with `message` "A folder with this name exists" or "Name is required".
- `GET /analyses?folder=<id>` answers `{ items: AnalysisSummary[] }` by `updatedAt` descending; `clinicalDrafts` counts blocks whose `draft_state` is not null; unknown folder 404 `folder-not-found`; missing `folder` answers 400 `validation-failed`.
- `POST /analyses/{id}/move` with `{ folderId }` sets the folder (`unsorted` clears it), bumps `updatedAt`, answers the summary; 404 `analysis-not-found` or `folder-not-found`.
- Idempotency: `POST` commands that create (`CreateFolder` here; the later tickets reuse it) require the `Idempotency-Key` header; missing answers 400 `idempotency-key-required`; a key seen before for the same operation and Organization answers 200 with the resource it created, from `idempotency_keys`. The check lives in one place (the command pipeline or an endpoint filter), not in each handler.
- Without a configured or reachable database every `/analyses` endpoint answers 503 `database-unavailable` through the shared mechanism of ticket 01.
- OpenAPI: the schemas `Folder` and `AnalysisSummary` and the four operations appear in `openapi/titration.json` with the names of the Contract; `pnpm --filter @titration/titration build` regenerates it.
- README: the Endpoints paragraph lists the four.

## Acceptance

1. Given the seed, when `GET /analyses/folders`, then six items in the order Unsorted, Antimicrobial stewardship, Emergency department, Pending at discharge, Point of care, Readmissions, with `analysisCount` 2, 1, 1, 5, 1, 1 and `Pending at discharge` carrying `keptBy` "Maya Okafor" and `usedBy` `{ reports: 2, hooks: 1 }`.
2. Given the seed, when `GET /analyses?folder=<id of Pending at discharge>`, then five items, `Tests Pending at Discharge` first with `lifecycle` `published`, `version` "v1.2.0", `owner` "Maya Okafor", `clinicalDrafts` 1.
3. Given a new `Idempotency-Key`, when `POST /analyses/folders` `{ "name": "Quality" }`, then 201 with the folder and a new `GET /analyses/folders` lists seven; the same request again answers 200 with the same id; the same name with a new key answers 400 `validation-failed`; no key answers 400 `idempotency-key-required`.
4. Given `Weekend discharges` in Unsorted, when `POST /analyses/{id}/move` `{ "folderId": "<Quality>" }`, then 200, `folderId` is Quality, Unsorted's count is 1 and Quality's is 1; moving to `unsorted` reverses it.
5. Given no database, when any of the four is called, then 503 `database-unavailable`.

## Constraints

- From ticket 02: `idempotency_keys` (migration 0001) has no body hash. Do not edit 0001; if the mechanism needs more columns, add them in a new migration `0003_...sql`.
- One handler per action, named as in the Contract; organized by feature; validation at the edge with stable codes; every query scoped to the Organization (ADR 0005, 0014).
- Errors as `{ code, message, correlationId }`; enums kebab-case; times ISO 8601 UTC.
- Operation ids and schema names exactly as the Contract (the web generates types from them).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Rename or delete folder (not in the brief's scope).
- `GetAnalysis` and creation (next ticket); blocks; views.
- Any web change.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass: handler tests with in-memory fakes for ordering, `keptBy`, validation and idempotency; endpoint tests with `WebApplicationFactory` for the status codes and shapes; an OpenAPI document test listing the four operation ids.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
