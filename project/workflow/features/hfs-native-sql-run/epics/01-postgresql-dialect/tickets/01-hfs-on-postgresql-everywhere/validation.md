# Validation 01 · HFS on PostgreSQL everywhere

Feature: `hfs-native-sql-run` · Epic: `01-postgresql-dialect` · Ticket: `01-hfs-on-postgresql-everywhere`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Addresses, shell variables and recipes: /home/andres/Helios/titration/.claude/workflow/features/hfs-native-sql-run/validation-common.md.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5362/health` prints `200`.

## Preconditions

- The sample data of `validation-common.md` is loaded.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `docker ps \| grep 5370`; take the container id at the start of that line as `C`; `docker inspect C \| grep -c 'HFS_STORAGE_BACKEND=postgres'` | `1` |
| 2 | `docker inspect C \| grep -c 'HFS_DATABASE_URL=/data/fhir.db'` | `0` |
| 3 | `curl -s "${FH[@]}" "$F/Patient?_summary=count"` and `curl -s "${H[@]}" $T/analyses/data/shape` | The HFS `total` is above 0, and the titration list has an item with `resourceType` `Patient` and that same count |
| 4 | `cd $W && source /home/andres/Helios/titration/.claude/toolchain/env.sh && grep -c -i "sqlite" apphost/README.md` and `grep -n -i "postgres" apphost/README.md \| grep -c -i hfs` | The second number is 1 or more; no line of `apphost/README.md` says HFS stores its data in SQLite under Aspire |
| 5 | `cd $W/services/titration && source /home/andres/Helios/titration/.claude/toolchain/env.sh && dotnet test Titration.Tests --filter "FullyQualifiedName~HfsViewsIntegrationTests\|FullyQualifiedName~HieEngineImpactIntegrationTests" 2>&1 \| tail -5` | The run ends with 0 failed and more than 0 passed |
| 6 | `cd $W && git diff origin/main --stat -- infra/compose/compose.yaml \| grep -c "HFS_STORAGE_BACKEND"` | `0` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
