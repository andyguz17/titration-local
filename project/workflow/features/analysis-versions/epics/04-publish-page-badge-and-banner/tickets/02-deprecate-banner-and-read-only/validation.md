# Validation 02 · Deprecate, the banner and the read-only analysis

Feature: `analysis-versions` · Epic: `04-publish-page-badge-and-banner` · Ticket: `02-deprecate-banner-and-read-only`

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
- `T` means `http://localhost:5184/analyses/tests-pending-at-discharge` (seeded published with version 1.0).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5184/analyses/pending-by-weekday/publish | No "Deprecate this analysis" link (draft) |
| 2 | Open `$T/publish` | A quiet link "Deprecate this analysis" under the Publish button area |
| 3 | Click it | A box reads "Deprecate this analysis?" and "Scheduled runs stop and every view shows the notice. Reports that cite its versions keep working." with Cancel and a danger-styled Deprecate; no overlay |
| 4 | Click Cancel, then click the link again and click Deprecate | URL `/analyses/tests-pending-at-discharge`; the Document view shows; under the head a band reads "Deprecated on <today's date as Oct 23, 2026> by <a name>"; the badge reads Deprecated; the head has no Save version, Publish or Run |
| 5 | Click Editor | The same band; clicking a block and typing `x` changes nothing; no Run block, Add block, Delete or Add to document controls; the parameters are text |
| 6 | Click Runs | The same band; no Run button and no Re-run button |
| 7 | Click History | The same band; the Working copy row reads "Read only · deprecated"; selecting 1.0 shows Open read-only and no Restore |
| 8 | Open `$T/publish` | Redirected to `/analyses/tests-pending-at-discharge` (the Document) |
| 9 | Open http://localhost:5184/analyses and find "Tests Pending at Discharge" | Its status reads Deprecated |
| 10 | `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` | Both exit 0 |
| 11 | `grep -rnE "#[0-9a-fA-F]{6}" apps/web/src --exclude=theme.css` and `grep -rnE "<(button|input|select|textarea|table|nav|aside|dialog|kbd)[ >]" apps/web/src --include=*.tsx --exclude=*.test.tsx --exclude=UserMenu.tsx` | No output from either |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker rm -f titration-pg-validate titration-hfs-validate
```
