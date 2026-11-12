# Validation 03 · The badge and the Document by default

Feature: `analysis-versions` · Epic: `04-publish-page-badge-and-banner` · Ticket: `03-badge-and-document-default`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-versions`, each server in its own terminal (PowerShell: `$env:NAME = "value"` before a command).

```sh
docker run --name titration-pg-validate -e POSTGRES_PASSWORD=titration -e POSTGRES_DB=titration -p 5487:5432 -d postgres:17
docker run -d --name titration-hfs-validate -p 5172:8080 -e HFS_DATABASE_URL=//tmp/fhir.db ghcr.io/heliossoftware/hfs:0.2.5
pnpm install --frozen-lockfile
pnpm --filter @helios/ui build
pnpm --filter @titration/titration build
ConnectionStrings__titration="Host=localhost;Port=5487;Username=postgres;Password=titration;Database=titration" Hfs__BaseUrl=http://localhost:5172 pnpm --filter @titration/titration dev
services__titration__http__0=http://localhost:5162 pnpm --filter @titration/web dev --port 5184 --strictPort
```

Ready when: `curl -s http://localhost:5162/health` answers 200 and `GET http://localhost:5184` answers 200.

## Preconditions

- Docker Desktop with Linux containers; ports 5487, 5172, 5162 and 5184 free. Browser 1440 × 900.
- `H` means `-H "X-Organization-Id: northgate-health"`.
- Deprecate one seeded analysis: `curl -s -X POST $H -H "Idempotency-Key: b1" http://localhost:5162/analyses/pending-tests-riverside/deprecate`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5184/analyses/pending-by-weekday | The Editor shows (the Editor tab is selected; the URL may stay at `/analyses/pending-by-weekday`, the spec asks for the view, not a redirect); the badge reads Draft |
| 2 | Open http://localhost:5184/analyses/tests-pending-at-discharge | The Document shows; the badge reads Published; the source line under "Published outputs" contains "1.0" |
| 3 | Open http://localhost:5184/analyses/pending-tests-riverside | The Document shows with the Deprecated badge |
| 4 | Open http://localhost:5184/analyses and look at the folder "Pending at discharge" | Statuses read Published (Tests Pending at Discharge), Deprecated (Pending Tests · Riverside), Draft (the other three); no "Validated" or "Hook-enabled" anywhere on the page |
| 5 | `grep -c "validated\|hook-enabled" apps/web/src/pages/analyses/lifecycle.ts` | `0` |
| 6 | `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` | Both exit 0 |
| 7 | `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` | Both exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker rm -f titration-pg-validate titration-hfs-validate
```
