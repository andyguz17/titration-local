# Validation 03 · Library handlers

Feature: `analysis-workbook` · Epic: `01-analyses-service` · Ticket: `03-library-handlers`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-workbook`. PowerShell: `$env:ConnectionStrings__titration = "Host=localhost;Port=5484;Username=postgres;Password=titration;Database=titration"` before the dev command.

```sh
docker run --name titration-pg-validate -e POSTGRES_PASSWORD=titration -e POSTGRES_DB=titration -p 5484:5432 -d postgres:17
pnpm --filter @titration/titration build
ConnectionStrings__titration="Host=localhost;Port=5484;Username=postgres;Password=titration;Database=titration" pnpm --filter @titration/titration dev
```

Ready when: `curl -s http://localhost:5162/health` answers 200 with `"database":"available"`.

## Preconditions

- Docker Desktop running; ports 5484 and 5162 free.
- `B` stands for `http://localhost:5162`. `PAD` stands for the `id` of the folder named `Pending at discharge` in step 1.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s B/analyses/folders` | 200; `items` has 6 entries in this order of `name`: Unsorted, Antimicrobial stewardship, Emergency department, Pending at discharge, Point of care, Readmissions; `analysisCount` 2, 1, 1, 5, 1, 1; the first has `id` `unsorted` and `keptBy` null; Pending at discharge has `keptBy` "Maya Okafor" and `usedBy` `{"reports":2,"hooks":1}` |
| 2 | `curl -s "B/analyses?folder=PAD"` | 200; 5 items; the first has `title` "Tests Pending at Discharge", `lifecycle` "published", `version` "v1.2.0", `owner` "Maya Okafor", `clinicalDrafts` 1, `folderId` equal to PAD |
| 3 | `curl -s "B/analyses?folder=unsorted"` | 200; 2 items; titles Weekend discharges and Pharmacy interventions; `folderId` "unsorted" |
| 4 | `curl -s "B/analyses?folder=nope"` | 404 with `"code":"folder-not-found"` and a `correlationId` |
| 5 | `curl -s B/analyses` | 400 with `"code":"validation-failed"` |
| 6 | `curl -s -i -X POST B/analyses/folders -H "Content-Type: application/json" -d '{"name":"Quality"}'` | 400 with `"code":"idempotency-key-required"` |
| 7 | `curl -s -i -X POST B/analyses/folders -H "Content-Type: application/json" -H "Idempotency-Key: v-folder-1" -d '{"name":"Quality"}'` | 201; body has `id`, `name` "Quality", `analysisCount` 0; note the id as Q |
| 8 | Repeat step 7 exactly | 200 with the same `id` Q |
| 9 | `curl -s -i -X POST B/analyses/folders -H "Content-Type: application/json" -H "Idempotency-Key: v-folder-2" -d '{"name":"quality"}'` | 400 `validation-failed` with `message` "A folder with this name exists" |
| 10 | `curl -s -i -X POST B/analyses/folders -H "Content-Type: application/json" -H "Idempotency-Key: v-folder-3" -d '{"name":"  "}'` | 400 `validation-failed` with `message` "Name is required" |
| 11 | `curl -s B/analyses/folders` | 7 items; Quality present with `analysisCount` 0 |
| 12 | Take the `id` of Weekend discharges from step 3 as W. `curl -s -X POST B/analyses/W/move -H "Content-Type: application/json" -d '{"folderId":"Q"}'` (Q from step 7) | 200; `folderId` equals Q |
| 13 | `curl -s B/analyses/folders` | Unsorted `analysisCount` 1, Quality 1 |
| 14 | `curl -s -X POST B/analyses/W/move -H "Content-Type: application/json" -d '{"folderId":"unsorted"}'` then `curl -s B/analyses/folders` | 200; Unsorted 2, Quality 0 |
| 15 | `curl -s -X POST B/analyses/W/move -H "Content-Type: application/json" -d '{"folderId":"nope"}'` | 404 `folder-not-found` |
| 16 | `curl -s B/openapi/v1.json` | Contains `"operationId":"ListFolders"`, `"CreateFolder"`, `"ListAnalysesInFolder"`, `"MoveAnalysis"` and schemas `Folder` and `AnalysisSummary` |
| 17 | `docker stop titration-pg-validate`; wait 15 seconds; `curl -s -i B/analyses/folders` | 503 with `"code":"database-unavailable"` |
| 18 | `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` | Both exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker rm -f titration-pg-validate
```
