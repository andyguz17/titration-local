# Epic 03 · Run in the Editor

Feature: `analysis-runs` · Status: see `state.json`

## Goal

In the Editor the person changes the period or the service line in place, sees "Parameters changed" on the blocks and Run turn primary, presses Run or Run block, watches the rows run with their elapsed time while the old results dim, and gets the new results with their source line, several outputs behind a segmented control, and a red row with the reason and Show details when a block fails.

## Why this is one testable unit

A person opens Tests Pending at Discharge next to the artboards, edits the period, runs, follows the run on screen, reads the source lines, breaks a query and sees the error, all through the page. Reloading shows what persisted (results, parameters) and what did not (code edits).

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

Open: http://localhost:5184/analyses/tests-pending-at-discharge/editor at 1440 × 900 next to `docs/design/mockups/analysis/Workbook-Editor.dc.html`, `Workbook-Editor-Python.dc.html`, `Workbook-Manual.dc.html`. Ready when: `curl -s http://localhost:5162/health` answers 200 with `"hfs":"ready"` and the page shows the blocks.

## Scenarios

### S1 · Run the analysis

- Given: the analysis never run (every row reads "Not run yet")
- When: the person presses Run in the head
- Then: Run disables with the hint "A run is in progress"; rows turn to "Running · N s" one after another in order, with the elapsed count moving; when done, every row shows its data line ("N rows · 0.8 s" style) and the selected block shows its result with the source line "Output <name> · Run <weekday Mon DD · HH:MM> · v1.2.0 · data as of <date time>"; Run is enabled again and not primary

### S2 · A parameter goes stale

- Given: S1
- When: the person changes the period on the views line to Aug 1 – Sep 30, 2026 and leaves the field
- Then: the views line shows the new period; every row of a query, compute, chart or measure block reads "Parameters changed" and the commentary row does not; Run is primary; no row runs by itself; reloading keeps the new period and the marks

### S3 · Run one block

- Given: S2, block 2 selected, its code edited (Show code, add a trailing comment)
- When: the person presses Run block
- Then: only block 2 runs (its row "Running", the others unchanged); when done its result and source line name the new run, its "Parameters changed" mark is gone and the other blocks keep theirs; the row still reads "Unsaved changes" and the editor bar reads "Code is not saved yet · Save version arrives later"

### S4 · Three outputs from one compute block

- Given: block 4 run
- When: the person selects it
- Then: a square segmented control with "By provider" and "Trend" (the titles the code gives), each with its own table and its own source line naming its output

### S5 · A block fails

- Given: block 2's code edited to `select collected_ts from v_pending_at_discharge`
- When: the person presses Run
- Then: row 2 turns red with "Failed: … collected_ts …"; the detail shows the reason and a Show details toggle that reveals the full message; rows 3 to 9 keep their previous results; Run is enabled; there is no Quick fix and no Fix with assistant

### S6 · The service is down

- Given: the titration service stopped
- When: the person reloads
- Then: the Shell notice says the service is unavailable, the stored results are still visible on the page, and Run and Run block are absent

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-parameters-in-place` | M | epic 02 | `SetParameters` endpoint; period and service line edited in place on the views line; "Parameters changed" rows; Run primary |
| `02-run-and-progress` | M | 01 | Run and Run block live; the run store with the one-second re-read; running rows, elapsed time, dimmed results; the editor hint |
| `03-results-and-source-line` | M | 02 | Results read from `result`; several outputs; the source line; the Document view follows |
| `04-block-error-state` | S | 03 | The red row, reason, Show details |
