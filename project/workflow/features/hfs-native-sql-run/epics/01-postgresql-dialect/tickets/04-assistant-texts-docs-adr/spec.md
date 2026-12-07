# Ticket 04 · Tool texts, comments, READMEs and the ADR say PostgreSQL

Feature: `hfs-native-sql-run` · Epic: `01-postgresql-dialect` · Size: S · Depends on: `01-postgresql-dialect/03-statement-check-postgresql`

## Read first

- `AGENTS.md` (rules 3, 4, 9, 13, 16)
- `.agents/skills/design-brief/SKILL.md` (ADR and brief edits), `docs/decisions/0000-template.md`, `docs/decisions/README.md` (the index)
- `/home/andres/Helios/titration/.claude/workflow/features/hfs-native-sql-run/brief.md` (decisions and givens: they are the ADR's content)
- `gh pr view 2958 --repo HeliosSoftware/hfs`
- `services/mcp/Hfs/HfsTools.cs:42,46` ("SQLite dialect"), `services/mcp/Titration.Mcp.Tests/HfsToolTests.cs:60`
- `services/titration/Titration.Infrastructure/Hfs/HfsAnalysisDataSource.cs:10`, `services/titration/Titration.Application/Code/ISqlStatementCheck.cs`, `services/titration/Titration.Application/Code/SqlFaultSpan.cs` (comments that say SQLite)
- `services/titration/README.md` (lines 89 and 381), `services/mcp/README.md`, `apphost/README.md`
- `docs/decisions/0019-analysis-runs-execution.md` point 1, `0023-ci-release-and-compose-stack.md` point 4, `0031-code-service.md` points 1 and 7 and the rejected "sqlfluff" line, `0035-analysis-as-a-page-written-by-the-assistant.md` (Consequences: "HFS's embedded SQLite must refuse ...")

## Requirement

1. **Tool texts.** The description of `hfs_run_sql` and of its `sql` argument say the statement is PostgreSQL, and nothing given to the Assistant says SQLite. The test that asserts the text follows.
2. **Comments and READMEs** that state SQLite as the dialect of block SQL or as the engine of the SQL check say what is true after tickets 01 to 03.
3. **A new ADR**, next free number, from the template, with its row in the index: HFS runs the SQL of a SQL Query Library in its primary database (hfs#2958), so the dialect of every SQL statement in Titration is PostgreSQL. It records: Titration targets HFS on PostgreSQL only (Aspire, Compose, tests); the SQL check is done by PostgreSQL in Titration's own database, prepare only; ADR 0019 point 1 still holds (the service never translates); the alternatives considered (keep the SQLite check and accept the gap, a SQL parser library, a check operation in HFS that does not exist yet); and the consequences (statements written for SQLite must be valid PostgreSQL; HFS's own rules are reported at run time; calculations get a limit of their own, ticket `02-long-calculations-and-views/01-calculation-deadline`). Status `Proposed`.
4. **Amendments in place** (rule 4, a dated line under the point, the old sentence kept): ADR 0023 point 4 ("embedded SQLite whatever its backend"), ADR 0031 points 1 and 7, ADR 0035's consequence about the embedded SQLite. Each names the new ADR.

## Acceptance

1. `tools/list` of the mcp service: the description of `hfs_run_sql` contains `PostgreSQL` and not `SQLite`.
2. No file under `services/mcp` (outside `bin` and `obj`) says "SQLite dialect".
3. `docs/decisions/` holds the new ADR and `docs/decisions/README.md` lists it.
4. ADR 0023, 0031 and 0035 each carry a line dated 2026 that names the new ADR.
5. `services/titration/README.md` no longer says the SQL check is "SQLite itself".

## Constraints

- English; vocabulary of AGENTS.md rule 9 (Assistant, Organization).
- The ADR states decisions already taken in the brief; it decides nothing new.
- Do not rewrite history in an ADR: add the dated amendment, keep the original sentence.
- The tool description stays one short paragraph; do not add guidance on how to write SQL.

## Out of scope

- Assistant skills and prompts (they name no dialect).
- ADR 0037 (ticket `03-resource-shape/02-shape-kinds-values-ranges`).
- The limits table of `infra/compose/README.md` (ticket 05/02).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/mcp check` and `pnpm --filter @titration/mcp test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
