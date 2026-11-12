# Validation 03 · Publish a version

Feature: `analysis-versions` · Epic: `03-publish-and-deprecate-in-the-service` · Ticket: `03-publish-version`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-versions`, each server in its own terminal (PowerShell: `$env:NAME = "value"` before a command).

```sh
docker run --name titration-pg-validate -e POSTGRES_PASSWORD=titration -e POSTGRES_DB=titration -p 5487:5432 -d postgres:17
docker run -d --name titration-hfs-validate -p 5172:8080 -e HFS_DATABASE_URL=//tmp/fhir.db ghcr.io/heliossoftware/hfs:0.2.5
pnpm install --frozen-lockfile
pnpm --filter @titration/fhir-load generate --out packages/fhir-load/out
pnpm --filter @titration/fhir-load load packages/fhir-load/out --url http://localhost:5172 --organization northgate-health
docker build -t titration-analysis-runtime:1 -f services/titration/Titration.Infrastructure/Analyses/Runtime/Dockerfile services/titration
pnpm --filter @titration/titration build
ConnectionStrings__titration="Host=localhost;Port=5487;Username=postgres;Password=titration;Database=titration" Hfs__BaseUrl=http://localhost:5172 pnpm --filter @titration/titration dev
```

Ready when: `curl -s http://localhost:5162/health` answers 200 with `"hfs":"ready"`.

## Preconditions

- Docker Desktop with Linux containers; ports 5487, 5172 and 5162 free.
- `H` means `-H "X-Organization-Id: northgate-health" -H "Content-Type: application/json"`; `A` means `http://localhost:5162/analyses/pending-by-weekday`.
- "Poll until finished" means `GET $A/runs/{id}` every 2 seconds until `status` is `ok` or `failed`, at most 120 seconds.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s -i -X POST $H -H "Idempotency-Key: p0" -d '{"message":"Too early"}' $A/publish` | 409 `"code":"no_version_to_publish"` |
| 2 | `curl -s -X POST $H -H "Idempotency-Key: p1" -d '{"message":"First save","blocks":[]}' $A/versions`, then `curl -s -i -X POST $H -H "Idempotency-Key: p2" -d '{"message":"First publication"}' $A/publish` | 409 `"code":"checks_not_passed"` whose `checks` contains `"last-run-succeeded"`; `curl -s $H $A \| jq -r .lifecycle` is `draft` |
| 3 | `curl -s -X POST $H -H "Idempotency-Key: p3" -d '{}' $A/runs`, poll until finished (`ok`), then `curl -s -i -X POST $H -H "Idempotency-Key: p4" -d '{"message":"First publication"}' $A/publish` | 201 with `"version":"1.0"`, `publishedAt` and a `publishedBy` name |
| 4 | Repeat step 3's publish with the same `Idempotency-Key: p4` | Same body, `"version":"1.0"` |
| 5 | `curl -s $H $A \| jq '{lifecycle, version, latestVersion, publishedVersion}'` | `published`, `"1.0"`, `"1.0"`, `"1.0"` |
| 6 | `curl -s $H $A/versions \| jq '.versions[0]'` | `"number":"1.0"`, `"published":true`, `"message":"First publication"`, `changes.changed` 0 and `changes.added` 0 |
| 7 | `curl -s -X POST $H -H "Idempotency-Key: p5" -d '{"message":"After publish","blocks":[]}' $A/versions \| jq -r .number`, then `curl -s $H $A \| jq -r .publishedVersion` | `1.1`, then `1.0` |
| 8 | `curl -s -X POST $H -H "Idempotency-Key: p6" -d '{}' $A/runs`, poll until finished (`ok`), then `curl -s -X POST $H -H "Idempotency-Key: p7" -d '{"message":"Second publication"}' $A/publish \| jq -r .version`, then `curl -s $H $A/versions \| jq '[.versions[] \| select(.published)] \| map(.number)'` | `2.0`, then `["2.0","1.0"]`; `curl -s $H $A \| jq -r .publishedVersion` is `2.0` |
| 9 | `curl -s -i -X POST $H -H "Idempotency-Key: p8" -d '{"message":""}' $A/publish` | 400 `"code":"message_required"` |
| 10 | `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` | Both exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker rm -f titration-pg-validate titration-hfs-validate
```
