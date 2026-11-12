# Validation 01 · Versions schema and Save version

Feature: `analysis-versions` · Epic: `01-versions-in-the-service` · Ticket: `01-versions-schema-and-save`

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
- `CODE` is the `code` of block `pending-by-weekday-b1` as `curl -s $H $A` returns it (copy it verbatim from the response).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s $H $A` | 200; `"version":null`, `"latestVersion":null`, `"publishedVersion":null` |
| 2 | `curl -s -i -X POST $H -H "Idempotency-Key: v1" -d '{"message":"First save","blocks":[]}' $A/versions` | 201; body has `"number":"0.1"`, `"message":"First save"`, a non-empty `savedBy`, `"published":false`, `"restoredFrom":null`, `changes.added` equal to the number of blocks of the analysis, `changes.changed` 0, `summary.status` `"pending"` |
| 3 | Repeat step 2 with the same `Idempotency-Key: v1` | Same body as step 2 (same `number` "0.1") |
| 4 | `curl -s $H $A` | `"version":"0.1"`, `"latestVersion":"0.1"`, `"publishedVersion":null` |
| 5 | `curl -s -i -X POST $H -H "Idempotency-Key: v2" -d "{\"message\":\"Group by week\",\"blocks\":[{\"id\":\"pending-by-weekday-b1\",\"code\":$(printf '%s' "$CODE"$'\n'"-- grouped by week" \| jq -Rs .)}]}" $A/versions` | 201; `"number":"0.2"`, `changes.changed` 1, `changes.added` 0, `changes.removed` 0 |
| 6 | `curl -s $H $A` and look at block `pending-by-weekday-b1` | Its `code` ends with `-- grouped by week`; `"version":"0.2"` |
| 7 | `curl -s -i -X POST $H -H "Idempotency-Key: v3" -d '{"message":"   ","blocks":[]}' $A/versions` | 400 with `"code":"message_required"` |
| 8 | `curl -s -i -X POST $H -H "Idempotency-Key: v4" -d '{"message":"x","blocks":[{"id":"nope","code":"select 1"}]}' $A/versions` | 400 with `"code":"unknown_block"` |
| 9 | `curl -s -i -X POST $H -d '{"message":"x","blocks":[]}' $A/versions` (no Idempotency-Key) | 400, the same answer `POST $A/runs` gives without the header |
| 10 | `curl -s $H http://localhost:5162/analyses/tests-pending-at-discharge` and `curl -s $H http://localhost:5162/analyses/pending-tests-riverside` | Both have `"version":"1.0"`, `"latestVersion":"1.0"`, `"publishedVersion":"1.0"` |
| 11 | `curl -s http://localhost:5162/openapi/v1.json \| grep -c "/analyses/{id}/versions"` or open `services/titration/openapi/titration.json` after `pnpm --filter @titration/titration build` | The path `/analyses/{id}/versions` is present and the analysis schema lists `latestVersion` and `publishedVersion` |
| 12 | `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` | Both exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker rm -f titration-pg-validate titration-hfs-validate
```
