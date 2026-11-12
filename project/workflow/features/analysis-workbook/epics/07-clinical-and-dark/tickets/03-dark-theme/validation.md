# Validation 03 · Dark theme on every analyses page

Feature: `analysis-workbook` · Epic: `07-clinical-and-dark` · Ticket: `03-dark-theme`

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

- Docker Desktop running; ports 5484, 5162 and 5184 free. Browser at 1440 × 900. A fresh database. `TPAD` = the id of `Tests Pending at Discharge`.
- "Dark" below means: `document.documentElement` carries the dark class or attribute the theme toggle sets, the page background computes to a dark colour (luminance under 0.2), and no element larger than 200 × 50 px computes to a background lighter than luminance 0.5.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5184/analyses; use the topbar theme toggle to set dark | The page is dark; the folder list, the head, the filter, the table rows and the row menu (open one) are dark |
| 2 | Open http://localhost:5184/analyses/new; click "Start from the data" | Both the template detail (go back to it) and the data detail are dark, the selects and inputs included |
| 3 | Open http://localhost:5184/analyses/TPAD/editor; click row 6; "Show code" | The block list, the detail, the code editor (its gutter and background), the chart (its grid and series visible against the dark background) are dark |
| 4 | Click row 2 | The table and its footer dark; click row 9: the stat tiles dark |
| 5 | Click row 1 | The muted draft text is readable against the dark background; the band and the two buttons dark |
| 6 | Click "Delete" on any block | The confirmation box is dark; Cancel |
| 7 | Click "Data 7"; click `v_pending_at_discharge` | The columns table and the sample rows dark |
| 8 | Open http://localhost:5184/analyses/TPAD/document | The index, the source line, the sections, the chart and the tables dark |
| 9 | Compare steps 3 and 8 with `docs/design/mockups/analysis/Workbook-Dark.dc.html` | Same surfaces, same text colours, same chart treatment |
| 10 | Toggle back to light | Every page returns to light |
| 11 | `grep -rn "#[0-9a-fA-F]\{3,6\}\b" apps/web/src/pages/analyses/` | No match |
| 12 | `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` | Both exit 0 |
| 13 | `git -C /home/andres/Helios/titration/.claude/worktrees/analysis-workbook status --porcelain packages/ui` | If any file is listed, `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` both exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker rm -f titration-pg-validate
```
