# Council · Background execution of analysis runs

Decision: how does `services/titration` execute an analysis run in the background (SQL blocks through an HFS SQL-on-FHIR adapter, Python compute through the ADR 0017 container runner) so that no run is lost or left orphaned, the mechanism is easy to maintain, and the web learns about progress?

Fixed conditions: the Run request answers at once with the run id; one run at a time per analysis; the service may restart mid-run and no run may stay "running" forever; scheduled runs (a schedule per analysis, "every Monday at 06:00, America/Chicago") use the same mechanism; PostgreSQL is the only database (ADR 0011); no new dependency, runtime or port without a stated reason (ADR 0017 rejected a separate executor for Transforms); the web's HTTP client already supports SSE streams (ADR 0018 uses them); the service is one process today but must not assume it stays one.

Binds: `docs/decisions/0005-cqrs-and-clean-boundaries.md`, `0011-postgresql-for-service-persistence.md`, `0014-titration-service.md` (item 4: retained run outputs are titration's), `0017-transform-python-execution.md` (single asynchronous execution operation, no public start/poll/kill), `0018-assistant-contract.md` (SSE precedent); `docs/modules/02-analysis/analysis-runs/brief.md` (States: Loading, Error, Unavailable; Contracts and data); `docs/reference/10-execution-engine.md` (suggests a `jobs` table with `FOR UPDATE SKIP LOCKED`).

Options: (1) a `analysis_jobs`/runs table in PostgreSQL claimed with `FOR UPDATE SKIP LOCKED` by a hosted worker (`BackgroundService`) inside the service, heartbeats, recovery of stale runs at start-up, SSE progress with reconnection that re-reads run state; (2) in-process execution with an in-memory channel and SSE, no jobs table, runs marked failed at start-up if left running; (3) an external queue or a separate execution service.

Lands in: `services/titration` (Application `Analyses/Runs/*` handlers, Infrastructure hosted worker and Npgsql run store, Api SSE endpoint), `apps/web` (run store and SSE subscription), `apphost/` unchanged.

Read: `services/titration/Titration.Infrastructure/Database/DatabaseRecovery.cs` (existing BackgroundService precedent), `services/titration/Titration.Infrastructure/Database/ProductDatabase.cs`, `services/titration/Titration.Application/Transforms/Execution/ExecutionContract.cs`, `services/titration/Titration.Infrastructure/Transforms/README.md` (runner limits), `apps/web/src/services/http/client.ts` (SSE `stream`).

## Positions

### Simplicity

Recommendation: Option 1 cut to its core. The `analysis_runs` table the brief needs anyway is the queue, claimed with one `FOR UPDATE SKIP LOCKED` update by a `BackgroundService` loop. No jobs table, heartbeat timer, start-up recovery or SSE: the web re-reads `GET /analyses/{id}/runs/{runId}` each second while the run is active.

Because:
- Option 2 is not simpler under the fixed conditions: its start-up sweep fails a second process's live runs; its channel and SSE subscribers are process-local. Fixing that rebuilds the database claim.
- The brief already requires the runs table (Runs list, run detail, Home's failed scheduled runs). Two partial unique indexes (migration `007`) enforce the conditions across processes: one queued-or-running run per analysis; one run per `(analysis, scheduled_for)`. A scheduled run is just a row.
- `DatabaseRecovery.cs` already loops each second through `ProductDatabase`. Same shape, per tick: fail runs past `lease_until`, insert due schedules, claim one run.
- The lease rides on progress writes: "block started" sets `lease_until`. Expired runs fail, never re-queue (execution contract lifecycle item 4: no replay).
- SSE would be `titration`'s first stream; its event shapes fall outside ADR 0015's generated types, and across processes it needs LISTEN/NOTIFY or server polling of these rows. Running time is a client-side timer; the brief leaves "streams or polls" open.
- Option 3: ADR 0017 and the decision index already reject it.

Costs accepted: up to one second lag per transition; an interrupted run reads "running" until its lease lapses (one block deadline); runs queue FIFO, one per loop; a bounded re-read where `apps/web/README.md` says Sources and Home never poll.

Would change my mind if: the design shows live content during a run (compute stdout, streamed rows) or measured re-read load matters. Then SSE over the same rows; the GET stays.

### Robustness

Recommendation: Option 1, with hardening. Start-up recovery alone cannot end a run that hangs or a run whose process died while another instance kept going. Add a lease renewed on its own timer, a reaper on every instance that uses the database clock, a fencing `attempt` number checked on every write, and an absolute deadline. A run whose lease expires is requeued once, then failed.

Because:
- Option 2 assumes one process. The repo already does this with in-memory `TransformAdmission`/`TransformExecutionControl` and the Assistant's `RunningTurns` (whose `pending` turns are never cleaned up). With two instances, start-up recovery fails the other instance's live runs, and in-memory schedulers fire twice.
- `CommandDispatcher.cs` checks the idempotency key, runs, then records it, so two Run clicks both create a run. Unique indexes must enforce one active run per analysis and one run per schedule slot.
- `Program.cs` keeps .NET's default of stopping the host when a background worker throws. `OrganizationClock.At` throws on daylight-saving gaps and overlaps. Catch errors per job as `DatabaseRecovery.cs` does, and give the scheduler its own daylight-saving rule.
- A worker has no request (`RequestOrganizationContext` throws without `HttpContext`). The run row supplies the Organization, never a default. Scheduled runs have no person behind them; ADR 0014 item 3 must name that caller before any HFS call.
- `apps/web/src/services/http/sse.ts` ignores `id:`, and fetch streams never time out when idle. Each connection opens with a snapshot from the database, plus heartbeats and a client watchdog. Events carry ids, states and codes; rows come only through the GET that applies pseudonyms (S8).
- Query outputs can reach 100,000 rows, but `CommandTimeoutSeconds` is 5 s (`ProductDatabaseOptions.cs`). Write outputs per block, keyed by run and attempt.
- When the runner answers `busy`, requeue; `indeterminate` fails without replay (ADR 0017).
- `GetHealthHandler.cs` checks only the database; add the worker's last tick and the age of the oldest queued run.

Costs accepted: more schema; one claim query that spans Organizations (an exception to ADR 0011); interrupted runs restart from block one; one indexed read per stream per second.

Would change my mind if: claim volume outgrows a PostgreSQL table, or HIE delegation brings durable job state that titration must mirror.

### Coherence

Recommendation: Option 1, narrowed. The brief's own `analysis_runs` table is the only work record (no generic `jobs`), claimed with `FOR UPDATE SKIP LOCKED` by a hosted worker. A heartbeat sweep fails stale runs as interrupted and never replays them. SSE events carry the `GET run` schema.

Because:
- The brief needs run rows anyway (Runs shows a run as running; Home reads "these tables"). `SampleUpcomingReader.cs` and `SampleAttentionReader.cs` name them as their replacement. Claiming that row keeps one fact in one place (AGENTS.md rule 3).
- Option 2 breaks fixed conditions. Start-up recovery cannot tell a crashed process's runs from a live sibling's, two schedulers double-fire, and SSE in another process cannot see an in-memory channel. Repairing it rebuilds option 1.
- Option 3 contradicts ADR 0011, ADR 0017 point 2 and the decision index ("no new executor service ... queue or port").
- The rest is existing pattern: `DatabaseRecovery`'s loop, `ProductDatabase` for every statement, forward-only `007_analysis_runs.sql`, org-first keys, a partial unique index for one active run per analysis, `Idempotency-Key` on Run (ADR 0014 point 8). The worker fills ADR 0014's caller context from the claimed row, so handlers stay in `Application/Analyses/Runs/`.
- Never replaying matches `ITransformExecutor` ("Never retries uncertain dispatch"). The runner's `busy` answer is `not-started`, so it only delays a block.
- `client.ts` `stream()` already does GET; reconnect re-reads, as `useSnapshotReread.ts` does.

Costs accepted: the claim, the schedule scan and the sweep cross Organizations, an exception to ADR 0011 that the engine ADR must name. Also two hosted loops, heartbeat options, the first .NET SSE endpoint, and settling the DST policy that `OrganizationClock.At` defers.

Would change my mind if: the owner reads ADR 0017's "no queue" as covering runs, or drops the multi-process condition (then option 2 plus the runs table is smaller).

## Rebuttals

### Simplicity

Agree with: Robustness on guarded worker writes (`WHERE status = 'running'`), leases compared against the database's `now()`, errors caught per run, the Organization taken from the claimed row, outputs written per block (`CommandTimeoutSeconds` is 5 s), and the unique indexes (the dispatcher records the idempotency key only after `Handle`). Coherence on never replaying, `Idempotency-Key` on Run, `busy` only delaying a block, and events carrying the GET run schema.

Disagree with: a lease renewed on its own timer shows the process is alive, not that the run is moving; a hung block keeps renewing it, which is why an absolute deadline would also be needed. Every block is already bounded (runner 30 s, HFS 30 s per statement), so a lease set at each block start is heartbeat and deadline in one column. The attempt number only serves requeue-once, and requeuing replays a dispatch with an uncertain outcome, which lifecycle item 4 forbids: an interrupted run fails and the person uses Re-run; Home's Needs you already lists failed scheduled runs. SSE in either version reads the database once per stream per second, the same load as the GET, and then adds a snapshot, heartbeats, a watchdog and reconnection because `sse.ts` ignores `id:`.

Final: unchanged, plus guarded writes and the hardening conceded. SSE only when a design streams content during a run.

### Robustness

Agree with: Coherence and Simplicity on no replay (execution contract lifecycle item 4 requires an explicit retry contract first); interrupted runs fail and show in Runs and Home; requeue and `attempt` dropped. Simplicity on writing the lease with each progress write, no separate timer and no absolute deadline, provided every step is bounded (runner deadline, HFS adapter timeout, command timeout). Simplicity's one-second GET re-read, only while a run is active and paused while the tab is hidden (`useSnapshotReread.ts`). Coherence on building the caller context from the run row and on `busy` only delaying a block.

Disagree with: Coherence on SSE (a stream still reads the same rows across processes; `ReadFailureMiddleware.cs` sets status codes without checking `HasStarted`, so a mid-stream failure throws; more failure points, no fresher data). Both leave late writes unchecked: a worker that stalls past its lease can turn the sweep's "failed" into "ok", so every write checks `status = 'running'` in the same transaction. Simplicity's single loop: if a run executes inside the loop, the sweep and every Organization's schedules wait behind it; execute outside the loop, capped at the runner's slots. A schedule due during a manual run hits the one-active-run index: advance `next_fire_at` only when the insert succeeds.

Final: changed. Option 1 as Simplicity cut it, plus the `status = 'running'` check on every write, execution outside the loop, the schedule rule, errors caught per job, a daylight-saving rule, output writes per block, and worker fields in `/health`.

### Coherence

Agree with: Simplicity, drop SSE; the web re-reads `GET run` each second while a run is active (the snapshot events were that same read, pushed; with several processes the server would poll the row anyway; `sse.ts` ignores `id:`; ADR 0018 streams content, not state). The re-read pauses while the tab is hidden, like `useSnapshotReread.ts`; the line "There is no polling" in `apps/web/README.md` gets a dated exception. Simplicity on each step writing its own deadline as the lease, no renewal timer. Robustness on every worker write checking a claim token (as Transforms checks a base version), unique indexes against double Runs, each job catching its own errors like `DatabaseRecovery`, and `/health` gaining a worker field beside `database`.

Disagree with: requeue after a lapsed lease. That run is indeterminate at its last block and ADR 0017 never replays that; the brief already draws a failed run with Re-run, and attempts would add an undrawn state. Requeue only work that certainly never started: runner `busy`, or a shutdown between blocks.

Final: Option 1, differing from round one only on SSE; lease, fencing and health points added as agreed.

## Verdict

Decision: The `analysis_runs` table is the queue. A Run request inserts a `queued` run and answers at once; a hosted worker inside `services/titration` claims runs with `FOR UPDATE SKIP LOCKED`, executes them outside the loop (capped at the runner's slots), writes each block's outputs and a lease (the step's deadline) as it goes, and every write is guarded by `status = 'running'`. A sweep on the same loop fails runs whose lease lapsed, with the stable reason "Interrupted"; nothing is ever replayed, the person uses Re-run. Scheduled runs are rows the same loop inserts when due (`next_fire_at` advances only when the insert succeeds; a daylight-saving rule is fixed in the ADR). The web re-reads `GET run` once per second while a run is active, paused while the tab is hidden; no SSE. Partial unique indexes enforce one queued-or-running run per analysis and one run per (analysis, scheduled time); Run takes an `Idempotency-Key`. `/health` reports the worker's last tick and the age of the oldest queued run.

Because:
- All three members converged on it in round two; option 2 fails the multi-process condition and option 3 contradicts ADR 0011 and ADR 0017.
- The brief needs the runs table anyway; claiming that row keeps one fact in one place and reuses the `DatabaseRecovery` loop shape and `ProductDatabase`.
- Every step is already bounded (runner deadline, HFS statement timeout), so a lease written at each block start is both heartbeat and deadline; replaying an indeterminate dispatch is forbidden by the execution contract.

Dissent: Coherence (round one) and Robustness (round one) wanted SSE; both withdrew it once the stream was shown to read the same rows at the same rate with more failure points. Robustness's strongest surviving point, adopted: guard every write with `status = 'running'` and run the execution outside the claim loop.

Reopen if: a design shows live content during a run (streamed rows, compute output), or the service runs on several instances and the one-second re-read load is measured to matter, or HIE delegation brings durable job state that titration must mirror.

Recorded: `docs/decisions/0019-analysis-runs-execution.md` (drafted by /analyze on `feat/analysis-runs`; ticket `02-run-engine/01-adr-and-run-schema` completes it with the implementation).
