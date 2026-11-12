# Validation 08 · Home reads analyses from the tables

Feature: `analysis-workbook` · Epic: `01-analyses-service` · Ticket: `08-home-reads-analyses`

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

- Docker Desktop running; ports 5484, 5162 and 5184 free. `B` = `http://localhost:5162`.
- `TPAD` and `B1` as in validation 06; `W` = the id of `Weekend discharges` (`B/analyses?folder=unsorted`); `PAD` = the id of `Pending at discharge`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s B/home/attention` | 200; note the number of `items` as N; exactly one item whose text fields contain "Tests Pending at Discharge"; it contains "Review the clinical draft", "block 1", "Why pending tests at discharge matter", an action labelled "Review" and `target.entry` "analyses" with `target.id` equal to TPAD (the existing Home target shape, as the sample rows use) |
| 2 | In the same body | Items containing "Open comment", "Open run" and "Fix" (the sample rows) are still present |
| 3 | `curl -s B/home/recent` | 200; among the items, the analysis items (those that point to `target.entry` "analyses" and are not the sample's Run or Report items, which stay as they were) are 4, and the first of them is titled "Tests Pending at Discharge" with lifecycle "published" |
| 4 | `curl -s -X POST B/analyses/W/move -H "Content-Type: application/json" -d '{"folderId":"PAD"}'`; `curl -s B/home/recent` | The first analysis item is now "Weekend discharges" |
| 5 | `curl -s -X POST B/analyses/TPAD/blocks/B1/clinical-draft/approve`; `curl -s B/home/attention` | `items` count is N minus 1; no item contains "Tests Pending at Discharge" |
| 6 | Open http://localhost:5184/ at 1440 × 900 | Home renders: Needs you without the "Needs review" row, Pick up where you left off with "Weekend discharges" among its items; no console error other than these four, which exist on `main` before this feature (Home web code is unchanged here): the hydration error "<div> cannot be a descendant of <p>" (PageHeadDescription > HomeDataLine > Skeleton), "<p> cannot contain a nested <div>", the 404 for /favicon.ico, and Base UI "expected a native <button> because the nativeButton prop is true" (NeedsYou) |
| 7 | `docker stop titration-pg-validate`; wait 15 seconds; `curl -s -i B/home/attention` and `curl -s -i B/home/recent` | Both 503 `"code":"database-unavailable"` |
| 8 | `curl -s -i B/home/upcoming` and `curl -s -i B/home/sources` | Both 200 |
| 9 | Reload http://localhost:5184/ | Needs you and Pick up where you left off each show their section error sentence with a Retry button; Coming up still renders |
| 10 | `docker start titration-pg-validate`; wait 15 seconds; press Retry on both sections | Both sections load |
| 11 | `pnpm --filter @titration/titration check`, `pnpm --filter @titration/titration test`, `pnpm --filter @titration/web check`, `pnpm --filter @titration/web test` | All exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker rm -f titration-pg-validate
```
