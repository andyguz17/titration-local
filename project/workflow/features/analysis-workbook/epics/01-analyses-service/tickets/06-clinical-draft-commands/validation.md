# Validation 06 · Clinical draft commands

Feature: `analysis-workbook` · Epic: `01-analyses-service` · Ticket: `06-clinical-draft-commands`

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
- `B` = `http://localhost:5162`. `TPAD` = the id of `Tests Pending at Discharge`; `B1` and `B2` = the ids of its blocks at positions 1 and 2 (`curl -s B/analyses/TPAD`).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s B/analyses/TPAD` | Block 1 `clinicalDraft.state` "needs-review", `requestedBy` null |
| 2 | `curl -s -X POST B/analyses/TPAD/blocks/B1/clinical-draft/request-changes` | 200; block 1 `clinicalDraft.state` "changes-requested", `requestedBy` "Maya Okafor", `requestedAt` an ISO time within the last minute, `acceptedBy` "Maya Okafor" |
| 3 | `curl -s "B/analyses?folder=<id of Pending at discharge>"` | Tests Pending at Discharge has `clinicalDrafts` 1 |
| 4 | `curl -s -i -X POST B/analyses/TPAD/blocks/B2/clinical-draft/request-changes` | 409 `"code":"no-clinical-draft"` with `message` "This block has no clinical draft" |
| 5 | `curl -s -X POST B/analyses/TPAD/blocks/B1/clinical-draft/approve` | 200; block 1 `clinicalDraft` null |
| 6 | Repeat step 3 | `clinicalDrafts` 0 |
| 7 | `curl -s -i -X POST B/analyses/TPAD/blocks/B1/clinical-draft/approve` | 409 `no-clinical-draft` |
| 8 | `curl -s -i -X POST B/analyses/nope/blocks/B1/clinical-draft/approve` | 404 `analysis-not-found` |
| 9 | Stop the service (Ctrl+C), start it again with the same command, wait for health, `curl -s B/analyses/TPAD` | Block 1 `clinicalDraft` still null |
| 10 | Read the service console output from step 2 and 5 | Two structured lines naming the analysis id and block id, one for request-changes and one for approve, with "Maya Okafor"; no draft text in the log |
| 11 | `curl -s B/openapi/v1.json` | Contains `"operationId":"ApproveClinicalDraft"` and `"RequestClinicalDraftChanges"` |
| 12 | `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` | Both exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker rm -f titration-pg-validate
```
