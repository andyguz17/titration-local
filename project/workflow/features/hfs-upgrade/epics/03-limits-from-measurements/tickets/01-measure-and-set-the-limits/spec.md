# Ticket 01 · Measure and set the limits

Feature: `hfs-upgrade` · Epic: `03-limits-from-measurements` · Size: M · Depends on: `01-hfs-0-2-10-in-both-stacks/02-compose-health-without-a-shell`, `02-a-query-out-of-time-says-so/01-recognise-the-timeout-answer`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/hfs-upgrade/brief.md` (decisions 2, 5, 6, 7 and the section on what changed in HFS)
- `/home/andres/Helios/titration/.claude/workflow/features/hfs-upgrade/epics/03-limits-from-measurements/epic.md` (Start: the exact commands and the project name)
- `AGENTS.md` (rules 1, 2, 4, 13)
- `infra/compose/compose.yaml`: the `hfs` service's environment (the four limits and their comments), `Hfs__TimeoutSeconds` of `titration`, the `mcp` service's environment, the `seed` service
- `infra/compose/seed/load.sh` lines 36-47 (`max_time`)
- `infra/compose/README.md` lines 53-55 (the paragraphs that explain the limits) and "Load HFS"
- `services/titration/README.md` (the `Hfs__TimeoutSeconds` row), `services/mcp/README.md` line 26
- Issue #244 (`gh issue view 244`)

## Requirement

Measure, on the feature's Compose stack running HFS 0.2.10 on PostgreSQL with the dataset the seed loads, how long HFS needs for the reads Titration makes, and set the limits from that.

**Measure.** Start the stack on empty volumes and run the seed, as in the epic's Start, with the four HFS limits still at their raised values. Then, through the web's port, with `X-Organization-Id: northgate-health`:

1. `GET /api/titration/analyses/views` gives the views.
2. For every view, time `GET /api/titration/analyses/views/{id}/sample` and `GET /api/titration/analyses/views/{id}/facts`, one request at a time, three passes over all the views. Keep, per view, the slowest of the three for each read and the row count the facts give.
3. Note how long the seed took (`seed: done · … · Ns`) and whether HFS's log has any `statement timeout`.

`S` is the slowest single read of the whole measurement, in seconds. `L` is the largest row count of any view.

**Set.** One value `T` governs the three time limits of HFS:

- If `S` is at most 15: `T` is HFS's default of 30. Remove `HFS_REQUEST_TIMEOUT`, `HFS_SOF_SQLQUERY_TIMEOUT_SECS` and `HFS_PG_STATEMENT_TIMEOUT_MS` from the `hfs` service, and `Hfs__TimeoutSeconds` from `titration` (its default is 35).
- Otherwise: `T` is twice `S`, rounded up to the next multiple of 10. Set `HFS_REQUEST_TIMEOUT` and `HFS_SOF_SQLQUERY_TIMEOUT_SECS` to `T`, `HFS_PG_STATEMENT_TIMEOUT_MS` to `T` × 1000, and titration's `Hfs__TimeoutSeconds` to `T` + 10.
- The seed's limit for one request (`max_time` in `load.sh`) and the `mcp` service's `Hfs__TimeoutSeconds` take the same number as titration's: 35 when `T` is 30, otherwise `T` + 10.
- Rows per view: if `L` is at most 500,000, remove `HFS_SOF_SQLQUERY_MAX_SOURCE_ROWS_PER_VD` (HFS's default is 1,000,000). Otherwise it stays at 2,000,000.

**Prove.** Remove the volumes, start the stack again with the final values and run the seed again. The seed must end with `seed: done`, HFS's log must hold no `statement timeout`, and every view's sample and facts must answer 200. If the seed fails only because a statement of the load ran past the statement limit, `HFS_PG_STATEMENT_TIMEOUT_MS` alone goes back to 300000, the proof is run again, and the README says so with the log line that showed it.

**Write down.** `infra/compose/README.md` replaces the paragraph that explains the four raised limits with a section "HFS limits" that holds: the date, the HFS version, the dataset and its size, the host (CPU count and memory), the seed's duration; a table of the measurement with one row per view (rows, slowest sample, slowest facts); and a table of the limits with one row per setting (`HFS_REQUEST_TIMEOUT`, `HFS_SOF_SQLQUERY_TIMEOUT_SECS`, `HFS_PG_STATEMENT_TIMEOUT_MS`, `HFS_SOF_SQLQUERY_MAX_SOURCE_ROWS_PER_VD`, titration's `Hfs__TimeoutSeconds`, the seed's limit per request, the MCP's `Hfs__TimeoutSeconds`): its value, or "HFS default (30 s)" and the like when it is not set, and the reason in a few words. The comments in `compose.yaml` and `load.sh`, and the rows of the titration and MCP READMEs that quote these values, say the same.

## Acceptance

1. Given the final `compose.yaml`, when `docker compose config` is read, then each of the four HFS limits either is absent (HFS's default) or has the value the README's "HFS limits" table gives it, and the same holds for titration's and the MCP's `Hfs__TimeoutSeconds`.
2. Given the limits, then titration's, the seed's and the MCP's wait for HFS are each above HFS's own limit for a request by 5 seconds (default case) or 10 seconds.
3. Given the stack seeded on empty volumes with the final values, when each view's sample and facts are read once, then every one answers 200 in less than `T` seconds.
4. Given that same run, then the seed's output ends with `seed: done` and HFS's log holds no `statement timeout`.
5. Given `infra/compose/README.md`, then the "HFS limits" section exists with both tables, names HFS 0.2.10, and no sentence still says the limits are raised to 300 seconds unless a limit really is 300.
6. Given the report, then it states `S`, `L`, `T`, the two seed durations and the host, so the pull request can quote them and close #244.

## Constraints

- No number without a measurement behind it: every value set comes from the rule above and the README shows the measurement.
- The measurement runs one request at a time so the numbers are not inflated by HFS building several views at once.
- `HFS_SOF_SQLQUERY_MAX_ROWS` (100001) is not touched: it pairs with `AnalysisRuns__MaxOutputRows`.
- The Aspire apphost's HFS keeps HFS's defaults.
- The Compose project is `titration-hfs-upgrade` with `WEB_PORT=5480`; nothing uses another project's containers, volumes or ports, and the project is removed with `down -v` when the ticket ends. The `.env` is never committed.
- The 2026-11-17 measurement paragraph of the README (TPAD v6 on HFS 0.2.8) is a dated record and stays.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- `ViewCountsAtATime`, the kept data profile and shape (#450), MCP's `Titration:TimeoutSeconds`.
- Changing the views, the dataset or the seed's steps.
- A release or a deploy.

## Definition of done

- `docker compose -f infra/compose/compose.yaml config -q` is clean; `sh -n infra/compose/seed/load.sh` is clean.
- The proof run was made with the final values, and the stack was removed with `down -v` afterwards.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched and the numbers of acceptance 6.
