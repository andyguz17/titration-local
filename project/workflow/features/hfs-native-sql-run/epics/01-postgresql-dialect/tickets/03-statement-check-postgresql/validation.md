# Validation 03 · The SQL check is done by PostgreSQL

Feature: `hfs-native-sql-run` · Epic: `01-postgresql-dialect` · Ticket: `03-statement-check-postgresql`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Addresses, shell variables and recipes: /home/andres/Helios/titration/.claude/workflow/features/hfs-native-sql-run/validation-common.md.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5362/health` prints `200`.

## Preconditions

- The sample data of `validation-common.md` is loaded.
- V with name `val_sc_observations`, resource `Observation` and columns `[{"name":"id","path":"id","description":"The observation id"},{"name":"status","path":"status","description":"Its status"},{"name":"code","path":"code.coding.first().code","description":"What was measured"}]` answered `201`. Wait 35 seconds after it (the list of views is kept for 30 seconds).
- A (page analysis `A1`).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | W with `ok` and `{"language":"sql","code":"select code::text as c, count(*) filter (where status = 'final') as n from val_sc_observations group by 1","parameters":[],"reads":[]}` | The last line is a 2xx status |
| 2 | W with `badcol` and `{"language":"sql","code":"select id,\n  statuss\nfrom val_sc_observations","parameters":[],"reads":[]}` | The last line is a 4xx status; the body lists one problem whose message contains `does not exist`, whose line is 2, and which carries `"replacement":"status"` |
| 3 | W with `badview` and `{"language":"sql","code":"select 1 from val_sc_nothing_here","parameters":[],"reads":[]}` | A 4xx status; one problem whose message contains `does not exist` |
| 4 | W with `badfn` and `{"language":"sql","code":"select ifnull(status, 'x') from val_sc_observations","parameters":[],"reads":[]}` | A 4xx status; one problem whose message contains `ifnull` |
| 5 | W with `withparam` and `{"language":"sql","code":"select count(*) as n from val_sc_observations where status = :wanted","parameters":[{"name":"wanted","type":"text"}],"reads":[]}` (if the status is 4xx and the body says the parameter type is not known, send it again with the type name the body lists for text) | A 2xx status |
| 6 | `time` W with `sleeper` and `{"language":"sql","code":"select pg_sleep(30)","parameters":[],"reads":[]}` | The command returns in under 5 seconds, with any status |
| 7 | `curl -s "${H[@]}" $T/analyses/A1` and read its calculations | `ok` and `withparam` are there; `badcol`, `badview` and `badfn` are not |
| 8 | `docker ps \| grep 5632`; take the container id as `P`; `docker exec P psql -U postgres -At -c "select count(*) from pg_tables where tablename like 'val_sc_%'"` for each database `psql -U postgres -At -l` lists (add `-d <database>`) | `0` in every database |
| 9 | `cd $W/services/titration && source /home/andres/Helios/titration/.claude/toolchain/env.sh && dotnet test Titration.Tests --filter "FullyQualifiedName~DiagnoseCodeEndpointTests\|FullyQualifiedName~FormatCodeEndpointTests\|FullyQualifiedName~ProcessCodeToolsTests" 2>&1 \| tail -5` | The run ends with 0 failed and more than 0 passed |
| 10 | `cd $W && grep -rn "Microsoft.Data.Sqlite\|sqlite3_error_offset" services/titration/Titration.Infrastructure --include=*.cs --include=*.csproj \| grep -v "/obj/\|/bin/" \| wc -l` | `0` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
curl -s -X DELETE "${H[@]}" $T/analyses/A1 -o /dev/null
```

and the teardown of views of `validation-common.md` with prefix `val_sc_`.
