# Ticket 01 · The HFS release everywhere, and the SQL declared PostgreSQL

Feature: `hfs-native-sql-run` · Epic: `05-release-pin-and-measure` · Size: S · Depends on: `01-postgresql-dialect/02-own-sql-on-postgresql`

## Read first

- `AGENTS.md` (rules 1, 2, 13, 14, 20)
- `.agents/skills/aspire-apphost/SKILL.md`, `.agents/skills/backend/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/hfs-native-sql-run/brief.md` (decision 2)
- `gh release list --repo HeliosSoftware/hfs --limit 5` and `gh pr view 2958 --repo HeliosSoftware/hfs` (merge commit `93ca017e4`): the tag to pin is the first release after v0.2.10 whose notes or history contain that pull request
- Every place that names the HFS image: `apphost/apphost.cs:78-96` (`Hfs:ImageTag` default), `infra/compose/compose.yaml:50`, `apphost/hie/s3_fixture.py:39,1318`, `services/titration/Titration.Tests/Hfs/HfsViewsIntegrationTests.cs:357`, `services/titration/Titration.Tests/Sources/Impact/HieEngineImpactIntegrationTests.cs:96`, and the READMEs that state the version (`apphost/README.md:32`, `infra/compose/README.md`)
- `services/titration/Titration.Infrastructure/Hfs/SqlRunRequest.cs:32` and `services/mcp/Hfs/SqlRunRequest.cs:32`: the Library's attachment is a bare `application/sql`
- `infra/compose/compose.yaml:66` (`HFS_SOF_SQLQUERY_MAX_SOURCE_ROWS_PER_VD`) and its row in the limits table of `infra/compose/README.md`
- The previous move of the pin as a model: `git log --oneline -5 -- infra/compose/compose.yaml` (the upgrade to 0.2.10, PR #453)

## Requirement

1. **The tag.** Every place of the repository that starts or names the HFS image uses the first HFS release that contains hfs#2958, the same tag everywhere. No place is left on 0.2.10.
2. **The dialect is declared.** The Library that `$sql-run` receives from titration and from the mcp service carries its SQL as `application/sql;dialect=postgresql`. An HFS that does not run PostgreSQL then answers which dialect it needs instead of running the SQL in another engine.
3. **The dead cap goes.** `HFS_SOF_SQLQUERY_MAX_SOURCE_ROWS_PER_VD` is removed from the Compose stack and from the limits table of its README: with hfs#2958 it applies only to MongoDB and S3.
4. **The other breaking changes of the release are met** where Titration's own requests are concerned: every `:name` in a statement titration writes is declared; nothing relies on the order of rows without `ORDER BY`.
5. The READMEs name the new version where they named 0.2.10 as the running one. Measurements dated on earlier versions keep their version.

## Acceptance

1. No source, configuration or fixture file names `heliossoftware/hfs:0.2.10` or a default tag `0.2.10`; all name one later tag.
2. With the stack started without any image override, the HFS container runs that tag, on PostgreSQL.
3. On that stack the data profile, the sample rows of a view, a SQL calculation and the tool `hfs_run_sql` answer.
4. A `$sql-run` sent by titration carries `application/sql;dialect=postgresql` (a test asserts the request body for both services).
5. `HFS_SOF_SQLQUERY_MAX_SOURCE_ROWS_PER_VD` appears nowhere under `infra/compose`.
6. The integration tests that start a real HFS pass on the new tag.

## Constraints

- **Do not start before the release exists.** If `gh release list --repo HeliosSoftware/hfs` shows no release that contains hfs#2958, stop and report that; do not pin a commit, a branch or a locally built image.
- The image must be pullable without signing in (`docker pull ghcr.io/heliossoftware/hfs:<tag>` works anonymously); report it if it does not.
- After this ticket the statements of ticket `01-postgresql-dialect/02` no longer need to run on SQLite, but they are not rewritten here.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The HFS time limits (ticket `02-long-calculations-and-views/01`) and the measurements (ticket 02).
- A release of Titration.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check`, `pnpm --filter @titration/titration test`, `pnpm --filter @titration/mcp check` and `pnpm --filter @titration/mcp test` are green; `dotnet build` of `apphost` is green; `docker compose -f infra/compose/compose.yaml config` is valid.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched and the tag chosen.
