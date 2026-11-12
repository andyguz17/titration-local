# Validation 01 · Clinical draft marker and review

Feature: `analysis-workbook` · Epic: `07-clinical-and-dark` · Ticket: `01-clinical-draft-review`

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

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5184/analyses/TPAD/editor | Row 1's meta reads "Clinical draft · needs review" in an amber colour (not the muted grey of row 2's meta); the head shows "1 clinical draft" |
| 2 | Row 1 selected; read the detail | The label line "1 · Commentary" with the flag "Clinical draft · needs review"; the two paragraphs in a muted colour (lighter than row 2's table text); under them a band reading "Drafted by the assistant from Discharge checklist policy.pdf · accepted by Maya Okafor · 2026-10-07" with an assistant glyph, and two buttons "Request changes" and "Approve" (Approve looks primary) |
| 3 | Open http://localhost:5184/analyses/TPAD/document | The first section's prose is muted and the text "Clinical draft · needs review" sits under its heading; no Approve or Request changes button on the page |
| 4 | Back to the Editor; press "Request changes" | Row 1 reads "Clinical draft · changes requested" (amber); the flag the same; the band reads "Changes requested by Maya Okafor · <today's date in the 2026-10-21 style>" followed by "Drafted by the assistant from Discharge checklist policy.pdf"; only "Approve" remains; the head still "1 clinical draft" |
| 5 | Reload; click row 1 | Same as step 4 |
| 6 | Click "Show code", type `Edited.` on a new line; press "Approve" | Row 1 reads "Unsaved changes"; no flag about the draft; no band; the paragraphs in the normal text colour; the head has no clinical draft tag and shows "Unsaved changes"; the editor still shows `Edited.` |
| 7 | Reload (confirm the leave prompt); click row 1 | No meta on row 1; no flag; no band; normal colour; no head tag |
| 8 | `curl -s http://localhost:5162/analyses/TPAD` | Block 1 `clinicalDraft` null; `clinicalDrafts` 0 |
| 9 | Open http://localhost:5184/analyses; "Pending at discharge" | "Tests Pending at Discharge" row still Published (nothing else changed) |
| 10 | Browser console across the steps | No error |
| 11 | `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` | Both exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker rm -f titration-pg-validate
```
