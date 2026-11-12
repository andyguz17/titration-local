# Validation 03 · Show code, the one editor and Unsaved changes

Feature: `analysis-workbook` · Epic: `03-editor` · Ticket: `03-show-code-and-unsaved`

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

- Docker Desktop running; ports 5484, 5162 and 5184 free. Browser at 1440 × 900. `TPAD` as in validation 01 of this epic.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5184/analyses/TPAD; click row 2; read the detail | A "Show code" toggle; no editor visible; the table below |
| 2 | Click "Show code" | A code editor with numbered lines appears (the design system paints the numbers from `data-line`: every `.cm-line` has `data-line="1"`, `"2"`, …; there is no gutter element) above the table showing SQL that contains `v_pending_at_discharge`; a Copy button; the toggle now reads "Hide code" |
| 3 | Count the editor elements on the page (`document.querySelectorAll('.cm-editor').length`) | 1 |
| 4 | Click at the end of the last line in the editor and type `-- note` | Row 2's meta line now reads "Unsaved changes" (amber, not the previous "3,917 rows · 0.8 s"); the detail label line shows "Unsaved changes"; the head shows "Unsaved changes" next to the disabled Save version |
| 5 | Click row 3, then row 2 | The editor still shows the text with `-- note`; the three marks are still there |
| 6 | Click "Data 7" in the list head, then "Blocks 9", then row 2 | The edit is still there |
| 7 | Remove the typed `-- note` so the text equals the original | The three marks disappear; row 2's meta reads "3,917 rows · 0.8 s" again |
| 8 | Type `-- note` again; reload the page | The browser shows its leave-page prompt; confirm leaving |
| 9 | After the reload, click row 2 and "Show code" | The SQL without `-- note`; no "Unsaved changes" anywhere |
| 10 | Reload again without any edit | No prompt |
| 11 | Click row 1, "Show code", type a new line `Third paragraph.` at the end | The prose under the editor shows a third paragraph "Third paragraph."; the marks appear on row 1, the detail and the head |
| 12 | Click row 3 with the code still open | The editor shows row 3's Python; still 1 editor element on the page |
| 13 | `pnpm --filter @titration/web build`; `grep -l "@codemirror" apps/web/dist/assets/*.js` | At least one file listed, and the largest JavaScript asset of `apps/web/dist/assets/` is not among them (CodeMirror is in its own chunk) |
| 14 | Browser console | No error |
| 15 | `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` | Both exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker rm -f titration-pg-validate
```
