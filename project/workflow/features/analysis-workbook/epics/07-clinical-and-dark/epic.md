# Epic 07 · Clinical draft, permission guard and dark

Feature: `analysis-workbook` · Status: see `state.json`

## Goal

The seeded clinical draft shows as drawn in `Workbook-Clinical.dc.html`: the amber marker in the list, "1 clinical draft" in the head, the draft text in muted colour with its provenance, Request changes and Approve. Approve clears everything; Request changes turns the marker into "changes requested" (pending row 83). Every action of the analyses pages passes through one permission guard that always answers yes (Decision 2). The library, New analysis, the Editor and the Document follow the dark theme as `Workbook-Dark.dc.html`.

## Why this is one testable unit

A person opens the seeded analysis, sees the draft, presses Request changes and Approve and watches the marks change; switches the theme and compares every page with the dark artboard.

## Start

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-workbook`, each server in its own terminal (PowerShell: `$env:NAME = "value"` before each command).

```sh
docker run --name titration-pg-validate -e POSTGRES_PASSWORD=titration -e POSTGRES_DB=titration -p 5484:5432 -d postgres:17
pnpm install --frozen-lockfile
pnpm --filter @helios/ui build
pnpm --filter @titration/titration build
ConnectionStrings__titration="Host=localhost;Port=5484;Username=postgres;Password=titration;Database=titration" pnpm --filter @titration/titration dev
services__titration__http__0=http://localhost:5162 pnpm --filter @titration/web dev --port 5184 --strictPort
```

Open: the seeded analysis's Editor at 1440 × 900 next to `docs/design/mockups/analysis/Workbook-Clinical.dc.html` and `Workbook-Dark.dc.html`. Ready when: row 1 reads "Clinical draft · needs review".

## Scenarios

### S1 · The clinical draft

- Given: the seeded analysis in the Editor
- When: the person selects block 1
- Then: row 1's meta reads "Clinical draft · needs review" in amber; the head shows "1 clinical draft"; the detail label carries the flag "Clinical draft · needs review", the two paragraphs are in the muted draft colour, and the band under them reads "✦ Drafted by the assistant from Discharge checklist policy.pdf · accepted by Maya Okafor · 2026-10-07" with the buttons Request changes and Approve

### S2 · Request changes, then Approve

- Given: S1
- When: the person presses Request changes, then Approve
- Then: after Request changes, row, flag and band read "changes requested" ("Changes requested by Maya Okafor · <today>" in the band) and only Approve remains; after Approve, the amber text, the flag, the band and the head's "1 clinical draft" are gone and the paragraphs read in the normal colour; a reload keeps it

### S3 · Dark

- Given: the theme toggle set to dark
- When: the person opens the library, New analysis, the Editor (with the code open and the chart selected) and the Document
- Then: every surface follows the theme, including the code editor, the tables and the chart, as in `Workbook-Dark.dc.html`; no light patch

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-clinical-draft-review` | M | `03-editor/02-blocks-and-outputs`, `01-analyses-service/06-clinical-draft-commands` | The marker, the muted draft, the provenance band, Approve, Request changes |
| `02-permission-guard` | S | `03-editor/05-add-delete-move`, `02-library/03-folders-and-states`, `07-clinical-and-dark/01-clinical-draft-review` | `can(action)` in the shell, always yes, used by every action of the analyses pages |
| `03-dark-theme` | S | `06-document/01-document-view`, `05-data-segment/01-data-segment`, `07-clinical-and-dark/01-clinical-draft-review`, `04-new-analysis/02-start-from-the-data` | The dark pass on every analyses page, fixes in `packages/ui` when a part leaks a light value |
