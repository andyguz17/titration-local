# Council: HFS view reads at scale (2026-11-26)

- **Decision:** At hundreds of millions of FHIR resources, how should HFS serve `$sql-run` over ViewDefinitions, what does Titration ask of HFS, and what does Titration keep on its side? Sub-questions: (1) is an HFS flag the right shape for materialization, and at which grain (server, tenant, view); (2) which consistency technique for persisted views is most robust under bulk loads through HIE (same-transaction maintenance, outbox/CDC with a watermark, versioned rebuild-and-swap on a changed ViewDefinition, staleness exposed to the caller, reconciliation); (3) the fate of `DataProfileKeeper` and the four HFS limits.
- **Facts:** up to HFS 0.2.10 every request read each depends-on view in full into a per-request SQLite (21-25 s for sample rows of `observations` on the hosted sandbox). HeliosSoftware/hfs#2958 (merged 2026-11-26, unreleased) composes views as CTEs into one read-only statement in the primary database: no copy, but still a scan of every resource of the view's type per request, and on PostgreSQL the SQL runs as PostgreSQL (Aspire is SQLite, Compose is PostgreSQL). Nothing is measured on #2958 yet. HFS is another team's repo (`gh pr view 2958 --repo HeliosSoftware/hfs`, `gh issue view 2902 --repo HeliosSoftware/hfs`); Titration can only request changes there.
- **Binds:** `docs/decisions/0014-titration-service.md` and `0019-analysis-runs-execution.md` (no view data copied into Titration), `0031-code-service.md` (one cache over HFS data; any other needs its own record), `0037-views-made-by-the-assistant.md`, pending row 65 in `docs/modules/10-explore/explore-derived-views/brief.md` (materialization/freshness contract open), issues #450 and #244.
- **Options:** A. #2958 only: scan per request, measure, tune limits. B. Ask HFS for persisted view tables maintained inside HFS and queried with indexes. C. B as opt-in behind an HFS flag with the #2958 scan as fallback. D. Intermediate: expression/partial indexes or generated columns so the #2958 path prunes instead of scanning, no persisted tables.
- **Lands:** a request to HFS (issue text), `services/titration/Titration.Infrastructure/Hfs/`, `services/mcp/Hfs/`, the data profile under `services/titration/Titration.Application/Analyses/Data/`, `infra/compose/compose.yaml`, an ADR.
- **Read:** `services/titration/Titration.Infrastructure/Hfs/SqlRunRequest.cs`, `services/titration/Titration.Infrastructure/Hfs/HfsAnalysisDataSource.cs`, `docs/decisions/0031-code-service.md`, `docs/decisions/0037-views-made-by-the-assistant.md`, issue #450 (`gh issue view 450`).
- **Owner's bar:** the most robust and efficient option; both products will hold hundreds of millions of rows.

## Positions

### Simplicity

Recommendation: A now: adopt #2958, measure on TPAD v5 and hfs#1473's 19M corpus, then request C (never B or D) only if those numbers demand it. Titration keeps nothing new.

