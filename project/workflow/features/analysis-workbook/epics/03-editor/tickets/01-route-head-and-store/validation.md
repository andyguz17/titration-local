# Validation 01 · Analysis route, head, views line and store

Feature: `analysis-workbook` · Epic: `03-editor` · Ticket: `01-route-head-and-store`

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

- Docker Desktop running; ports 5484, 5162 and 5184 free. Browser at 1440 × 900.
- `TPAD` = the id of `Tests Pending at Discharge` (from `curl -s "http://localhost:5162/analyses?folder=<id of Pending at discharge>"`); `PBW` = the id of `Pending by Weekday` from the same list.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5184/analyses/TPAD | The sidebar marks Analyses; the head shows a badge "Published", the title "Tests Pending at Discharge" and a tag "1 clinical draft" |
| 2 | Read the head's right side | Four buttons Run, Save version, Publish, Ask, each disabled (not clickable, dimmed) |
| 3 | Hover each disabled button | Hints: Run "Arrives with runs"; Save version "Arrives with versions"; Publish "Arrives with versions"; Ask "Arrives with the Assistant" |
| 4 | Read the views line | A square segmented control Editor / Document with Editor pressed on the left; on the right the text "Period Jul 1 – Sep 30, 2026 · Service line All · Data as of 2026-10-06 04:12"; no Runs or History segment anywhere |
| 5 | Read the list head below | A square segmented control "Blocks 9" | "Data 7" |
| 6 | Open http://localhost:5184/analyses/TPAD/editor | Same page as step 1 |
| 7 | Open http://localhost:5184/analyses/PBW | Badge "Draft"; title "Pending by Weekday"; no clinical draft tag |
| 8 | Open http://localhost:5184/analyses/nope | The head area reads "This analysis does not exist." with a link to Analyses; clicking it opens the library |
| 9 | Stop the titration service; open http://localhost:5184/analyses/TPAD | "The analyses service is not available. Nothing can be changed until it is back." with a Retry button; start the service; press Retry: the head of step 1 shows |
| 10 | Browser console | No error |
| 11 | `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` | Both exit 0; the test output lists `stores/analyses.test.ts` and `shell/boundary.test.ts` as passed |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker rm -f titration-pg-validate
```
