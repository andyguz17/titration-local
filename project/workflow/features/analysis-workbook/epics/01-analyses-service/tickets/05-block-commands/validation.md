# Validation 05 · Block commands

Feature: `analysis-workbook` · Epic: `01-analyses-service` · Ticket: `05-block-commands`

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
- `B` = `http://localhost:5162`; `J` = `-H "Content-Type: application/json"`.
- `TPAD` = the id of `Tests Pending at Discharge` (via `B/analyses/folders` then `B/analyses?folder=<Pending at discharge>`); `B1` = the id of its block at position 1 from `curl -s B/analyses/TPAD`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s -i -X POST B/analyses/TPAD/blocks J -H "Idempotency-Key: v-add-1" -d '{"type":"commentary","afterBlockId":"B1"}'` | 201; `blocks` has 10 entries; position 2 has `title` "Untitled commentary", `type` "commentary", `language` "markdown", `code` "", `inDocument` true, `summary` null, `outputs` empty; position 3 has `title` "Pending tests in the period"; note position 2's `id` as C |
| 2 | Repeat step 1 exactly | 200; still 10 blocks; position 2 `id` is C |
| 3 | `curl -s -X POST B/analyses/TPAD/blocks/C/move J -d '{"direction":"down"}'` | 200; C at position 3; "Pending tests in the period" at position 2 |
| 4 | Send `{"direction":"up"}` twice to the same URL | 200 each; after the second, C at position 1 and "Why pending tests at discharge matter" at position 2 |
| 5 | Send `{"direction":"up"}` once more | 200; C still at position 1; 10 blocks |
| 6 | Send `{"direction":"sideways"}` | 400 `"code":"validation-failed"` |
| 7 | `curl -s -X POST B/analyses/TPAD/blocks/C/document J -d '{"inDocument":false}'` | 200; block C `inDocument` false |
| 8 | Repeat step 7 | 200; unchanged |
| 9 | `curl -s -X DELETE B/analyses/TPAD/blocks/C` | 200; 9 blocks, positions 1 to 9, position 1 is "Why pending tests at discharge matter", position 2 "Pending tests in the period" |
| 10 | `curl -s -i -X DELETE B/analyses/TPAD/blocks/C` | 404 `"code":"block-not-found"` |
| 11 | `curl -s -i -X POST B/analyses/TPAD/blocks J -H "Idempotency-Key: v-add-2" -d '{"type":"query","afterBlockId":null,"viewId":"providers"}'` | 201; position 1 `title` "providers as a table", `inDocument` false, `summary` "5 sample rows", one output `kind` "table" with 5 rows and `totalRows` 612, `code` contains "from providers"; note its `id` as P |
| 12 | `curl -s -i -X POST B/analyses/TPAD/blocks J -H "Idempotency-Key: v-add-3" -d '{"type":"chart","afterBlockId":null,"viewId":"providers"}'` | 400 `message` "Query this view adds a query block" |
| 13 | `curl -s -i -X POST B/analyses/TPAD/blocks J -H "Idempotency-Key: v-add-4" -d '{"type":"video","afterBlockId":null}'` | 400 `message` "Block type not available" |
| 14 | `curl -s -i -X POST B/analyses/TPAD/blocks J -H "Idempotency-Key: v-add-5" -d '{"type":"compute","afterBlockId":"nope"}'` | 404 `block-not-found` |
| 15 | `curl -s -i -X POST B/analyses/TPAD/blocks J -H "Idempotency-Key: v-add-6" -d '{"type":"compute","afterBlockId":"P"}'` | 201; position 2 `type` "compute", `language` "python", `inDocument` false, `code` contains `output("result"` |
| 16 | `curl -s -X DELETE B/analyses/TPAD/blocks/P`, then delete the compute block added in step 15 by its id, then `curl -s B/analyses/TPAD` | 9 blocks in the seeded order |
| 17 | `curl -s B/openapi/v1.json` | Contains `"operationId":"AddBlock"`, `"DeleteBlock"`, `"MoveBlock"`, `"SetBlockInDocument"` |
| 18 | `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` | Both exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker rm -f titration-pg-validate
```
