# Validation 04 · HFS read tools

Feature: `analysis-assistant` · Epic: `02-mcp-tools` · Ticket: `04-hfs-read-tools`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-assistant`, each server in its own terminal (PowerShell: `$env:NAME = "value"` before a command). Docker Desktop with Linux containers.

```sh
docker run --name titration-pg-validate -e POSTGRES_PASSWORD=titration -e POSTGRES_DB=titration -p 5487:5432 -d postgres:17
docker run -d --name titration-hfs-validate -p 5172:8080 -e HFS_DATABASE_URL=//tmp/fhir.db ghcr.io/heliossoftware/hfs:0.2.5
pnpm install --frozen-lockfile
pnpm --filter @titration/fhir-load generate --out packages/fhir-load/out
pnpm --filter @titration/fhir-load load packages/fhir-load/out --url http://localhost:5172 --organization northgate-health
pnpm --filter @titration/titration build
ConnectionStrings__titration="Host=localhost;Port=5487;Username=postgres;Password=titration;Database=titration" Hfs__BaseUrl=http://localhost:5172 pnpm --filter @titration/titration dev
Titration__BaseUrl=http://localhost:5162 Hfs__BaseUrl=http://localhost:5172 pnpm --filter @titration/mcp dev
```

Last two in the background. Ready when: `curl -s http://localhost:5162/health` answers 200 with `"hfs":"ready"`; `curl -s http://localhost:5160/health` answers 200.

## Preconditions

- Ports 5487, 5172, 5162 and 5160 free.
- `I` means `npx -y @modelcontextprotocol/inspector --cli http://localhost:5160/mcp --transport http --header "X-Organization-Id: northgate-health"`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/mcp check` then `pnpm --filter @titration/mcp test --reporter=verbose` (or the verbosity the README names) | Both exit 0; a passing test whose name contains `SELECT` |
| 2 | `$I --method tools/list` | Exactly three tools start with `hfs_`: `hfs_run_sql`, `hfs_list_view_definitions`, `hfs_get_view_definition`, all with `"readOnlyHint":true` |
| 3 | `$I --method tools/call --tool-name hfs_list_view_definitions` | `data.viewDefinitions` non-empty; each entry has `id`, `name`, `resource`, `columns`; note the first `name` as `V` and `id` as `D` |
| 4 | `curl -s -H "X-Organization-Id: northgate-health" http://localhost:5162/analyses/views` | The list contains a view named `V` |
| 5 | `$I --method tools/call --tool-name hfs_run_sql --tool-arg sql="select count(*) as n from $V"` | `data.rows[0].n` greater than 0; `sources.data` `de-identified`; `line` ends with `rows` |
| 6 | `$I --method tools/call --tool-name hfs_run_sql --tool-arg sql="select * from $V" --tool-arg limit=2` | `data.rows` has 2 entries and `data.truncated` is `true` |
| 7 | `$I --method tools/call --tool-name hfs_run_sql --tool-arg sql="delete from $V"` | An error result whose text is `Only one SELECT is allowed.` |
| 8 | `$I --method tools/call --tool-name hfs_get_view_definition --tool-arg id=$D` | `line` `Read view definition <V>`; `data.viewDefinition` has `"resourceType":"ViewDefinition"` |
| 9 | `$I --method tools/call --tool-name hfs_get_view_definition --tool-arg id=nope-nope` | An error result with a sentence, no stack lines |
| 10 | Read the mcp terminal output since step 5 | The `hfs_run_sql` lines have `rows` and `ok`; none contains `select` or `delete`; the step 7 line has `ok` false |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop both dev servers
docker rm -f titration-pg-validate titration-hfs-validate
```
