# Validation 04 · Add to and Remove from document

Feature: `analysis-workbook` · Epic: `03-editor` · Ticket: `04-in-and-out-of-document`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-workbook`, each server in its own terminal (PowerShell: `$env:NAME = "value"` before each command).

```sh
docker run --name titration-pg-validate -e POSTGRES_PASSWORD=titration -e POSTGRES_DB=titration -p 5484:5432 -d postgres:17
pnpm --filter @helios/ui build
pnpm --filter @titration/titration build
ConnectionStrings__titration="Host=localhost;Port=5484;Username=postgres;Password=titration;Database=titration" pnpm --filter @titration/titration dev
services__titration__http__0=http://localhost:5162 pnpm --filter @titration/web dev --port 5184 --strictPort
```

Ready when: `curl -s http://localhost:5162/health` has `"database":"available"` and `GET http://localhost:5184/` answers 200.

## Preconditions

- Docker Desktop running; ports 5484, 5162 and 5184 free. Browser at 1440 × 900. `TPAD` as in validation 01 of this epic. A fresh database.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5184/analyses/TPAD; click row 3 | The first action of the detail reads "Remove from document"; no band above the body; row 3 has no "Not in document" |
| 2 | Click "Remove from document" | Row 3 now shows "Not in document" at its right edge; a band above the body reads "Not in document" with a button "Add to document"; the first action now reads "Add to document" |
| 3 | Reload the page; click row 3 | Same as step 2 |
| 4 | Click "Add to document" in the band | The band and the row mark disappear; the first action reads "Remove from document" |
| 5 | Reload; click row 3 | Same as step 4 |
| 6 | Click row 2, "Show code", type `-- x` at the end; click row 3; click "Remove from document" | Row 2 still reads "Unsaved changes"; row 3 shows "Not in document" |
| 7 | Click "Add to document" in the actions row | Row 3's mark gone; row 2 still "Unsaved changes" |
| 8 | Stop the titration service; click "Remove from document" on row 3 | The row does not change; a notice with a message appears on the page; the console has no uncaught error |
| 9 | Start the service; click "Remove from document" again, then "Add to document" | Both work as in steps 2 and 4 |
| 10 | `curl -s http://localhost:5162/analyses/TPAD` | Block 3 `inDocument` true |
| 11 | `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` | Both exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker rm -f titration-pg-validate
```
