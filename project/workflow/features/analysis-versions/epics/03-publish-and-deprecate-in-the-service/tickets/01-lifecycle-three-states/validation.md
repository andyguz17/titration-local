# Validation 01 · Lifecycle with three states

Feature: `analysis-versions` · Epic: `03-publish-and-deprecate-in-the-service` · Ticket: `01-lifecycle-three-states`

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
- `H` means `-H "X-Organization-Id: northgate-health"`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s $H "http://localhost:5162/analyses?folder=pending-at-discharge" \| jq -r '.analyses[].lifecycle' \| sort -u` (adjust `.analyses` to the list's field name as the response shows it) | Only values among `draft`, `published`, `deprecated`; no `validated`, no `hook-enabled` |
| 2 | `curl -s $H http://localhost:5162/analyses/send-out-results-after-discharge \| jq -r .lifecycle` | `draft` |
| 3 | `curl -s $H http://localhost:5162/analyses/pending-by-weekday \| jq '{deprecatedAt, deprecatedBy}'` | Both `null` |
| 4 | `curl -s http://localhost:5162/openapi/v1.json \| jq '.components.schemas.AnalysisLifecycle.enum'` | `["draft","published","deprecated"]` |
| 5 | `curl -s -i $H http://localhost:5162/home/recent-analyses` (or the Home route `apps/web` calls, as `services/titration/README.md` names it) | 200 |
| 6 | `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` | Both exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker rm -f titration-pg-validate titration-hfs-validate
```
