# Validation 02 · Permission guard

Feature: `analysis-workbook` · Epic: `07-clinical-and-dark` · Ticket: `02-permission-guard`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-workbook`, each server in its own terminal (PowerShell: `$env:NAME = "value"` before each command).

```sh
docker run --name titration-pg-validate -e POSTGRES_PASSWORD=titration -e POSTGRES_DB=titration -p 5484:5432 -d postgres:17
pnpm --filter @helios/ui build
pnpm --filter @titration/titration build
ConnectionStrings__titration="Host=localhost;Port=5484;Username=postgres;Password=titration;Database=titration" pnpm --filter @titration/titration dev
services__titration__http__0=http://localhost:5162 pnpm --filter @titration/web dev --port 5184 --strictPort
```

Ready when: `curl -s http://localhost:5162/health` has `"database":"available"` and `GET http://localhost:5184/` answers 200.

## Preconditions

- Docker Desktop running; ports 5484, 5162 and 5184 free. Browser at 1440 × 900. A fresh database. `TPAD` = the id of `Tests Pending at Discharge`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `ls apps/web/src/shell/permissions.ts apps/web/src/shell/permissions.test.ts` | Both exist |
| 2 | `grep -c "can(" apps/web/src/pages/analyses/ -r` | The sum over files is at least 10 |
| 3 | `grep -n "87" apps/web/src/shell/permissions.ts` | A line mentioning pending row 87 |
| 4 | Open http://localhost:5184/analyses | New analysis and New folder are present; a row menu with Move to… opens |
| 5 | Open http://localhost:5184/analyses/TPAD/editor; click row 3 | Remove from document, Add block after, Move up, Move down, Delete present; Show code opens an editable editor (typing changes the text) |
| 6 | Click row 1 | Request changes and Approve present |
| 7 | `pnpm --filter @titration/web test` | Exit 0; the output lists `shell/permissions.test.ts` as passed |
| 8 | `pnpm --filter @titration/web check` | Exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker rm -f titration-pg-validate
```