Because:
- The 21-25 s was HFS 0.2.8 (#450); 0.2.10 takes 4.29 s at most on TPAD v5 (`infra/compose/README.md`). #2958 fetches through a portal capped at `HFS_SOF_SQLQUERY_MAX_ROWS` (`postgres_native.rs`), so samples stop scaling with the view; `limit n` in `SampleRows` makes them constant.
- Still O(rows): whole-view aggregates (`ProfileSqlOf` in `Titration.Application/Analyses/GetDataProfile/DataProfiler.cs`) and joins. No option makes an exact 300M-row profile live. D puts DDL on HFS's shared resources table whenever the Assistant makes a view. HFS needs numbers: hfs#1473 dropped pushdown as "too much code for … a niche case".
- (1) Server switch, off in Aspire. A per-view mark falls to a door that never replaces a view (ADR 0037 point 6), a policy nobody can set without numbers. Tenant = server: one Organization per stack.
- (2) Same-transaction maintenance; the scan answers while a view backfills (hence C over B). Only it keeps `DataAsOf` (max `_lastUpdated`) true and pending row 65 watermark-free; outbox, watermark and reconciliation add a staleness contract.
- (3) Drop `HFS_SOF_SQLQUERY_MAX_SOURCE_ROWS_PER_VD` (inert on PostgreSQL after #2958); time limits stay 30 s (PR #453). Replace `DataProfileKeeper` and warm-up with a bounded-sample profile (ADR 0037 point 5 samples shape).

Costs I accept: joins at 300M time out until C ships; profile figures become estimates; the dialect move all options owe: `ProfileSqlOf` compares boolean and numeric columns with `''` (PostgreSQL refuses), `services/mcp/Hfs/HfsTools.cs` says "SQLite dialect", Aspire's HFS moves to PostgreSQL.

Would change my mind if: HFS needs a quarter's lead time (file C now), or #2958's slope keeps a three-view, one-year join under 30 s at 300M (never file).

### Robustness

Recommendation: C, where an opted-in view degrades to stale with its watermark, never to a silent scan. Also ask to reopen hfs#381 (database-enforced tenant isolation).

Because:
- A pits a fixed 30 s against a growing scan: counting `observations` (678,904 rows) took 1.25 s on 0.2.10/PostgreSQL (`infra/compose/README.md`), linearly 3-15 minutes at 100M-500M, as is each profile statement (`ProfileSqlOf`).
- Derived data lags: HFS's search index finished 43 minutes after a 1.7M-resource load (same README); hours at our scale, which `DataAsOf` (newest `_lastUpdated`, `HfsAnalysisDataSource.cs`) would hide.
- #2958 makes a parser the tenant boundary beside `resources`, which has no RLS. hfs#381 is closed until "a real deployment requirement": LLM-written SQL (`services/mcp/Hfs/HfsTools.cs`) is one, and #2958 already pays its transaction cost.
- Pinning #2958 breaks Compose: bare `application/sql` (`SqlRunRequest.cs`) runs as PostgreSQL, which types booleans and numerics, so the profile's `"x" <> ''` errors; `HfsTools.cs` still says "SQLite dialect".

Sub-questions:
1. Per view: an extension set by titration's one door (ADR 0037) by rule, never by the model; a server setting enables or pauses it; no tenant grain yet.
2. Commit-ordered change feed, not `last_updated` (hfs's persistence README: out of order); per-view watermark; idempotent apply by id and version, deletes included; rebuild-and-swap; answers name path and watermark; reconciliation. Never same-transaction: one bad view blocks HIE.
3. Keeper stays with its own ADR (ADR 0031) until the profile reads persisted views. Time limits stay 30 s; `MAX_SOURCE_ROWS_PER_VD` goes (dead on PostgreSQL after #2958).

Costs I accept: a second PHI copy in HFS (backups, erasure), storage, visible staleness; Aspire's HFS must move off SQLite or the served path goes untested.

Would change my mind if: #2958, measured at 100M+ resources, runs the profile and a four-view join under 30 s; then A plus D (`search_index`) wins.

### Coherence

Recommendation: Option C is the target. When HFS releases #2958, adopt it and measure it, as #450 and hfs#2902 promised. Then file the request hfs#2902 already announced: HFS keeps the views, opt-in per view, and falls back to the scan. One ADR records this and the dialect change that every option brings.

Because:
- The design already assumes it. Explore E3 shows "refreshes as data arrives … last 11:45 today" (`docs/design/modules/10-explore/brief.md`). `docs/reference/04-platform-foundations.md` says "Refresh is incremental". Pending row 65 asks who produces that freshness.
- A hook "answers in under 1.5 s" (`docs/design/modules/04-cds-hooks/brief.md`). Option A scans every resource. Option D prunes selective reads, not counts or the profile.
- ADR 0037 point 6 uses a new view at once. Option B blocks it while its table builds; C's fallback serves it. Point 3 keeps the persisted set small.
- #2958 runs SQL as PostgreSQL. That voids ADR 0023 point 4, ADR 0031 decision 1 and `services/mcp/Hfs/HfsTools.cs:42` ("SQLite dialect"). Aspire runs HFS on SQLite (`apphost/apphost.cs:86`).

Sub-questions:
1. A server switch in `infra/compose/compose.yaml`, and a per-view opt-in set by titration's one door. No tenant grain: it would be a second place deciding the same thing (AGENTS rule 3).
2. An outbox row in the write transaction, applied asynchronously. `$sql-run` returns a per-view watermark into `IAnalysisDataSource.DataAsOf`. A changed definition is rebuilt and swapped; reconciliation stays inside HFS. Not same-transaction: every load arrives in bulk through HIE (ADR 0027), and "data as of" is product vocabulary (AGENTS rule 9).
3. The keeper's clock and its HIE inference go; the watermark decides. Anything still kept gets its own ADR (ADR 0031). Delete `HFS_SOF_SQLQUERY_MAX_SOURCE_ROWS_PER_VD` (inert on PostgreSQL). The three 30 s defaults stay.

Costs I accept: we wait on another team's roadmap. Joins of persisted and scanned views mix cuts ("consistency unknown", ADR 0014 point 6). Aspire's HFS moves to PostgreSQL. `SqliteStatementCheck` goes.

Would change my mind if: #2958 with D's indexes, measured at 100M+ resources, answers a one-patient read under 1.5 s and a join-shaped quarter within 30 s.

## Rebuttals

### Simplicity

Agree with:
- Robustness: no same-transaction maintenance; a failing view would abort HIE's batch, and fan-out multiplies writes (`provenance_targets`: 1,526,832 rows from 3,475 resources, `infra/compose/README.md`). Commit-ordered feed with per-view watermarks: hfs's persistence README says `last_updated` lands out of order.
- Coherence: the watermark in each `$sql-run` answer replaces `HfsAnalysisDataSource.DataAsOf`'s per-type searches and the keeper's clock and HIE inference (`IDataReceipts`). Less Titration code.
- Both: per-view opt-in, set by the door on every view it writes, under a server switch; a switch alone also materializes views the door cannot guard (ADR 0037).
- Both: keep `DataProfileKeeper`, with its ADR now. I withdraw the sampled profile: its `from`/`to` dates would be wrong.

Disagree with:
- Robustness on filing before measuring: hfs#2902 promised "we will come back with timings"; hfs#1473 shows HFS weighs code against numbers. A local #2958 image gets them in days.
- Robustness on "never scan": a view without a table yet (ADR 0037 point 6) can only scan. Once built, it answers stale with its watermark. A scan's watermark is now: one field suffices.

Final recommendation: changed. C is the named target (with Coherence), filed after measuring #2958. Out-of-order `last_updated` and HIE coupling moved me, not numbers.

### Robustness

Agree with:
- Simplicity, Coherence: measure #2958 first, on hfs#1473's 19M-resource corpus. HFS called pushdown "a niche case" there, so our numbers have to show it is not. File hfs#381 (tenant isolation) now, because it needs no numbers.
- Both: the scan serves a view whose first build has not finished (ADR 0037 point 6).
- Coherence: an outbox row in the write transaction, drained asynchronously, with the watermark feeding `DataAsOf`.
- Simplicity: a live sampled profile replaces the keeper and its start-up scan storm (`DataProfileWarmUp.cs`), provided the answer says it is a sample (ADR 0014 point 5).

Disagree with:
- Simplicity, same-transaction: HFS added a bulk mode that stops maintaining its `search_index` b-trees row by row (hfs `crates/persistence/src/backends/postgres/bulk_index_rebuild.rs`). In the write path, one bad view fails HIE's loads. Deferring views during bulk loads, as HFS defers those indexes, needs a watermark anyway.
- Coherence, for views already built: when maintenance lags or a view is rebuilt, serve the last rows with their watermark. A scan of 100M+ rows times out on the primary database that HIE writes to.
- Simplicity, server switch only: a per-view mark lets an operator pull one failing view out at 3 a.m. Titration can mark every view at first, so no policy has to wait for numbers.

Final recommendation: C, filed after the 19M measurement. Changed from round one: filing waits for numbers, views not yet built fall back to the scan, and the keeper is removed rather than getting an ADR.

### Coherence

Agree with:
- Simplicity: a server switch only. Views stay near the count of resource types (ADR 0037 point 3), and every view goes through the one door, so a per-view mark would end up on every view.
- Simplicity: a sampled profile replaces the keeper and its warm-up. ADR 0037 point 5 already samples the shape.
- Robustness: a commit-ordered feed, not `last_updated`. A table that has fallen behind answers stale data with its watermark and never switches silently to a scan.

Disagree with:
- Simplicity on same-transaction upkeep: pending row 65 asks for "behind since", and Explore E3 already shows "last 11:45". The product already has a staleness contract. Same-transaction upkeep only turns a view bug into a failed HIE load (ADR 0036).
- Robustness on never scanning: a view with no table yet has no stale answer to give. The door's one-row check (ADR 0037 point 6) needs the scan.
- Simplicity on waiting: all three agree that whole-view work stays O(rows) under #2958. Measuring tells us how urgent this is, not which way to go.

Final recommendation: still C. Changed: file the request now with the 0.2.10 numbers; a server switch only; a sampled profile instead of the keeper.

## Verdict

Decision: Option C is the target. Titration adopts #2958 when released and measures it at scale; then asks HFS for persisted view tables, opt-in per view under a server switch, maintained asynchronously from a commit-ordered change feed with a per-view watermark returned in every `$sql-run` answer. A view with no table yet is served by the #2958 scan; a built view that lags answers stale with its watermark and never falls back silently to a scan. `DataProfileKeeper` stays, with the ADR it owes, until the profile can read persisted tables; then its clock and HIE inference give way to the watermark.

Because:
- Unanimous after round two on C and against same-transaction maintenance: whole-view work stays O(rows) under #2958 (1.25 s to count 678,904 rows, minutes at 100M+ against a 30 s limit), and a view bug in the write path would fail HIE's bulk loads; HFS already defers its own search index in bulk mode.
- The product already owns a staleness contract (`DataAsOf`, pending row 65, Explore E3 "last 11:45"), so a watermark fits; `last_updated` is out of order in HFS, hence a commit-ordered feed, idempotent apply by id and version including deletes, rebuild-and-swap for a changed ViewDefinition, and reconciliation inside HFS.
- Two of three: file after measuring (hfs#2902 promised timings; hfs#1473 shows HFS weighs code against numbers) and per-view opt-in (one failing view can be pulled without switching all off).

Dissent: Coherence would file now (measuring sets urgency, not direction) and wants a server switch only (the door would mark every view anyway). On the keeper the chair sides with the minority: Simplicity's point that a sampled profile gives wrong row counts, distinct counts and `from`/`to` dates was not answered by the two members who adopted sampling.

Reopen if: #2958 measured at 100M+ resources runs the profile statement and a three-view join under 30 s (then A, with D's indexes, is enough), or HFS declines persisted views.

Owed regardless of option (every member raised it): #2958 runs bare `application/sql` as PostgreSQL on Compose. `ProfileSqlOf` compares typed columns with `''`, `services/mcp/Hfs/HfsTools.cs` tells the Assistant "SQLite dialect", ADR 0023 point 4 and ADR 0031 decision 1 name SQLite, and Aspire's HFS runs on SQLite so local dev would not exercise the served path. Separate ask raised by Robustness: reopen hfs#381 (database-enforced tenant isolation), since #2958 makes a SQL parser the tenant boundary for LLM-written SQL.

Record: no ADR drafted yet; it travels with the pull request of the feature that adopts #2958 (dialect change, keeper record, the C target).
