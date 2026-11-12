# Validation 02 · The Runs segment pages

Feature: `analysis-runs` · Epic: `04-runs-segment` · Ticket: `02-runs-segment-pages`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-runs`, each server in its own terminal (PowerShell: `$env:NAME = "value"` before a command).

```sh
docker run --name titration-pg-validate -e POSTGRES_PASSWORD=titration -e POSTGRES_DB=titration -p 5486:5432 -d postgres:17
# HFS standalone: the exact `docker run` of services/titration/README.md, section "HFS", with --name titration-hfs-validate and host port 5171
pnpm install --frozen-lockfile
pnpm --filter @titration/fhir-load generate --out packages/fhir-load/out
pnpm --filter @titration/fhir-load load packages/fhir-load/out --url http://localhost:5171 --organization northgate-health
docker build -t titration-analysis-runtime:1 -f services/titration/Titration.Infrastructure/Analyses/Runtime/Dockerfile services/titration
pnpm --filter @helios/ui build
pnpm --filter @titration/titration build
ConnectionStrings__titration="Host=localhost;Port=5486;Username=postgres;Password=titration;Database=titration" Hfs__BaseUrl=http://localhost:5171 pnpm --filter @titration/titration dev
services__titration__http__0=http://localhost:5162 pnpm --filter @titration/web dev --port 5184 --strictPort
```

Ready when: `curl -s http://localhost:5162/health` answers 200 with `"hfs":"ready"` and `GET http://localhost:5184` answers 200.

## Preconditions

- Docker Desktop with Linux containers; ports 5486, 5171, 5162, 5184 free. Browser 1440 × 900.
- `H` means `-H "X-Organization-Id: northgate-health" -H "Content-Type: application/json"`; `A` means `http://localhost:5162/analyses/tests-pending-at-discharge`.
- Create an ok run (`curl -s -X POST $H -H "Idempotency-Key: v421" -d '{}' $A/runs`, poll until `ok`) and a failed run (key `v422`, body `{"blocks":[{"id":"tests-pending-at-discharge-b2","code":"select collected_ts from v_pending_at_discharge"}]}`, poll until `failed`).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5184/analyses/tests-pending-at-discharge/runs | The views line segmented reads Editor, Document, Runs 2 (no History); the list has two rows; the first row's trigger line is a person's name, its name is a weekday, month, day and time, its outcome reads "failed" and a red line starts "Failed:"; the second row reads "ok" with a second line "v1.2.0 · Jul 1 – Sep 30 · All" |
| 2 | Look at the filters and the foot | "All 2", "Failed 1", "Previews 0" as a square segmented control; the foot reads "Runs every Monday at 06:00, America/Chicago" with a Change button disabled whose hover hint reads "Arrives with schedules" |
| 3 | Click the ok run | The detail head reads "Run · person · ok" and the run's name; a small text with the run id starting `run_`; buttons Compare (disabled, hint "Arrives with compare"), Re-run (enabled), Pin to a report (disabled, hint "Arrives with reports"); a facts list with Triggered by, Started (date time · N s), Version v1.2.0, Data as of, Parameters "Jul 1 – Sep 30, 2026 · All"; no "Value set" fact |
| 4 | Below the facts | A square segmented control with items including `pending`, `summary`, `by_provider`, `trend`, `tail`, `top_tests`; `pending` shows a table with a Download CSV button |
| 5 | Click the failed run | The head reads "Run · person · failed"; an error block with the reason; a list of blocks where block 2 reads "failed · Failed: …" and block 3 reads "Not run · stopped after block 2 failed" |
| 6 | Click Failed | Only the failed run is listed; click Previews: the list reads "No preview runs."; click All: two rows |
| 7 | Open http://localhost:5184/analyses/pending-by-weekday/runs | "No runs yet." with a Run button; Runs 0 in the views line; no schedule line |
| 8 | `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` | Both exit 0 |
| 9 | `grep -rnE "#[0-9a-fA-F]{6}" apps/web/src --exclude=theme.css` (theme.css holds the colour tokens) and `grep -rnE "<(button|input|select|textarea|table|nav|aside|dialog|kbd)[ >]" apps/web/src --include=*.tsx --exclude=*.test.tsx --exclude=UserMenu.tsx` (UserMenu.tsx is shell code from before this feature) | No output from either |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker rm -f titration-pg-validate titration-hfs-validate
```
