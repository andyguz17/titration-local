# Epic 01 · HFS and views

Feature: `analysis-runs` · Status: see `state.json`

## Goal

HFS (the FHIR server) runs as part of the stack, Titration reaches it through one adapter, and the Data segment of an analysis lists the views that actually exist in HFS for the Organization, with their columns, three sample rows and the row count. A development-only command generates the Northgate TPAD bundle and loads it, so anyone can reproduce the data. The seeded view catalog of `analysis-workbook` is gone: with an empty HFS the Data segment says so.

## Why this is one testable unit

A person starts the stack, loads the TPAD bundle with one command, opens the Data segment of Tests Pending at Discharge and sees the seven TPAD views with real columns and rows; stops HFS and sees the unavailable notice; loads nothing into a fresh HFS and sees the empty state. Everything is observed through the page, `/health` and the CLI's output.

## Start

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-runs`, each server in its own terminal (PowerShell: `$env:NAME = "value"` before a command).

```sh
docker run --name titration-pg-validate -e POSTGRES_PASSWORD=titration -e POSTGRES_DB=titration -p 5486:5432 -d postgres:17
# HFS standalone: the exact `docker run` in services/titration/README.md, section "HFS", with --name titration-hfs-validate and host port 5171
pnpm install --frozen-lockfile
pnpm --filter @titration/fhir-load generate --out packages/fhir-load/out
pnpm --filter @titration/fhir-load load packages/fhir-load/out --url http://localhost:5171 --organization northgate-health
pnpm --filter @helios/ui build
pnpm --filter @titration/titration build
ConnectionStrings__titration="Host=localhost;Port=5486;Username=postgres;Password=titration;Database=titration" Hfs__BaseUrl=http://localhost:5171 pnpm --filter @titration/titration dev
services__titration__http__0=http://localhost:5162 pnpm --filter @titration/web dev --port 5184 --strictPort
```

Open: http://localhost:5184/analyses, "Pending at discharge", "Tests Pending at Discharge", segment Data, at 1440 × 900 next to `docs/design/mockups/analysis/Workbook-Editor-Data.dc.html`. Ready when: `curl -s http://localhost:5162/health` answers 200 with `"hfs":"ready"`.

## Scenarios

### S1 · The stack knows HFS

- Given: the stack started as above
- When: the person reads `curl -s http://localhost:5162/health`
- Then: the answer has `"status":"ok"`, a `database` field that is not `unavailable` and `"hfs":"ready"`; `apphost/README.md` lists an `hfs` resource on port 5170 with a health check

### S2 · Load the TPAD data

- Given: HFS freshly started and empty
- When: the person runs `generate` and then `load` as in Start
- Then: `load` prints one line per bundle with the count of resources accepted, the last one reading `Loaded` with no error; running `load` again prints that the Organization already holds the bundle and loads nothing

### S3 · Views from HFS in the Data segment

- Given: the data loaded
- When: the person opens the Data segment of Tests Pending at Discharge
- Then: the list reads Data 7 and names `v_pending_at_discharge`, `encounters`, `lab_orders`, `lab_results`, `lab_reports`, `test_catalog`, `providers`; selecting `v_pending_at_discharge` shows its description, a columns table whose first rows are `encounter_id`, `discharge_ts`, `service_line`, three sample rows with pseudonymous ids (`enc-`, `PR-` prefixes), and "3 of N rows" where N is above 1,000; Query this view still adds a query block

### S4 · HFS has no views

- Given: a fresh HFS with nothing loaded
- When: the person opens the Data segment
- Then: the list reads Data 0 and the detail says "No views yet. Views arrive in HFS through Sources and Transforms." with no sample rows and no error

### S5 · HFS is down

- Given: S3, then `docker stop titration-hfs-validate`
- When: the person reloads the Data segment
- Then: the detail says "Views are not available right now." with Retry; `/health` reads `"hfs":"unavailable"`; the Blocks segment still opens and shows the blocks; after `docker start titration-hfs-validate` and Retry, the views are back

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-hfs-in-aspire` | M | none | The `hfs` Aspire resource, the standalone command, `Hfs` typed options, `/health` reports it |
| `02-fhir-load-cli` | M | 01 | `packages/fhir-load`: deterministic Northgate TPAD bundle and views, and a loader |
| `03-hfs-views-adapter` | L | 02 | `IAnalysisDataSource` with the HFS adapter: list views, columns, sample rows, count, data as of; the seeded catalog retired |
| `04-data-segment-from-hfs` | M | 03 | The Data segment reads the views endpoint with the empty and unavailable states |
