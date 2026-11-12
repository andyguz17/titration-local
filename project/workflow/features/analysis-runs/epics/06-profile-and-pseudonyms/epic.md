# Epic 06 · Profile and pseudonyms

Feature: `analysis-runs` · Status: see `state.json`

## Goal

In the Data segment each view is profiled for the analysis's parameters: rows, weeks, the weekly bars, "What stands out", and the columns table with how full each column is, its most common value and Break down by this, which adds a compute block out of the Document with the breakdown already run. The provider-name scope is a typed setting with the default "pseudonyms", every response says which scope it was read under, and the new screens work in the dark theme.

## Why this is one testable unit

A person opens the Data segment, selects the pending view, reads the profile next to `Workbook-Editor-Data.dc.html`, presses Break down by this on `service_line`, lands on the new block with its table, and switches to dark. The scope is read through the API and the configuration.

## Start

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

Open: http://localhost:5184/analyses/tests-pending-at-discharge/editor?segment=data at 1440 × 900 next to `docs/design/mockups/analysis/Workbook-Editor-Data.dc.html`. Ready when: `curl -s http://localhost:5162/health` answers 200 with `"hfs":"ready"`.

## Scenarios

### S1 · Profile a view

- Given: the Data segment with the analysis's period Jul 1 – Sep 30, 2026
- When: the person selects `v_pending_at_discharge`
- Then: "For your parameters · Jul 1 – Sep 30 · all service lines" with the tiles Rows (N in the period, thousands separator) and Weeks (13 or 14), the weekly bars with one bar per week and a hover value, the line "What stands out: X% of rows have no hours_to_result", and the columns table "Columns · 9 · how full, and the most common value" with Column, Meaning, Filled (percentage) and Most common (value and its share) per column and a Break down by this button on each; no Discharges or Tests tiles, no holiday mark

### S2 · Break down by this

- Given: S1
- When: the person presses Break down by this on `service_line`
- Then: the page switches to Blocks with a new compute block selected, out of the Document, titled "By service_line", its code reading the view and grouping by `service_line`; the block runs by itself once and shows a table with one row per service line and a count; its row reads "Not in document"

### S3 · Pseudonyms

- Given: any run result that lists providers
- When: the person reads it, or downloads it
- Then: provider values are `PR-` pseudonyms everywhere; `GET /analyses/{id}/runs/{runId}` carries `"providerNames":"pseudonyms"`; the service log at start-up says the scope it runs under

### S4 · Dark

- Given: the Editor with a run, the Runs segment, the Data profile
- When: the theme is switched to dark
- Then: every new screen reads with the dark tokens: no light surfaces, status text keeps its soft fill, the chart series and the dimmed results stay legible

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-view-profile` | M | epic 05 | `GetViewProfile` computed in HFS; the profile in the Data segment |
| `02-break-down-by-this` | M | 01 | The button, the generated compute block out of the Document, its first run |
| `03-pseudonym-scope-and-dark` | S | 02 | `Analyses:ProviderNames` typed option, the field in responses, dark theme tests on the new screens |
