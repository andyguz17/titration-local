# Validation 03 · Restore a version

Feature: `analysis-versions` · Epic: `01-versions-in-the-service` · Ticket: `03-restore-version`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-versions`, each server in its own terminal (PowerShell: `$env:NAME = "value"` before a command).

```sh
docker run --name titration-pg-validate -e POSTGRES_PASSWORD=titration -e POSTGRES_DB=titration -p 5487:5432 -d postgres:17
docker run -d --name titration-hfs-validate -p 5172:8080 -e HFS_DATABASE_URL=//tmp/fhir.db ghcr.io/heliossoftware/hfs:0.2.5
pnpm install --frozen-lockfile
pnpm --filter @titration/titration build
ConnectionStrings__titration="Host=localhost;Port=5487;Username=postgres;Password=titration;Database=titration" Hfs__BaseUrl=http://localhost:5172 pnpm --filter @titration/titration dev
```

Ready when: `curl -s http://localhost:5162/health` answers 200.

## Preconditions

- Docker Desktop with Linux containers; ports 5487, 5172 and 5162 free.
- `H` means `-H "X-Organization-Id: northgate-health" -H "Content-Type: application/json"`; `A` means `http://localhost:5162/analyses/pending-by-weekday`.
- Save 0.1: `curl -s -X POST $H -H "Idempotency-Key: r1" -d '{"message":"First save","blocks":[]}' $A/versions`. Note `CODE`, the `code` of block `pending-by-weekday-b1` from `curl -s $H $A`, and `LAST`, the id of the last block of the analysis.
- Save 0.2 with the appended line: `curl -s -X POST $H -H "Idempotency-Key: r2" -d "{\"message\":\"Group by week\",\"blocks\":[{\"id\":\"pending-by-weekday-b1\",\"code\":$(printf '%s' "$CODE"$'\n'"-- grouped by week" \| jq -Rs .)}]}" $A/versions`.
- Delete the last block: `curl -s -X DELETE $H $A/blocks/$LAST` (200 or 204).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s -i -X POST $H -H "Idempotency-Key: r3" $A/versions/0.1/restore` | 201; `"number":"0.3"`, `"message":"Restored from 0.1"`, `"restoredFrom":"0.1"`, `changes.changed` 1, `changes.added` 1 |
| 2 | Repeat step 1 with the same `Idempotency-Key: r3` | Same body, `"number":"0.3"` |
| 3 | `curl -s $H $A` | Block `pending-by-weekday-b1` has `code` equal to `CODE` (no `-- grouped by week`); a block with id `$LAST` exists again; `"version":"0.3"` |
| 4 | `curl -s $H $A/versions` | Numbers in order "0.3", "0.2", "0.1" |
| 5 | `curl -s $H $A/versions/0.3` | The entry for b1 has `"change":"changed"`, `"facts":["Code changed · +0 −1 lines"]` and one `diff` entry `"kind":"removed"` with `"text":"-- grouped by week"`; the entry for `$LAST` has `"change":"added"` and a fact starting `Added · ` |
| 6 | `curl -s $H $A/versions/0.2` | Unchanged: the entry for b1 still reads `"facts":["Code changed · +1 −0 lines"]` |
| 7 | `curl -s -i -X POST $H -H "Idempotency-Key: r4" $A/versions/7.7/restore` | 404 with `"code":"version_not_found"` |
| 8 | `curl -s -X POST $H -H "Idempotency-Key: r5" $A/versions/0.3/restore` | 201 with `"number":"0.4"`, `changes.changed` 0, `changes.added` 0, `changes.removed` 0, `summary.status` `"skipped"` |
| 9 | `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` | Both exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker rm -f titration-pg-validate titration-hfs-validate
```
