# Validation 02 · List and read versions with the diff

Feature: `analysis-versions` · Epic: `01-versions-in-the-service` · Ticket: `02-list-and-get-with-diff`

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
- Create two versions: `curl -s -X POST $H -H "Idempotency-Key: l1" -d '{"message":"First save","blocks":[]}' $A/versions`; then, with `CODE` the `code` of block `pending-by-weekday-b1` from `curl -s $H $A`, `curl -s -X POST $H -H "Idempotency-Key: l2" -d "{\"message\":\"Group by week\",\"blocks\":[{\"id\":\"pending-by-weekday-b1\",\"code\":$(printf '%s' "$CODE"$'\n'"-- grouped by week" \| jq -Rs .)}]}" $A/versions`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s $H http://localhost:5162/analyses/ed-prolonged-tat-orders/versions` | 200 `{"versions":[],"latest":null,"publishedVersion":null}` |
| 2 | `curl -s $H $A/versions` | `versions[0].number` "0.2", `versions[1].number` "0.1"; `"latest":"0.2"`; each item has `message`, `savedBy`, `savedAt`, `published` false, `runCount` 0, `changes` and `summary.status` |
| 3 | `curl -s $H $A/versions/0.2` | `"previous":"0.1"`; `changes.summary` reads `changed` 1, `added` 0, `removed` 0; in `changes.blocks` the entry with `blockId` "pending-by-weekday-b1" has `"change":"changed"`, `"facts":["Code changed · +1 −0 lines"]`, `"factLine":"Code changed · +1 −0 lines"`, `"summary":null`, and exactly one `diff` entry with `"kind":"added"` and `"text":"-- grouped by week"`; every other entry has `"change":"unchanged"`, `"facts":[]`, `"diff":[]`; `blocks` lists every block with `code`; `runs` is `[]` |
| 4 | `curl -s $H $A/versions/0.1` | `"previous":null`; every `changes.blocks` entry has `"change":"added"` and every `diff` entry `"kind":"added"` |
| 5 | `curl -s -i $H $A/versions/9.9` and `curl -s -i $H $A/versions/abc` | Both 404 with `"code":"version_not_found"` |
| 6 | `curl -s -i $H http://localhost:5162/analyses/nope/versions` | 404 with `"code":"analysis_not_found"` |
| 7 | `curl -s $H http://localhost:5162/analyses/tests-pending-at-discharge/versions` and `.../versions/1.0` | One version "1.0" with `"published":true`; the detail has 9 entries in `blocks` |
| 8 | `curl -s http://localhost:5162/openapi/v1.json \| grep -o '"/analyses/{id}/versions/{number}"'` (quotes included, so the restore path does not count) | One match |
| 9 | `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` | Both exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker rm -f titration-pg-validate titration-hfs-validate
```
