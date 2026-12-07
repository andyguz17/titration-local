# Validation 01 · The HFS release everywhere, and the SQL declared PostgreSQL

Feature: `hfs-native-sql-run` · Epic: `05-release-pin-and-measure` · Ticket: `01-pin-hfs-release`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up, started by the orchestrator with stack.py and WITHOUT any HFS image override (no Hfs__Image, no Hfs__ImageTag). Addresses, shell variables and recipes: /home/andres/Helios/titration/.claude/workflow/features/hfs-native-sql-run/validation-common.md.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5362/health` prints `200`.

## Preconditions

- The sample data of `validation-common.md` is loaded.
- This validator's views are named `val_pr_*`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `cd $W && grep -rn "0\.2\.10" apphost infra/compose services --include=*.cs --include=*.yaml --include=*.yml --include=*.py --include=*.json \| grep -v "/bin/\|/obj/\|node_modules" \| grep -i "hfs" \| wc -l` | `0` |
| 2 | `cd $W && grep -rhoE "heliossoftware/hfs:[0-9][0-9.]*" apphost infra/compose services --include=*.cs --include=*.yaml --include=*.py \| sort -u` and `grep -n "Hfs:ImageTag" apphost/apphost.cs` | One tag only, later than `0.2.10`; note it as `TAG`; the apphost's default is the same `TAG` |
| 3 | `gh release view v<TAG> --repo HeliosSoftware/hfs --json tagName,publishedAt` | The release exists |
| 4 | `docker ps \| grep 5370` | The image of that line is `ghcr.io/heliossoftware/hfs:<TAG>` |
| 5 | V with name `val_pr_patients`, resource `Patient` and columns `[{"name":"id","path":"id","description":"The patient id"},{"name":"gender","path":"gender","description":"The administrative gender"}]`; wait 35 seconds | Last line `201` with `"checked":true` |
| 6 | `curl -s "${H[@]}" $T/analyses/views`; take the `id` of `val_pr_patients` as `VID`; `curl -s -o /dev/null -w '%{http_code}\n' "${H[@]}" $T/analyses/views/VID/sample` | `200` |
| 7 | A (page analysis `A1`); W with `bygender` and a SQL body `select gender, count(*) as n from val_pr_patients group by gender order by gender`; R; G | `ok` with one row per gender |
| 8 | M `initialize`; M with a `tools/call` of `hfs_run_sql` with `sql` `select count(*) as n from val_pr_patients` | `isError` is not true; one row with `n` above 0 |
| 9 | Up to 24 times, 5 seconds apart: `curl -s "${H[@]}" $T/analyses/views/profile \| grep -c val_pr_patients` until above 0; then read the item | It is listed with no `problem` |
| 10 | `cd $W && grep -rn "HFS_SOF_SQLQUERY_MAX_SOURCE_ROWS_PER_VD" infra/compose \| wc -l` | `0` |
| 11 | `cd $W && grep -rn "dialect=postgresql" services/titration/Titration.Infrastructure/Hfs services/mcp/Hfs --include=*.cs \| wc -l` | 2 or more |
| 12 | `cd $W/services/titration && source /home/andres/Helios/titration/.claude/toolchain/env.sh && dotnet test Titration.Tests --filter "FullyQualifiedName~HfsViewsIntegrationTests\|FullyQualifiedName~SqlRunRequest" 2>&1 \| tail -3` | The run ends with 0 failed and more than 0 passed |
| 13 | `cd $W/infra/compose && docker compose --profile assistant config > /dev/null; echo $?` (with `cp .env.example .env` first when no `.env` exists, removed afterwards) | `0` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
curl -s -X DELETE "${H[@]}" $T/analyses/A1 -o /dev/null
```

and the teardown of views of `validation-common.md` with prefix `val_pr_`.
