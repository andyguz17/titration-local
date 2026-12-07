# Validation 01 · Calculations get a limit of their own

Feature: `hfs-native-sql-run` · Epic: `02-long-calculations-and-views` · Ticket: `01-calculation-deadline`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Addresses, shell variables and recipes: /home/andres/Helios/titration/.claude/workflow/features/hfs-native-sql-run/validation-common.md.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5362/health` prints `200`.

## Preconditions

- The sample data of `validation-common.md` is loaded.
- V with name `val_cd_observations`, resource `Observation` and columns `[{"name":"id","path":"id","description":"The observation id"}]` answered `201`. Wait 35 seconds after it.
- A (page analysis `A1`).

## Steps

`N` is the number of rows of the view (step 2). The slow statement is `select count(*) as n from val_cd_observations a cross join val_cd_observations b cross join (select 1 from val_cd_observations limit K) c`.

| # | Do | Expect |
|---|---|---|
| 1 | `docker ps \| grep 5370`; take the container id as `C`; `docker inspect C \| grep -E "HFS_REQUEST_TIMEOUT\|HFS_SOF_SQLQUERY_TIMEOUT_SECS\|HFS_PG_STATEMENT_TIMEOUT_MS"` | Three lines; the first two hold the same number of seconds, above 30; the third holds that number times 1000 |
| 2 | W with `rows` and a SQL body `select count(*) as n from val_cd_observations`; R; G | `ok`; note `n` as `N`, above 100 |
| 3 | W with `probe` and the slow statement with `K` = 1; R; G; compute its seconds `S1` from `startedAt` and `finishedAt` (use 0.05 when it is below 0.05) | `ok` |
| 4 | Choose `K` = the whole number nearest to 55 / `S1`, at most `N`. W with `slow` and the slow statement with that `K`; R (note `Q`); read G with `Q` once every 5 seconds for at most 150 seconds and note the status at each read | The status is `queued` or `running` at every read during the first 35 seconds, and it ends `ok` with one row. If it ended `ok` before 38 seconds, double `K` (at most `N`) and repeat this step once; if it then still ends before 38 seconds, report `step 4: could not size a slow statement, N=<N>, S1=<S1>` as a failure |
| 5 | M `initialize`; then `time` M with a `tools/call` of `hfs_run_sql` whose `sql` is the slow statement with the `K` of step 4 | The command returns in under 40 seconds; the result has `isError` true and its text names time (`timed out`, `time` or `too long`) |
| 6 | `curl -s "${H[@]}" $T/analyses/views`; take the `id` of `val_cd_observations` as `VID`; `curl -s -o /dev/null -m 40 -w '%{http_code} %{time_total}\n' "${H[@]}" $T/analyses/views/VID/sample` | `200` and a time below 35 |
| 7 | `cd $W && grep -c "CalculationTimeoutSeconds" services/titration/README.md infra/compose/README.md` | 1 or more for each file |
| 8 | `cd $W/services/titration && source /home/andres/Helios/titration/.claude/toolchain/env.sh && dotnet test Titration.Tests --filter "FullyQualifiedName~SqlBlockExecutorTests\|FullyQualifiedName~CalculationRequests\|FullyQualifiedName~HfsViewsIntegrationTests" 2>&1 \| tail -5` | The run ends with 0 failed and more than 0 passed |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
curl -s -X DELETE "${H[@]}" $T/analyses/A1 -o /dev/null
```

and the teardown of views of `validation-common.md` with prefix `val_cd_`.
