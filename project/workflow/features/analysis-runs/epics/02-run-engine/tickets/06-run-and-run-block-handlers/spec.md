# Ticket 06 · Run and Run block handlers

Feature: `analysis-runs` · Epic: `02-run-engine` · Size: M · Depends on: `02-run-engine/05-compute-chart-and-measure-blocks`

## Read first

- `docs/modules/02-analysis/analysis-runs/brief.md` (Contracts and data: run analysis, run block, get run)
- `docs/design/modules/02-analysis/brief.md`, "Agent interactions" table (action names: Run, Run block)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-runs/brief.md`, Decisions 3, 6, 8 and the Contract section
- `docs/decisions/0005-cqrs-and-clean-boundaries.md`, `0014-titration-service.md` (item 8, `Idempotency-Key`), `0015-openapi-contract-titration-web.md`, `0019-analysis-runs-execution.md`
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `services/titration/Titration.Application/Commanding/CommandDispatcher.cs` (idempotency replay; the key is recorded after the handler, so the unique index is the real guard), `Titration.Application/Analyses/AddBlock/` (a command with idempotency as the example), `Titration.Api/Analyses/AnalysesEndpoints.cs`, `Titration.Api/Errors/RequestRejectionFilter.cs`
- `services/titration/Titration.Application/Analyses/Runs/` (tickets 01 to 05)

## Requirement

Runs are created and read through the API:

- Command `RunAnalysis` (`POST /analyses/{id}/runs`, `Idempotency-Key` required, body `{ "blocks"?: [{ "id", "code" }] }`): validates the analysis exists in the Organization; builds the run (`kind` `analysis`, `trigger` `person`, `triggered_by` = the caller context's actor name, `version` = the analysis's version, `parameters` = the analysis's current period and service line) and one run block per block in position order with the stored code, replaced by the body's code for the ids it names (an unknown id → 422 `block_not_found`); inserts it `queued` in one transaction. The partial unique index makes a second active run fail: map the violation to 409 `{ code: "run_in_progress", message: "A run is already in progress" }`. Replaying the same `Idempotency-Key` answers the same run (202). Answers 202 with the run DTO. When `/health` says HFS is unavailable, answers 503 `hfs_unavailable` without creating a run.
- Command `RunBlock` (same endpoint with `"blockId"` in the body): `kind` `block`, one run block (that block, with the body's code when given); its `ctx.read` and `ctx.output` names resolve against the analysis's latest finished outputs (ticket 05 already supports it). Same rules otherwise.
- Query `GetRun` (`GET /analyses/{id}/runs/{runId}`): the run DTO of the Contract section: status, trigger, times, `durationMs`, version, parameters, `dataAsOf`, reason, blocks (with `code`, status, times, `elapsedMs`, `rowCount`, reason, `details`), outputs with payloads; 404 `run_not_found` in another Organization or unknown id. Times are instants; the response carries the Organization zone the way Home's responses do (`observedAt`, zone).
- `GetAnalysis` keeps answering block results from the latest finished runs (ticket 01); after a Run block only that block's `result` changes.
- OpenAPI names: `RunAnalysis`, `RunBlock`, `GetRun`; schemas `Run`, `RunBlock`, `RunOutput`, `RunParameters`.
- Logging: one line per created run (Organization, analysis, run, kind, trigger, block count); never the code.

## Acceptance

1. Given the TPAD data and the runtime image, when `POST /analyses/tests-pending-at-discharge/runs` with a new `Idempotency-Key` and body `{}`, then 202 with `status` `queued`, `kind` `analysis`, `trigger` `person`, non-empty `triggeredBy`, `version` `v1.2.0`, `parameters.periodStart` `2026-07-01`, nine `blocks` each with `code`; polling `GET …/runs/{id}` reaches `ok` within 3 minutes with the outputs of ticket 05's acceptance 1.
2. Given a run active, when a second POST with another key arrives, then 409 `run_in_progress`; when the first POST is replayed with its key, then 202 with the same run id.
3. Given body `{"blocks":[{"id":"tests-pending-at-discharge-b2","code":"select collected_ts from v_pending_at_discharge"}]}`, then the run's block 2 `code` is that text and the run ends `failed` with block 2's reason mentioning `collected_ts`.
4. Given body `{"blockId":"tests-pending-at-discharge-b3"}` after a finished ok run, then 202 with `kind` `block` and one block; when finished, `GET /analyses/tests-pending-at-discharge` shows block 3's `result.runId` equal to this run and block 2's `result.runId` equal to the earlier run.
5. Given `GET …/runs/run_nope`, then 404 `run_not_found`; given the header `X-Organization-Id: other-org`, then 404 for an existing run id.
6. Given HFS stopped, then POST answers 503 `hfs_unavailable` and no run row is created.

## Constraints

- Handlers never call each other; `RunAnalysis` and `RunBlock` are two commands sharing a small run-building service inside Application.
- Validation at the edge with stable codes and plain messages; vocabulary of rule 9.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Listing runs, Re-run, download (epic 04); pages (epic 03); schedules (epic 05).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass: handler tests through the dispatcher with in-memory ports (building the run, code overrides, 409 mapping, block run), endpoint tests with `WebApplicationFactory` (202 shape, replay, 404, 503), OpenAPI test naming the operations.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
