# Analysis runs

Slug: `analysis-runs` · Created: 2026-10-22 · Branch: `feat/analysis-runs` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/analysis-runs`

## Request

`/analyze analysis-runs`: the feature brief `docs/modules/02-analysis/analysis-runs/brief.md`. An analysis runs for real: Run and Run block execute query, compute (`output()`), chart and measure blocks over the hospital's data; stale, running and error states; the source line under every result; parameters edited in place; the Runs segment with list, detail, Re-run and download; the schedule line and the runs it fires; the "For your parameters" profile of each view; pseudonyms in results. Home reads real runs.

## Understanding

Today the analysis pages show stored sample outputs and Run is a disabled button. When this is done, the person presses Run and the service executes the blocks in order against the views held in HFS (the FHIR server), records a run with everything it executed and produced, and the page follows the run as it goes. Every result says which run produced it. Runs lists every run by when it ran; a run can be repeated exactly and its outputs downloaded as CSV. Scheduled runs fire on time for published analyses and Home lists the failed and the upcoming ones. The Data segment lists the views that exist in HFS and profiles them for the analysis's parameters. Nothing is simulated: views and data come from HFS, Python runs in an isolated runtime, and anything without a mechanism yet stays absent or disabled with a hint.

## Scope

In:
- HFS as the `hfs` resource of the Aspire apphost; `services/titration` talks to it through one adapter (`IAnalysisDataSource`); the web never talks to HFS.
- The Data segment lists the views HFS holds for the Organization (ViewDefinitions and SQL views), their columns, three sample rows and the row count; the seeded view catalog of `analysis-workbook` is retired.
- A development-only CLI, `packages/fhir-load`, that generates a deterministic Northgate TPAD bundle (and the TPAD views) and loads any bundle into HFS. Not part of the product or the deployment.
- A runs table that is also the work queue; a hosted worker that claims, executes and records runs; a sweep that fails interrupted runs; ADR 0019.
- Query blocks run their SQL in HFS with the analysis's parameters bound; compute and measure blocks run Python with pandas in an isolated runtime behind `IAnalysisCompute`; chart blocks validate their `ChartSpec` against the same schema the web uses.
- Run and Run block in the Editor, sending the code on screen; parameters edited in place on the views line; "Parameters changed" on every result-bearing block; running rows with elapsed time and dimmed results; several outputs behind a segmented control; the source line; the error state with Show details.
- The Runs segment: list by time with trigger and outcome, filters All / Failed / Previews, detail with the facts list, outputs, Re-run and Download CSV; the schedule line at the foot.
- Seeded schedules for two published analyses; the loop fires them; Home's Needs you and Coming up read runs and schedules.
- The "For your parameters" profile and Break down by this; the provider-name scope as typed configuration with the default "pseudonyms"; dark theme on the new screens.

Out:
- Quick fix and Fix with assistant on an error block (pending row 16, `analysis-assistant`).
- Changing the schedule (`analysis-schedule-and-activity`, pending row 15): Change is disabled with a hint.
- Compare, rows behind a number (`analysis-compare-and-drill`), Pin to a report (Report): disabled with hints.
- Saving code or versions (`analysis-versions`): code edits stay in the browser.
- Authentication and real identity towards HFS; tenants beyond the Organization header (later).
- Live streaming of a run (no SSE): the council verdict, reopen conditions in the council file.
- Preview runs by the Assistant (`analysis-assistant`): the Previews filter shows 0.
- The holiday-week mark and view-specific headline counts (Discharges, Tests) in the profile: pending row 99.

## Decisions from the briefing

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | Where does block SQL run? | In HFS, through `$sql-run`, behind an adapter in `services/titration`. Web → service → HFS, never the web to HFS. HFS runs as a container in the Aspire apphost. | HFS already implements SQL-on-FHIR and parameterised SQL; the dialect HFS exposes (SQLite today) is the dialect of block SQL, which the adapter cannot translate |
| 2 | Where do views and data come from? | Only from HFS; the product loads nothing. Views are listed live; the seeded catalog goes. Test data is loaded by the dev-only CLI `packages/fhir-load`, centred on TPAD, so colleagues can replicate it; the real path is Sources → Transforms → HFS | Nothing simulated inside the product; what has no mechanism stays absent |
| 3 | What happens to edited code? | Nothing is saved. Run and Run block send the code on screen; the run records the code it executed per block. The editor shows "Code is not saved yet · Save version arrives later" while editing; the row keeps "Unsaved changes" | Saving belongs to `analysis-versions`; the run record keeps the truth about what produced each result |
| 4 | Which blocks say "Parameters changed"? | Every result-bearing block (query, compute, chart, measure) whose result was produced with other parameters than the analysis has now; never commentary | Never lies; no code analysis |
| 5 | Blocks after a failing block? | The run stops. Later blocks keep their previous result and source line; the run detail lists them as "Not run · stopped after block N failed" | Order matters (compute reads query); no dependency analysis |
| 6 | How does a run execute in the background and how does the web follow it? | Council verdict (`council/2026-10-22-background-run-execution.md`): the runs table is the queue, a hosted worker claims with `FOR UPDATE SKIP LOCKED`, executes outside the loop, writes outputs per block and a lease equal to the step's deadline, guards every write with `status = 'running'`; a sweep fails lapsed runs as "Interrupted"; nothing replays; the web re-reads the run once per second while active, paused when the tab is hidden; no SSE. Per-block safety ceilings are typed configuration (compute 10 minutes by default; SQL is bounded by HFS) | Robust across restarts and instances, no new dependency, same loop shape as `DatabaseRecovery` |
| 7 | Identity towards HFS? | None now: HFS is a private dependency of Titration; the adapter sends the Organization as `X-Tenant-ID` because the caller context already has it. ADR 0019 amends ADR 0014 item 3 | No roles, no auth, tenants later |
| 8 | Re-run: original or current parameters? | Re-run repeats that run exactly: same parameters, version and code; a new run named by now, trigger "person". Run in the head runs what is on screen | Never lie: the word promises the same thing |
| 9 | Does a schedule fire without a published version? | It fires only when the analysis's existing `lifecycle` field is `published`; it runs the stored code and records the analysis's version. `analysis-versions` owns moving the field later | The field exists; no mechanism invented |
| 10 | When does Home's "Run failed" row clear? | It shows while the most recent finished run of an analysis with a schedule failed and was triggered by the schedule; it clears when a later run of that analysis finishes ok (schedule, Re-run or Run). No manual dismiss | Looking is not fixing; recorded as the Analysis answer to pending row 3 |
| 11 | What does the profile show? | Only what any view can give: Rows, Weeks, weekly bars, "What stands out" (the emptiest column), the columns table with fill, most common value and Break down by this. Discharges, Tests and the holiday mark are not built (pending row 99) | Nothing hard-coded for TPAD |
| 12 | Python inside a block? | pandas: `ctx.read()` returns a DataFrame, `output()` accepts DataFrames, dicts and numbers. Own image `titration-analysis-runtime` and own binding, same supervisor as Transforms, behind `IAnalysisCompute` with a conformance suite so the local container adapter is swapped for the future execution service by changing the adapter | ADR 0017's seam; the language is the only thing the external service must honour |

Givens stated, not asked: PostgreSQL migrations and the Northgate seed (workbook decisions 1, 5, 6); no roles (decision 2 and pending row 97); the OpenAPI contract (ADR 0015); `@helios/ui` draws everything; `ChartSpec` v1 (ADR 0012); Download is CSV (`Runs.dc.html`); the run detail head is the `.tn-facts` list, never RunMeta; "data as of" is approximated by the adapter from the newest `lastUpdated` of the resource types the views read, recorded at run start; the provider-name scope has one exercisable path because the data carries pseudonyms only; rule 12 logging with Organization, analysis and run ids; the Unavailable state of the brief when the service is down and a "Data is not available" hint on Run when HFS is down.

## Contract (shared by the tickets)

Headers: `X-Organization-Id: northgate-health` on every request. Validation ports: PostgreSQL 5486, HFS 5171, titration 5162, web 5184. Aspire: `hfs` on 5170.

- `GET /health` adds `"hfs": "ready" | "unavailable"` next to `database`, and `"runs": { "workerLastTickAt": <instant>, "oldestQueuedAgeSeconds": <number> }` once the worker exists.
- `GET /analyses/{id}/views` lists the views HFS holds: `{ name, description, builtFrom, rowCount, dataAsOf, columns: [{ name, type, meaning }] }`; `GET /analyses/{id}/views/{name}/sample-rows` answers three rows; `GET /analyses/{id}/views/{name}/profile` answers the profile (epic 06). When HFS is unavailable these answer 503 `hfs_unavailable`.
- `PUT /analyses/{id}/parameters` body `{ periodStart, periodEnd, serviceLine }` saves at once and answers the analysis.
- `POST /analyses/{id}/runs` with `Idempotency-Key`, body `{ "blockId"?: <id>, "blocks"?: [{ "id", "code" }] }` (blocks override the code of those blocks for this run; `blockId` runs one block), answers 202 with the run; 409 `run_in_progress` when a run of that analysis is queued or running; 503 `hfs_unavailable` when HFS is down.
- `POST /analyses/{id}/runs/{runId}/re-run` with `Idempotency-Key` answers 202 with the new run.
- `GET /analyses/{id}/runs` answers `{ items: [run summary], schedule: { weekday, time, timeZone, nextFireAt } | null }`; `GET /analyses/{id}/runs/{runId}` answers the run; `GET /analyses/{id}/runs/{runId}/outputs/{name}/csv` answers `text/csv`.
- Run: `{ id, kind: "analysis" | "block", status: "queued" | "running" | "ok" | "failed", trigger: "schedule" | "person", triggeredBy, queuedAt, startedAt, finishedAt, durationMs, version, parameters: { periodStart, periodEnd, serviceLine }, dataAsOf, reason, blocks: [{ blockId, position, title, status: "queued" | "running" | "ok" | "failed" | "not_run", code, startedAt, finishedAt, elapsedMs, rowCount, reason, details }], outputs: [{ blockId, name, kind: "table" | "chart" | "measures", title, payload }] }`. Times are instants; the response carries the Organization's zone the way Home does.
- Each block of `GET /analyses/{id}` carries `result: { runId, ranAt, version, dataAsOf, parametersChanged: boolean, outputs: [...] } | null`, from the latest finished run that produced that block.
- Stable reasons: `Interrupted`, `Timed out after N s`, `View <name> is not available`, `Data is not available`, `Not run · stopped after block N failed`, and HFS's statement message for SQL errors (never a stack trace).

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `apphost/` | The `hfs` container resource | `apphost/README.md`, `.agents/skills/aspire-apphost/SKILL.md` |
| `services/titration` | HFS adapter, views, runs schema, worker, execution, schedules, profile, Home reads | `services/titration/README.md`, `.agents/skills/backend/SKILL.md`, `docs/decisions/0005-cqrs-and-clean-boundaries.md`, `0011-postgresql-for-service-persistence.md`, `0014-titration-service.md`, `0017-transform-python-execution.md`, `services/titration/Titration.Infrastructure/Transforms/README.md` |
| `packages/fhir-load` | Dev-only generator and loader | `.agents/skills/repo-hygiene/SKILL.md`, `F:/Helios/hfs/README.md`, `F:/Helios/hfs/crates/rest/README.md` |
| `packages/ui` | The facts list for the run detail, the chart schema file, any fidelity gap | `.agents/skills/ui/SKILL.md`, `packages/ui/src/components/` |
| `apps/web` | Run, parameters, results, Runs segment, Data segment, profile, Home | `apps/web/README.md`, `docs/design/modules/02-analysis/brief.md`, `docs/design/mockups/analysis/*.dc.html` |
| `docs/` | ADR 0019, pending rows, feature status | `docs/decisions/README.md`, `docs/design/05-pending.md` |

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-hfs-and-views` | HFS in Aspire, the adapter, views from HFS in the Data segment, the dev CLI with the TPAD bundle | 4 |
| `02-run-engine` | ADR 0019, runs schema, the worker, query / compute / chart / measure execution, Run and Run block handlers | 6 |
| `03-run-in-the-editor` | Parameters in place, Run and progress, results and source line, the error state | 4 |
| `04-runs-segment` | Runs list and detail API, the pages, Re-run and Download CSV | 3 |
| `05-schedule-and-home` | Seeded schedules fired by the loop; Home reads runs | 2 |
| `06-profile-and-pseudonyms` | The view profile, Break down by this, the pseudonym scope and dark | 3 |

## Design gaps recorded

Rows 98 to 105 of `docs/design/05-pending.md` (committed on `feat/analysis-runs`): Data segment states when HFS has no views or is unavailable (98); view-specific headline counts and the holiday mark in the profile (99); run detail items with no mechanism yet: Value set, used-by report, Compare, Pin to a report (100); the Analysis answer to row 3 (101); blocks run with unsaved code and the editor hint (102); "Parameters changed" on every result-bearing block (103); the Previews filter shows 0 until the Assistant previews (104); the "Not run · stopped after block N failed" rows in the run detail (105).

## Open questions

None. The briefing does not end with open questions.
