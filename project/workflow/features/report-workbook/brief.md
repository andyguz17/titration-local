# Report workbook

Slug: `report-workbook` · Created: 2026-11-11 · Branch: `feat/report-workbook` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/report-workbook` · Slot: 4 (web 5574, titration 5562, assistant 3400, hfs 5570)

Feature brief (repo): `docs/modules/03-report/report-workbook/brief.md`. Where this file and that one disagree, this file wins: it records what was decided on 2026-11-11.

## Request

"report-workbook" (the first feature of the Report module), together with a change to the workflow: implement every ticket first, then validate the whole feature with several validators at once and fix what fails. The workflow change is already applied to `/execute`; this folder is written for it.

## Understanding

The stewardship lead opens Reports, sees the library (empty at first), and creates a report from the Executive briefing template by choosing a published analysis and one of its real runs. In the Editor they write each section and place numbers, tables and figures of that run by typing `=` or pressing Insert, which switches the left list to From the run; a placed number shows where it comes from. Visual and Source are two views of the same text, and Document shows the report as readers will see it. Nothing is seeded: with no published analysis or no run the pages say so, and every control that belongs to a later feature is drawn in its place, disabled, with "Later".

## Scope

In:
- The Reports library: status filter, search, plain list, and its empty, loading, error and unavailable states, light and dark.
- New report: the Executive briefing template, step 1 the published analyses, step 2 the finished runs of the chosen analysis, Title, Create; the states with no published analysis and with no run.
- The Editor: Sections | From the run, the section with Visual | Source, the toolbar, text saved as the person writes, `=` and Insert picking from the From the run list, a placed number with its source strip, tables and figures at full width with their source line, the Sources appendix written by Titration.
- Source: a Markdown writing surface in `@helios/ui` with `{{output.field}}` tokens and `::table` / `::figure` lines, in step with Visual.
- Document: index on the left, text at reading width, tables and figures at full width.
- The Reports API in `services/titration` with its own tables; a report stores references to the run, never values.
- Home stops showing the hard-coded "Q3 2026 Executive Briefing" rows; it shows real reports or nothing.

Out:
- Any seeded report, analysis or run (decision 1). The sample analyses that already exist in the service are not touched.
- Approver, the viewer role, Send for review, Save version, Comments, History: drawn disabled with "Later" (decision 2; `report-review-and-approval`, pending row 190).
- Draft with assistant, Ask to add, the Plan in the Conversation: `report-assistant`. Drawn disabled with "Later".
- Copy an earlier report, Start empty, the other templates, Add section: drawn disabled ("Later release" in a choice list, "Later" on a button).
- Key numbers (pending row 189). Choosing rows or columns of a table, figure settings (pending row 191).
- A single cell of a table as a number: numbers come from the scalar values of the run's summary outputs; tables are placed whole.
- What a report shows when its analysis is deleted (pending row 183 stays open).
- Export, a newer run, revisions.
- No release is planned by this feature.

## Decisions from the briefing

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | Where do the numbers of the sample report come from, given that no run is stored in a new database? | Nothing is seeded: no report, no run. When there is nothing, the page shows its empty state. Validations create their data through the product: a real run of a published analysis, then a report | Andy: "No queremos mentir ni sembrar data"; the only seeded data is what the deploy loads into HFS |
| 2 | Who is the Approver when there are no people or roles? | Nobody. Everything that needs identity, roles or a later feature is drawn in its place, disabled, with "Later" ("Later release" in a choice list). The Approver column reads "—". The viewer scenario is dropped; Reports actions still go through the web's `can()` guard | Andy: the product must not lie about what exists; nobody can be an approver while nobody has a role |
| 3 | How does a person pick a number, table or figure of the run? | `=` or Insert switches the left list to From the run with its search focused (numbers for `=` and Insert › Number, tables for Insert › Table, figures for Insert › Figure); picking one places it at the cursor and the list goes back to Sections, as Esc does | Drawn as three options on a proposal canvas; the list in place was liked but judged complicated, the Command palette covers the text |
| 4 | Fold into the Report canvas | Canvas v16, brief v3, commit `6e9a0ab3` on the branch | Explicit yes on the exact list of changes |
| 5 | Structure | 6 epics, 14 tickets, including Home's fake report rows (06/02) | Confirmed 2026-11-11 |

Settled by the analyst from the repo (not asked):
- A report's stored form is each section's Markdown source. On save the service reads the `{{ref}}` tokens and `::table ref` / `::figure ref` lines, rejects a ref the report's run does not have, and keeps the references in a bindings table. A binding is `(report, section, kind, ref)` and resolves through the report's `(analysis, run)`; the value is read from the stored run output when the report is read.
- A section has two states: `empty` (no text) and `written`. The feature brief's "Draft" state has no control that would set it and is not built.
- Section text saves itself 800 ms after the last change and when the section loses focus.
- A report is created as version `1.0.0`, status `draft`. No other status can be reached in this feature; the filter still offers them.
- Routes: `/reports`, `/reports/new`, `/reports/:id` (default view: Editor for a draft, Document otherwise), `/reports/:id/editor`, `/reports/:id/document`.

## API contract (services/titration)

Every request carries `X-Organization-Id`; creates take `Idempotency-Key`, as `/analyses` does. Errors use the service's existing error shape with a stable `code`.

| Method and path | Use case | Answer |
|---|---|---|
| `GET /reports?status=<draft\|in-review\|approved\|published>&search=<text>` | List reports | 200 `{ "reports": [ { id, title, templateId, status, version, dataAsOf, approver (always null), waitingFor ("N sections empty" or null), updatedAt, analysis: { id, name }, runId } ] }`, newest first |
| `GET /reports/templates` | List report templates | 200 `{ "templates": [ { id, name, availability ("ready" \| "later"), summary, sections: [ { title, intent, needs: [..] } ] } ] }`; `executive-briefing` is the only `ready` one |
| `GET /reports/sources/analyses` | List published analyses | 200 `{ "analyses": [ { id, name, folder, version } ] }`, published only |
| `GET /reports/sources/analyses/{analysisId}/runs` | List runs of an analysis | 200 `{ "runs": [ { id, ranAt, dataAsOf, trigger, version } ] }`, whole-analysis runs that finished ok, newest first; 404 `analysis_not_found` |
| `GET /reports/sources/analyses/{analysisId}/runs/{runId}/outputs` | List outputs of a run | 200 `{ "numbers": [ { ref, title, value, output } ], "tables": [ { ref, title, output, rows } ], "figures": [ { ref, title, output } ] }`; 404 `run_not_found` |
| `POST /reports` body `{ templateId, analysisId, runId, title }` | Create report from template | 201 the report (below); 422 `title_required`, `template_not_available`, `analysis_not_published`, `run_not_found` |
| `GET /reports/{id}` | Get report | 200 `{ id, title, templateId, status, version, dataAsOf, approver, updatedAt, analysis: { id, name, version }, run: { id, ranAt, dataAsOf }, sections: [ { id, kind ("section" \| "appendix"), title, intent, needs, state ("empty" \| "written"), source, bindings: [ { ref, kind ("number" \| "table" \| "figure"), title, value or payload, source: { output, analysisName, version, runId, ranAt, dataAsOf } } ] } ] }`; the last section is the `appendix` "Sources", written by the service from the bindings; 404 `report_not_found` |
| `PUT /reports/{id}/sections/{sectionId}` body `{ source }` | Update section text | 200 the section as in Get report; 422 `unknown_binding` naming the ref; 404; 409 `section_read_only` for the appendix |

`ref` is `<output>.<field>` for a number and `<output>` for a table or a figure. When the database is down the endpoints answer 503 as the rest of the service does (ADR 0011).

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `services/titration` | The Reports feature folder, migrations, OpenAPI | `.agents/skills/backend/SKILL.md`, ADR 0005, 0011, 0014, 0015, 0019; `Titration.Api/Analyses/AnalysesEndpoints.cs`, `Titration.Application/Analyses/`, `Titration.Infrastructure/Analyses/Runs/NpgsqlRunReader.cs`, `Titration.Application/Analyses/OutputPayload.cs`, `Titration.Infrastructure/Database/Migrations/`, `Titration.Tests/Analyses/` |
| `apps/web` | Pages, services, store, routes, Home | `.agents/skills/ui/SKILL.md`, ADR 0013; `src/pages/analyses/` (the pattern), `src/pages/reports/`, `src/services/analyses/index.ts`, `src/stores/analyses.ts`, `src/shell/router.tsx`, `src/shell/permissions.ts`, `apps/web/README.md` |
| `packages/ui` | The Markdown writing surface; gaps found while building pages are fixed here | `packages/ui/README.md`, `src/components/rich-text/`, `src/components/document-view/`, `src/components/value-chip/`, `src/screens/report-document.screen.tsx` |
| `docs/` | Feature brief status, module README, ROADMAP line | `docs/modules/03-report/README.md`, `ROADMAP.md` |

Design: `docs/design/modules/03-report/brief.md` v3 (walkthrough points 1, 2, 3, 5, 6, 7, States, Decision log) and the artboards in `docs/design/mockups/report/`: `Main`, `Main-Empty`, `Create`, `Create-No-Analysis`, `Create-No-Run`, `Create-Empty`, `Editor`, `Editor-Pick`, `Editor-Source`, `Document`. Artboard copy is guidance: when a text would be untrue in the product, use honest existing wording and say so in the report.

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-reports-service` | The Reports API: create a report from a real run, read it, write a section with numbers from the run | 4 |
| `02-library` | The Reports page lists reports with filter and search, in every state | 2 |
| `03-new-report` | A report is created in two steps and opens in the Editor | 1 |
| `04-editor-visual` | Sections are written and numbers, tables and figures of the run are placed | 3 |
| `05-source` | The same section as Markdown, in step with Visual | 2 |
| `06-document` | The reading view, and Home without invented reports | 2 |

## Design gaps recorded

Folded into the Report canvas v16 and the Report brief v3 on the branch (commit `6e9a0ab3`). Pending rows raised in `docs/design/05-pending.md`: 189 (Key numbers), 190 (controls that wait for people and roles), 191 (how much of a table, figure settings). Rows 42, 48, 55 and 188 noted for the Report canvas.

## Open questions

None. The briefing does not end with open questions.
