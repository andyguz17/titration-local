# Analysis workbook

Slug: `analysis-workbook` · Created: 2026-10-21 · Branch: `feat/analysis-workbook` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/analysis-workbook`

## Request

`docs/modules/02-analysis/analysis-workbook/brief.md` (feature brief written by `/extract-features` on 2026-10-20): "Analyses exist in the product. A person opens Analyses from the sidebar and finds the hospital's library in folders, with each analysis's status, owner and last update. They start a new analysis from the TPAD template or from the data, and land in the Editor: the blocks on the left, the selected block on the right, one code editor, and every block either in the Document or out of it. They read the same analysis as a Document, top to bottom, with no code. A clinical reviewer sees the clinical draft and approves it or asks for changes. Everything is stored in the product's own service; block results come from a stored run until the engine arrives with `analysis-runs`, so the pages look as drawn from the first pull request and the engine replaces the data, not the screens."

## Understanding

When this is done the Analyses entry opens a real library: folders the hospital named, a table of analyses with status, owner and last update, a search over both, New folder and Move to…. New analysis creates a Draft from the Tests Pending at Discharge template or from the views the person picks, and lands in the Editor. The Editor shows the blocks on the left and the selected block on the right with its stored result, its code behind Show code in the one editor, and lets the person add, delete, move blocks and put them in or out of the Document. The Document reads the same analysis top to bottom without code. The clinical draft of the seeded analysis can be approved or sent back for changes. All of it is stored in `services/titration` on PostgreSQL and seeded with the Northgate sample. Nothing runs yet, nothing is versioned yet: the drawn buttons for those features are there but disabled, and code edits stay in the browser marked "Unsaved changes".

## Scope

In:
- `services/titration` gains PostgreSQL (database `titration` under Aspire, plain SQL migrations applied at start-up, 503 when the database is down) and the Analyses feature: folders, analyses, blocks, stored outputs, views with sample rows; the Northgate sample seeded by a data migration.
- Library page: folders with search and New folder, Unsorted for the rest; the selected folder's table (Analysis, Status, Owner, Updated) with the drawn status filter and Move to… on a row; the folder head with its sample "also here" counts; empty, loading, error and unavailable states.
- New analysis page: Templates (TPAD ready, four marked Later release) with Set it up; Start from the data with views, name, period and service line; both land in the Editor as a Draft.
- Editor: route per analysis, head with badge and title, the four drawn head buttons disabled with a hint, the views line, Editor / Document segmented; Blocks and Data segments; block list with number, type, title, meta line and the Not in document mark; the selected block with outputs from the stored run, Show code with the one code editor, Add to / Remove from document, add after, delete with confirmation, move up and down.
- Code edits live in the browser store only: "Unsaved changes" on the row, the detail flag and the head; the native browser prompt before leaving; a reload loses them.
- Data segment: the views the analysis reads with columns and sample rows, Query this view, Open in Explore link.
- Document view with the source line, index on the left, one section per in-document block, Edit on hover; Document by default for a published analysis, Editor for a draft.
- Clinical draft: marker in list, head and detail; provenance; Approve clears it; Request changes turns the marker into "changes requested" (no note).
- A permission guard `can(action)` in the web that always answers yes, so roles can plug in later without touching pages.
- Home's "Needs review" row and its recent analyses read from the Analyses tables.
- Dark theme on the library, the New analysis page, the Editor and the Document.

Out:
- Running anything, stale and running states, parameters in place, the "For your parameters" profile, Break down by this, live source lines: `analysis-runs` (Run and Run block are present and disabled).
- Save version, History, Publish, Deprecate, persisting code edits: `analysis-versions` (Save version and Publish present and disabled; the Runs and History segments absent).
- Ask, proposals, Ask ⌘I, the ✦ N marker, Describe it to the Assistant: `analysis-assistant` and `analysis-plans` (Ask present and disabled; the rest absent).
- Save as a view, Open in an analysis: Explore (pending rows 32 and 54).
- Roles, the Permission-limited state, the viewer scenario, "seen as the lead": no roles until an identity provider exists (pending row 87).
- A note or a task behind Request changes: Tasks (pending row 83).
- Live report and hook counts on the folder head: Report and CDS Hooks (sample counts here).
- The "Point-of-care Duplicates" analysis as a full sample: seeded as a row with blocks and no stored outputs (pending row 35 stays open).

## Decisions from the briefing

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | Where are analyses stored | PostgreSQL now: database `titration` in the Postgres Aspire already runs, plain SQL migrations applied at start-up in name order like `services/assistant`, the Northgate sample seeded by a data migration | First feature that writes; the feature brief and ADR 0011 already say PostgreSQL; the same mechanism serves the demo |
| 2 | How a tester switches roles | No roles. Every user has full permission. The web keeps one guard, `can(action)`, that always answers yes; the service checks no role | No role definition and no identity provider yet; roles come after the MVP. Viewer and lead scenarios leave the scope |
| 3 | What Request changes produces | Only the marker: row, detail flag and band read "Clinical draft · changes requested", the band records who asked and when; no note; Approve stays available | Chosen from the drawn options (option 1 of the temporary canvas); the note and the task arrive with Tasks |
| 4 | When a code edit is saved | Never, in this feature. Edits live in the browser store, marked "Unsaved changes" on the row, the detail flag and the head; Save version is drawn but disabled with the hint "Arrives with versions"; a debounced live run arrives with `analysis-runs` | Nothing is built that a later feature removes; saving is `analysis-versions` |
| 5 | Which actions are saved at once | Every action with a button: create analysis, folders, Move to…, add, delete, move blocks, in and out of the Document, Approve, Request changes. Only the code text waits | "Unsaved changes" speaks of code only; the demo stays solid |
| 6 | Drawn controls of later features | Drawn buttons are shown disabled with a hover hint naming the feature (Run, Run block: "Arrives with runs"; Save version, Publish: "Arrives with versions"; Ask: "Arrives with the Assistant"); navigation targets with no page behind (Runs, History segments) are absent | A disabled destination suggests a page that does not exist; a disabled button says what is coming |

Givens stated, not asked: the Organization comes from the existing sample context (Northgate Health); the contract is OpenAPI with generated web types (ADR 0015); handlers are named after the actions (ADR 0005); `@helios/ui` draws everything, including the delete confirmation (`AlertDialog`); the lifecycle is a field of the analysis that `analysis-versions` moves later; sample data carries pseudonyms only.

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `services/titration` | PostgreSQL, migrations, the Analyses feature (queries, commands, endpoints), OpenAPI, Home readers | `docs/decisions/0014-titration-service.md`, `0011-postgresql-service-persistence.md`, `0015-openapi-contract-titration-web.md`, `0005-cqrs-clean-boundaries.md`, `services/titration/README.md`, `services/titration/Titration.Application/Home/`, `Titration.Infrastructure/Home/`, `Titration.Api/Home/HomeEndpoints.cs`, `Titration.Tests/Home/`, `services/assistant/migrations/`, `services/assistant/src/database/infrastructure/`, `.agents/skills/backend/SKILL.md` |
| `apphost` | The `titration` database and its reference | `apphost/apphost.cs`, `apphost/README.md`, `.agents/skills/aspire-apphost/SKILL.md` |
| `apps/web` | `services/analyses/`, the `analyses` store, the pages under `pages/analyses/`, child routes, the permission guard | `docs/decisions/0013-web-app-architecture.md`, `apps/web/README.md`, `apps/web/src/shell/entries.ts`, `apps/web/src/shell/router.tsx`, `apps/web/src/services/home/index.ts`, `apps/web/src/services/titration/index.ts`, `apps/web/src/stores/home.ts`, `apps/web/src/pages/home/`, `apps/web/src/shell/boundary.test.ts`, `.agents/skills/ui/SKILL.md` |
| `packages/ui` | Only if an export the pages need is missing or wrong (fix there, never restyle in the app) | `packages/ui/src/index.ts`, `packages/ui/src/components/block/block.tsx`, `list-detail/list-detail.tsx`, `document-view/document-view.tsx`, `clinical-draft/clinical-draft.tsx`, `code-editor/`, `chart/chart-spec.ts` |
| Design | The artboards and brief this feature implements | `docs/design/modules/02-analysis/brief.md`, `docs/design/mockups/analysis/Main.dc.html`, `Create.dc.html`, `Create-Data.dc.html`, `Create-First.dc.html`, `Workbook-Editor.dc.html`, `Workbook-Editor-State.dc.html`, `Workbook-Editor-Code.dc.html`, `Workbook-Editor-Python.dc.html`, `Workbook-Manual.dc.html`, `Workbook-Editor-Data.dc.html`, `Workbook-Document.dc.html`, `Workbook-Clinical.dc.html`, `Workbook-Dark.dc.html`, `docs/design/05-pending.md` rows 17, 21, 35, 42, 48, 56, 57, 83 to 87 |

## Contract

Service endpoints (the Vite proxy maps `/api/titration/...` to them). Every response is JSON; errors are `{ code, message, correlationId }`. Every row is scoped to the Organization of the sample context. Times are ISO 8601 UTC; enums are lowercase kebab strings. Commands that create state require the `Idempotency-Key` header (any string up to 128 characters); the same key with the same body answers the same resource with 200 instead of 201; a missing key is 400 `idempotency-key-required`. When the database is not configured or unreachable every `/analyses` endpoint answers 503 `database-unavailable`.

| Operation id | Method and path | Body | Answer |
|---|---|---|---|
| `ListFolders` | `GET /analyses/folders` | | `{ items: Folder[] }`, Unsorted first with id `unsorted`, then by name |
| `CreateFolder` | `POST /analyses/folders` | `{ name }` | 201 `Folder` |
| `ListAnalysesInFolder` | `GET /analyses?folder=<id>` | | `{ items: AnalysisSummary[] }` by `updatedAt` descending; `folder=unsorted` lists the ones with no folder; unknown folder 404 `folder-not-found` |
| `MoveAnalysis` | `POST /analyses/{id}/move` | `{ folderId }` (`unsorted` for none) | 200 `AnalysisSummary` |
| `CreateAnalysisFromTemplate` | `POST /analyses/from-template` | `{ template: "tpad", title, periodStart, periodEnd, serviceLine }` | 201 `Analysis` |
| `CreateAnalysisFromData` | `POST /analyses/from-data` | `{ viewIds: string[], title, periodStart, periodEnd, serviceLine }` | 201 `Analysis` |
| `GetAnalysis` | `GET /analyses/{id}` | | `Analysis`; 404 `analysis-not-found` |
| `AddBlock` | `POST /analyses/{id}/blocks` | `{ type, afterBlockId: string or null, viewId?: string }` | 201 `Analysis` (the whole analysis, renumbered) |
| `DeleteBlock` | `DELETE /analyses/{id}/blocks/{blockId}` | | 200 `Analysis` |
| `MoveBlock` | `POST /analyses/{id}/blocks/{blockId}/move` | `{ direction: "up" or "down" }` | 200 `Analysis`; a move past the ends is a no-op 200 |
| `SetBlockInDocument` | `POST /analyses/{id}/blocks/{blockId}/document` | `{ inDocument: boolean }` | 200 `Analysis` |
| `ApproveClinicalDraft` | `POST /analyses/{id}/blocks/{blockId}/clinical-draft/approve` | | 200 `Analysis`; 409 `no-clinical-draft` when the block has none |
| `RequestClinicalDraftChanges` | `POST /analyses/{id}/blocks/{blockId}/clinical-draft/request-changes` | | 200 `Analysis`; 409 `no-clinical-draft` |
| `ListViews` | `GET /analyses/views` | | `{ items: View[] }` by name |
| `GetViewSampleRows` | `GET /analyses/views/{id}/sample` | | `{ columns: Column[], rows: (string or number or null)[][], totalRows }`; 404 `view-not-found` |

Schemas (names as in OpenAPI, no `Dto`):

- `Folder`: `id`, `name`, `analysisCount`, `keptBy` (owner name or null), `usedBy: { reports, hooks }` (sample counts).
- `AnalysisSummary`: `id`, `title`, `description`, `lifecycle` (`draft`, `validated`, `published`, `hook-enabled`, `deprecated`), `version` (string or null), `owner`, `folderId` (`unsorted` or an id), `updatedAt`, `clinicalDrafts` (count of blocks whose draft is pending).
- `Analysis`: the summary fields plus `periodStart`, `periodEnd` (dates), `serviceLine` (`all` or a name), `dataAsOf`, `views: { id, name }[]`, `blocks: Block[]` in order, `run: { ranAt, version } or null` (the stored run).
- `Block`: `id`, `position` (1-based), `type` (`commentary`, `query`, `compute`, `chart`, `measure`), `title`, `language` (`markdown`, `sql`, `python`, `json`), `code`, `inDocument`, `summary` (the meta line from the stored run, for example "3,917 rows · 0.8 s", or null when never run), `outputs: Output[]`, `clinicalDraft: ClinicalDraft or null`.
- `Output`: `id`, `title`, `kind` (`table`, `chart`, `measures`), `table?: { columns: Column[], rows, totalRows }`, `chart?: ChartSpec` (the JSON `@helios/ui/charts` validates), `measures?: { name, value, unit, delta?: { value, basis } }[]`, `source: { output, ranAt, version, dataAsOf }`. A commentary block has no outputs: its `code` (markdown) is the prose the pages render.
- `Column`: `name`, `type` (`text`, `number`, `timestamp`, `date`), `meaning`.
- `ClinicalDraft`: `state` (`needs-review`, `changes-requested`), `draftedBy` ("the assistant"), `sourceDocument`, `acceptedBy`, `acceptedAt`, `requestedBy` (null until requested), `requestedAt`.
- `View`: `id`, `name`, `description`, `builtFrom`, `rowCount`, `dataAsOf`, `columns: Column[]`.

Defaults the service applies: `serviceLine` options are `all`, `Hospital Medicine`, `Surgery`, `Cardiology`, `Emergency`, `Pediatrics`, `Oncology`, `Orthopedics`; `dataAsOf` is the latest `dataAsOf` of the views the analysis reads; a new block's code by type: commentary `""` (markdown); query `select *\nfrom <first view of the analysis, or v_pending_at_discharge>\nlimit 100` (sql); compute `rows = ctx.read("<first view>")\noutput("result", rows)` (python); chart `{ "type": "line", "title": "", "x": "", "series": [] }` (json); measure `output("value", 0, unit="")` (python). A block added with `viewId` is a query `select *\nfrom <view>\nlimit 100` out of the Document whose one output is a table with that view's sample rows and `summary` "<n> sample rows". The TPAD template creates eight blocks, none run: 1 query "Pending tests in the period" (out of the Document, over `v_pending_at_discharge`), 2 compute "Summary measures", 3 compute "Breakdown by service line, patient type and provider", 4 compute "Hours to result and the never-resulted tail", 5 chart "Weekly pending rate", 6 compute "Top 20 tests by pending volume", 7 commentary "Interpretation and recommended interventions", 8 measure "Published outputs"; the template's views are `v_pending_at_discharge`, `encounters`, `lab_orders`, `lab_results`, `lab_reports`, `test_catalog` and `providers`. Start from the data creates one query block titled "<view name> as a table" (several views: "<first view> joined with <n> more"), out of the Document, with the sample rows of the first view as its table.

Northgate sample (migration `0002_northgate_sample.sql`, pseudonyms only): folders `Pending at discharge` (kept by Maya Okafor, used by 2 reports and 1 hook), `Antimicrobial stewardship`, `Readmissions`, `Point of care`, `Emergency department`; analyses in `Pending at discharge`: `Tests Pending at Discharge` (published, v1.2.0, Maya Okafor, "Which discharges leave with tests still pending"), `Pending Tests · Riverside` (published, Daniel Reyes), `Send-out Results After Discharge` (validated, Maya Okafor), `Pending by Weekday` (draft, Daniel Reyes), `ED Prolonged TAT Orders` (draft, Maya Okafor); `Point-of-care Duplicates` (published, v1.1.0) in `Point of care`; `Antibiotic days of therapy` (draft) in `Antimicrobial stewardship`; `Readmissions within 30 days` (draft) in `Readmissions`; `ED boarding hours` (draft) in `Emergency department`; two drafts in Unsorted: `Weekend discharges` and `Pharmacy interventions`. Only `Tests Pending at Discharge` has a stored run (ranAt 2026-10-06T04:20:00Z, v1.2.0, data as of 2026-10-06T04:12:00Z) and nine blocks: 1 commentary "Why pending tests at discharge matter" (clinical draft needs-review, drafted by the assistant from "Discharge checklist policy.pdf", accepted by Maya Okafor 2026-10-07; two paragraphs as drawn in `Workbook-Clinical.dc.html`), 2 query "Pending tests in the period" (out of the Document; table output, 5 rows of 3,917; summary "3,917 rows · 0.8 s"), 3 compute "Summary measures" (8 measures; summary "8 measures · output summary"), 4 compute "Breakdown by service line, patient type and provider" (table, 7 rows; "7 service lines · output by_provider"), 5 compute "Hours to result and the never-resulted tail" (table, 5 rows; "5 bands · output tail"), 6 chart "Weekly pending rate" (line chart of 13 weeks; "13 weeks · output trend"), 7 compute "Top 20 tests by pending volume" (table, 20 rows; "20 tests"), 8 commentary "Interpretation and recommended interventions" (four recommendations as markdown in its code; summary "4 recommendations"), 9 measure "Published outputs" (4 measures; "4 outputs"). The other analyses have one to three blocks, no run, block 1 out of the Document. Seven views: `v_pending_at_discharge` (9 columns: encounter_id, discharge_ts, service_line, order_id, test_code, test_name, ordered_ts, resulted_ts, hours_to_result; 3,917 rows), `encounters` (11,482), `lab_orders` (48,210), `lab_results` (51,876), `lab_reports`, `test_catalog` (1,942), `providers` (612), each with 5 sample rows and `dataAsOf` 2026-10-06T04:12:00Z.

Web routes: `/analyses` (library), `/analyses/new` (New analysis), `/analyses/:id` (Editor for a draft, Document otherwise), `/analyses/:id/editor` (`?block=<blockId>` selects, `?segment=data` opens the Data segment), `/analyses/:id/document`.

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-analyses-service` | `services/titration` stores and serves analyses on PostgreSQL with the Northgate sample; verified over HTTP | 8 |
| `02-library` | The Analyses page: folders, table, search, New folder, Move to…, folder head, states | 3 |
| `03-editor` | Open an analysis in the Editor: head, views line, blocks and outputs, code with Unsaved changes, in and out of the Document, add, delete, move | 5 |
| `04-new-analysis` | Create from the TPAD template or from the data and land in the Editor | 2 |
| `05-data-segment` | The Data segment: views, columns, sample rows, Query this view | 1 |
| `06-document` | Read the analysis as a Document, Edit on hover, default view by state | 2 |
| `07-clinical-and-dark` | Clinical draft review, the permission guard, dark theme | 3 |

## Design gaps recorded

Rows 83 to 87 of `docs/design/05-pending.md`: Request changes result (83), Unsaved changes and the disabled drawn buttons (84), the block that never ran (85), the delete block confirmation texts (86), no roles until an identity provider (87). The temporary canvas with the drawn options is https://claude.ai/artifact/NhxBmwZN4a8oYPTVgebZuC (not a design source).

## Open questions

None. The briefing does not end with open questions.

## Found during execution

- Home (`apps/web/src/pages/home/`, unchanged by this feature) logs four console errors on `main`: a hydration error for a `<div>` (Skeleton) inside the `<p>` of PageHeadDescription > HomeDataLine, the matching "<p> cannot contain a nested <div>", a 404 for `/favicon.ico`, and Base UI's nativeButton warning from `NeedsYou.tsx:93`. Validation of `01-analyses-service/08-home-reads-analyses` tolerates exactly these; they need a follow-up fix outside this feature.

- 03-editor/01: "Data as of" is formatted in UTC so that the seeded 04:12 matches the spec everywhere; decide in manual validation whether it should show local time with a zone.

- 07/03 dark: the "·" separators of the views line (Period · Service line · Data as of) compute to about 1.4:1 contrast on the dark page, so they are nearly invisible; check in manual validation.
