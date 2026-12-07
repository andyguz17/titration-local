# Ticket 01 · Recognise HFS's timeout answer

Feature: `hfs-upgrade` · Epic: `02-a-query-out-of-time-says-so` · Size: M · Depends on: `01-hfs-0-2-10-in-both-stacks/01-move-the-pin`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/hfs-upgrade/brief.md` (the section on what changed in HFS, hfs#2586)
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 20)
- `.agents/skills/backend/SKILL.md`
- `services/titration/Titration.Infrastructure/Hfs/HfsCalls.cs`: `FailureOf` (around lines 285-298), `IssueCode` (302-317), `OutcomeText` (320-336) and the two generated regular expressions at the end (`UnknownTable`, `StatementTimeout`)
- `services/titration/Titration.Application/Analyses/Data/DataResult.cs` lines 21-27 (`DataFailure.TimedOut`) and `DataFailures.cs` lines 13-24
- `services/titration/Titration.Tests/Hfs/HfsAnalysisDataSourceTests.cs` (fakes) and `HfsViewsIntegrationTests.cs` (the real container, the `LoadedHfs` fixture, the test of a query block's stable failure reasons)
- `services/mcp/Hfs/HfsClient.cs` lines 73-79, `services/mcp/Results/ToolFailure.cs` lines 19-22, `services/mcp/Titration.Mcp.Tests/HfsToolTests.cs`
- `services/mcp/Configuration/UpstreamOptions.cs`, `services/mcp/README.md` line 26, `apphost/apphost.cs` lines 143-151 (the `mcp` project)

## Requirement

HFS 0.2.10 answers a `$sql-run` (and a `$run` of a view) that ran past its time limit with HTTP 504 and an OperationOutcome whose issue code is `timeout`; its text reads "The SQL query exceeded the server's N-second time limit. …". HFS 0.2.8 answered 422 with "query exceeded Ns timeout", which is what Titration's HFS adapter recognises today.

When this ticket is done, the adapter reads the 0.2.10 answer as the data failure "timed out", so a run or a calculation that failed for time gives the reason `Timed out after N s`, where N is the number of seconds HFS states. When HFS's text states no number, N is the whole number of seconds the call took. The recognition of the 0.2.8 answer is removed: no stack runs 0.2.8 any more.

The MCP's `hfs_run_sql` already hands HFS's own sentence to the Assistant on a refusal; a test fixes that for the 504 answer. The MCP also waits for HFS only as long as HFS's own limit (30 s against 30 s), so HFS's answer can lose the race: in the Aspire stack the MCP's wait for HFS becomes 35 seconds, the value titration already uses.

## Acceptance

1. Given HFS answers a statement with 504 and issue code `timeout` and the text "The SQL query exceeded the server's 30-second time limit. …", when titration runs SQL through its data source, then the failure is the timed-out kind with the message `Timed out after 30 s`.
2. Given the same answer with a text that states no number of seconds, then the message is `Timed out after N s` with N the whole seconds the call took.
3. Given HFS answers 504 without the issue code `timeout`, or 500, or 503, then the failure is still "unavailable", as today.
4. Given HFS answers 400 or 422 with `unknown table '…'`, or any other 400 or 422, then the outcome is what it is today (view not available; rejected with HFS's reason).
5. Given a real HFS 0.2.10 container whose limit for a query is a few seconds, when a statement that runs past it is sent through titration's data source, then the failure is the timed-out kind. This is the test `A_statement_past_the_time_HFS_gives_it_is_timed_out` in `HfsViewsIntegrationTests` (or beside it, with its own container when the shared fixture's settings cannot be changed).
6. Given the MCP's HFS client receives 504 with HFS's timeout OperationOutcome, when `hfs_run_sql` is called, then the tool's failure text is HFS's own sentence. This is the test `Hfs_run_sql_out_of_time_gives_the_sentence_of_HFS` in `HfsToolTests`.
7. Given the Aspire stack, then the MCP's wait for HFS is 35 seconds, and `apphost/README.md` and `services/mcp/README.md` say so.

## Constraints

- No new copy. The only sentence a person reads is the existing `Timed out after N s` (`DataFailure.TimedOut`, `RunReasons.TimedOut`).
- What a read (sample rows, facts, profile) shows on a timeout does not change: `DataFailures` keeps mapping it as it does today.
- The statement for acceptance 5 must be one HFS accepts and that cannot finish in time on its own, for example a recursive common table expression that counts without end; if HFS refuses it, a cross join of a loaded view with itself. The test has no wall-clock assertion beyond the outcome (tests are deterministic; no "took less than" checks).
- Logs: one line per call as today, with status and duration, no SQL text and no rows.
- The MCP's shared default of 30 seconds for an upstream is not changed in code; the Aspire value is set where the apphost configures the `mcp` project.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The Compose stack's values (epic 03 sets every wait there from measurements).
- New wording, new failure kinds, or changing what the web shows.
- Retrying a timed-out statement.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check`, `pnpm --filter @titration/titration test`, `pnpm --filter @titration/mcp check` and `pnpm --filter @titration/mcp test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
