# Ticket 04 · HFS read tools

Feature: `analysis-assistant` · Epic: `02-mcp-tools` · Size: M · Depends on: `02-mcp-tools/01-mcp-foundation`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/analysis-assistant/brief.md` (decision 2: HFS read only; ViewDefinition creation waits for Explore, pending row 54)
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `services/mcp/README.md` and the `Hfs/` folder of ticket 01
- `services/titration/Titration.Infrastructure/Hfs/HfsCalls.cs`, `SqlRunRequest.cs`, `HfsViewCatalog.cs`, `HfsAnalysisDataSource.cs` (how `$sql-run` is posted as an inline `sql-query` Library, the SQLite dialect, one SELECT, the `X-Tenant-ID` header, how ViewDefinitions are searched)
- `docs/decisions/0019-analysis-runs-execution.md`
- `F:/Helios/hfs/docs` (the `$sql-run` operation and ViewDefinition routes of HFS, read only what these three calls need)

## Requirement

Three read-only HFS tools in `HfsTools`, calling HFS directly with the Organization as `X-Tenant-ID`.

| Tool | Input | `line` |
|---|---|---|
| `hfs_run_sql` | `sql` (one SELECT), `limit` (default 50, max 500) | "Ran a query · N rows" with `sources` `{ query: true, data: "de-identified", asOf: <HFS data-as-of when the response carries it> }` |
| `hfs_list_view_definitions` | none | "N view definitions" with `data.viewDefinitions: [{ id, name, resource, columns: [names] }]` |
| `hfs_get_view_definition` | `id` | "Read view definition <name>" with the ViewDefinition as `data.viewDefinition` |

- `hfs_run_sql` posts the SQL the way Titration does (`$sql-run`, inline `sql-query` Library) and returns `data.columns` and `data.rows` cut at `limit`, with `data.truncated: true` when cut. A statement that is not a single SELECT is refused by the tool with "Only one SELECT is allowed." before reaching HFS. HFS's error text comes back as the tool error.
- Every tool declares `readOnlyHint: true`; there is no write tool for HFS in this feature.
- The tool descriptions say the dialect (SQLite today, the views of the Organization as tables) and that results are de-identified.

## Acceptance

1. Given `tools/list`, when it is read, then exactly three `hfs_` tools exist, all `readOnlyHint: true`.
2. Given `hfs_run_sql` with `select count(*) as n from <a view name from hfs_list_view_definitions>`, when it runs, then `data.rows[0].n` is greater than 0 and `sources.data` is `de-identified`.
3. Given `hfs_run_sql` with `delete from patient`, when it runs, then the tool errors with "Only one SELECT is allowed." and the MCP log line shows `ok: false`; HFS receives nothing (no HFS request log for it).
4. Given `hfs_run_sql` with `limit: 2` on a query that returns more rows, when it runs, then `data.rows` has 2 entries and `data.truncated` is true.
5. Given `hfs_list_view_definitions`, when it runs, then every entry has `id`, `name`, `resource` and `columns`, and the names match the views `GET /analyses/views` of Titration lists for the Organization.
6. Given `hfs_get_view_definition` with an unknown id, when it runs, then the tool errors with HFS's sentence.

## Constraints

- No SQL text in log lines; the log has `tool`, `organization`, `rows`, `durationMs`, `ok`.
- Read only; the HFS client has no method that writes.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Creating or editing ViewDefinitions or Libraries (Explore, pending row 54); FHIR resource reads (`drill`, `analysis-compare-and-drill`).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass (fake HFS handler; the SELECT guard).
- `pnpm --filter @titration/mcp check` and `pnpm --filter @titration/mcp test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
