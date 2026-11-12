# Validation 02 · Edit on hover and the default view

Feature: `analysis-workbook` · Epic: `06-document` · Ticket: `02-edit-on-hover-and-default-view`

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

- Docker Desktop running; ports 5484, 5162 and 5184 free. Browser at 1440 × 900. `TPAD`, `PBW` (Pending by Weekday) and `SOR` (Send-out Results After Discharge) ids from `curl -s "http://localhost:5162/analyses?folder=<id of Pending at discharge>"`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5184/analyses/TPAD | The Document view (Document pressed, the source line, the index); the URL stays `/analyses/TPAD` |
| 2 | Hover the section "Weekly pending rate" | An "Edit" action appears on that section |
| 3 | Press it | The Editor opens; the URL is `/analyses/TPAD/editor?block=<id>`; row 6 "Weekly pending rate" is selected and its chart shows |
| 4 | Press the browser Back button | The Document again |
| 5 | Press "Editor" in the segmented control | The Editor with the URL `/analyses/TPAD/editor`; press "Document": `/analyses/TPAD/document` |
| 6 | Open http://localhost:5184/analyses/PBW | The Editor (Editor pressed, the block list) |
| 7 | Open http://localhost:5184/analyses/SOR | The Document (Validated badge) |
| 8 | Open http://localhost:5184/analyses; click "Pending at discharge"; click the title "Tests Pending at Discharge" | The Document; back; click "Pending by Weekday": the Editor |
| 9 | Using the keyboard only (Tab), focus the first section of the Document | The "Edit" action becomes visible and reachable with Tab; Enter opens the Editor at block 1 |
| 10 | Browser console | No error |
| 11 | `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` | Both exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker rm -f titration-pg-validate
```
