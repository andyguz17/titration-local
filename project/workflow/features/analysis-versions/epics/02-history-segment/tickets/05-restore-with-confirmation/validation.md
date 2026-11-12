# Validation 05 · Restore with confirmation

Feature: `analysis-versions` · Epic: `02-history-segment` · Ticket: `05-restore-with-confirmation`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-versions`, each server in its own terminal (PowerShell: `$env:NAME = "value"` before a command).

```sh
docker run --name titration-pg-validate -e POSTGRES_PASSWORD=titration -e POSTGRES_DB=titration -p 5487:5432 -d postgres:17
docker run -d --name titration-hfs-validate -p 5172:8080 -e HFS_DATABASE_URL=//tmp/fhir.db ghcr.io/heliossoftware/hfs:0.2.5
pnpm install --frozen-lockfile
pnpm --filter @helios/ui build
pnpm --filter @titration/titration build
ConnectionStrings__titration="Host=localhost;Port=5487;Username=postgres;Password=titration;Database=titration" Hfs__BaseUrl=http://localhost:5172 pnpm --filter @titration/titration dev
services__titration__http__0=http://localhost:5162 pnpm --filter @titration/web dev --port 5184 --strictPort
```

Ready when: `curl -s http://localhost:5162/health` answers 200 and `GET http://localhost:5184` answers 200.

## Preconditions

- Docker Desktop with Linux containers; ports 5487, 5172, 5162 and 5184 free. Browser 1440 × 900.
- Create 0.1 and 0.2 exactly as in the preconditions of `02-history-list-and-detail/validation.md`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5184/analyses/pending-by-weekday/history/0.1 and click Restore | In place of the action row a box reads "Restore version 0.1?" and "A new version 0.3 will be saved with its content. Unsaved changes on this page will be lost." with buttons Cancel and Restore; no overlay |
| 2 | Click Cancel | The box closes; the list still has 0.2 and 0.1 only |
| 3 | Click Editor, click block 1, type `x` at the end of its code; click History; click 0.1; click Restore; click Restore in the box | The list reads "0.3 · Restored from 0.1" first and selected (URL `/history/0.3`); the Working copy row reads "No unsaved changes · Same as 0.3"; the head does not read "Unsaved changes" |
| 4 | Click Editor and click block 1 | Its code does not end with `-- grouped by week` and does not contain the typed `x` |
| 5 | `curl -s -H "X-Organization-Id: northgate-health" http://localhost:5162/analyses/pending-by-weekday/versions \| jq '.versions[0]'` | `"number":"0.3"`, `"message":"Restored from 0.1"`, `"restoredFrom":"0.1"` |
| 6 | Stop the Titration terminal (Ctrl+C); in History click 0.2, Restore, Restore | The box stays open with an error text; the list is unchanged. Start Titration again |
| 7 | `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` | Both exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker rm -f titration-pg-validate titration-hfs-validate
```
