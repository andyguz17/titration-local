# Validation 01 · PostgreSQL for titration

Feature: `analysis-workbook` · Epic: `01-analyses-service` · Ticket: `01-postgres`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-workbook`. PowerShell: `$env:ConnectionStrings__titration = "Host=localhost;Port=5484;Username=postgres;Password=titration;Database=titration"` before the dev command.

```sh
docker run --name titration-pg-validate -e POSTGRES_PASSWORD=titration -e POSTGRES_DB=titration -p 5484:5432 -d postgres:17
pnpm --filter @titration/titration build
ConnectionStrings__titration="Host=localhost;Port=5484;Username=postgres;Password=titration;Database=titration" pnpm --filter @titration/titration dev
```

Ready when: `curl -s http://localhost:5162/health` answers 200.

## Preconditions

- Docker Desktop is running (`docker ps` works). If not, report `step 0: Docker not available`.
- Port 5484 and port 5162 are free before starting.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s http://localhost:5162/health` | 200 with `"status":"ok"`, `"service":"titration"` and `"database":"available"` |
| 2 | `docker exec titration-pg-validate psql -U postgres -d titration -c "\dt"` | The list includes `schema_migrations` |
| 3 | `docker stop titration-pg-validate`; poll `curl -s http://localhost:5162/health` every 5 seconds for up to 30 seconds | Reaches `"database":"unavailable"` with `"status":"ok"` |
| 4 | `docker start titration-pg-validate`; poll health every 5 seconds for up to 30 seconds | Reaches `"database":"available"` |
| 5 | `curl -s http://localhost:5162/home/attention` | 200 with `items` (Home unchanged) |
| 6 | Read the service console output | At least two lines containing `titration.database`, one with `unavailable` and a later one with `available`; no line contains `titration` as a password value or `Password=` |
| 7 | Stop the service (Ctrl+C). In a shell without `ConnectionStrings__titration`, run `pnpm --filter @titration/titration dev`; `curl -s http://localhost:5162/health` | 200 with `"status":"ok"` and no `database` field |
| 8 | Stop the service. Open `apphost/apphost.cs` and `apphost/README.md` | `apphost.cs` adds a database named `titration` on `postgres` and the `titration` project references it and waits for it; the README table has a row for the `titration` database |
| 9 | Open `services/titration/README.md` | Mentions `ConnectionStrings__titration`, `services/titration/migrations/`, the health `database` field and the `database-unavailable` 503 code |
| 10 | `ls services/titration/migrations` | The folder exists (a README is enough) |
| 11 | `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` | Both exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker rm -f titration-pg-validate
```
