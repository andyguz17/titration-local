# Result tables receive their rows in windows

Slug: `analysis-row-windows` · Created: 2026-11-11 · Branch: `feat/analysis-row-windows` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/analysis-row-windows`

## Request

GitHub issue #116, "Analysis: serve query block rows in windows instead of the whole stored table". A query block result reaches the page as one JSON document with every stored row (up to `AnalysisRuns__MaxOutputRows`, default 100,000). After #105 the table is virtualized, so drawing is no longer the problem, but the transfer and the in-memory copy remain. Wanted: the service serves rows in windows together with the real `totalRows`, and the virtualized table requests the next window as the person scrolls. The stored table does not change. To decide: window size and endpoint shape, how Document and Runs detail read windows, and whether `totalRows` states completeness against HFS (ADR 0014, point 5).

## Understanding

Opening an analysis, editing a block or following a run no longer moves every row of every table. Each table arrives with its columns, its count and its first rows; the rest arrive by themselves as the person scrolls, in the Editor, the Document and Runs detail. The count under the table is always the whole table, so nothing reads as a shorter result. A query that returned more rows than a table keeps now says so instead of reading as complete. The Assistant reads a table's structure and a small sample, never the whole table. Tables will be very large in real use (the person's words), which is why this is done now.

## Scope

In:
- A rows route beside the CSV download that answers a window of a stored table.
- The analysis and the run carry only the first window of each table, for query and compute tables alike.
- The virtualized table asks for windows as the person scrolls, in the Editor, the Document and Runs detail, with the three states drawn in A49, A50 and A51.
- A query block asks HFS for one row more than the cap; a cut table is flagged and reads "More than 100,000 rows · showing the first 100,000".
- The MCP tools hand the Assistant a 30-row sample of each table with its columns, counts and the cut flag.

Out:
- Changing storage (one jsonb payload per output stays), the 100,000 cap, the CSV download, charts, and what compute blocks read: all keep the complete stored table.
- Keeping a cut result out of publish, approve, go live or a run of record (ADR 0014, point 5, last sentence): follow-up issue.
- Raising or removing the 100,000-row cap: follow-up issue.
- A tool for the Assistant to read further windows: the person decided the Assistant cares about structure, not content.
- "View sample rows" and "Try a block": they already answer a sample.
- Sorting, filtering or searching a table.

## Decisions from the briefing

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | What do the analysis and the run carry once the rows route exists? | The first window of each table, with columns and counts; further rows from the rows route | Small tables paint with no extra request and the Document does not fire one request per block |
| 2 | Does completeness at the cap enter this feature? | Detect and say it (one row more, flag, copy); blocking publish and approve is its own issue | With very large tables a silent cut is common; the person wants no table that reads as complete when it is not |
| 3 | What does the Assistant receive? | Columns, counts, the cut flag and a sample of 30 rows; no tool to read windows | "The Assistant cares about structure and types, not the content"; it must never fill its context with a table |
| 4 | What shows while rows arrive? | Placeholder bars in the rows and "Loading rows…" with a spinner in the data line, both | The person chose both so the wait reads in the table and in the line (A49) |
| 5 | What shows when a window fails? | The rows stay empty and the data line reads "Some rows could not be loaded." with Try again for that window | The person preferred the line under the table to a notice inside it (A50); no automatic retry (ADR 0013) |
| 6 | What does a cut query table say? | "More than 100,000 rows · showing the first 100,000" | The real total would need a second counting query on every cut result (A51) |
| 7 | Given: where do windows apply? | Every stored table, query and compute, in Editor, Document and Runs detail | The three pages draw the same table component |
| 8 | Given: route shape | `GET /analyses/{id}/runs/{runId}/outputs/{name}/rows?offset=&limit=`, same scoping and not-found answers as the CSV route, errors `{code, message, correlationId}` | Sibling of the CSV download; ADR 0014 points 2 and 8 |
| 9 | Given: window size | One typed option `AnalysisRuns__RowWindowRows`, default 500, valid 50 to 5000; it is the first window of a document and the largest `limit` | Not visible to the person; backend skill forbids literals |
| 10 | Given: a newer run while scrolling | Windows are asked per run, so rows of two runs never mix; when the result changes the table starts again at the top | ADR 0019 point 3 |
| 11 | Given: HFS drops rows past 100,000 without notice | The stack sets `HFS_SOF_SQLQUERY_MAX_ROWS=100001` in the apphost and in Compose so the extra row can arrive | ADR 0014 point 5: stay under every upstream limit; verified name in the HFS source, behaviour of image 0.2.5 verified by the ticket |

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `services/titration` | Rows route, first window in `AnalysisDto` and `RunDto`, table fields, one row more in `SqlBlockExecutor`, options | `.agents/skills/backend/SKILL.md`, `services/titration/README.md` (Query blocks, Runs list download and Re-run, Contract), `docs/decisions/0014-titration-service.md`, `0015`, `0019`, `0029` |
| `apphost`, `infra/compose` | The HFS row limit variable | `.agents/skills/aspire-apphost/SKILL.md`, `apphost/apphost.cs`, `infra/compose/compose.yaml` |
| `packages/ui` | `TableVirtualBody` with a total, rows not yet loaded and their two looks | `.agents/skills/ui/SKILL.md`, `packages/ui/README.md` (List and detail, Rules), `packages/ui/src/components/table/table.tsx` |
| `apps/web` | Row windows in the service layer and the store, the table foot copy, three pages | `apps/web/README.md` (Layers, Rules, Stores), `apps/web/src/pages/analyses/BlockOutputView.tsx`, `apps/web/src/stores/analyses.ts`, `docs/design/modules/02-analysis/brief.md` (States, Decision log v6, v9, v13) |
| `services/mcp` | Table sample for the model | `services/mcp/Titration/RunTools.cs`, `LibraryTools.cs`, `AnalysisReading.cs` |
| `docs` | ADR 0014 dated note, ROADMAP, READMEs | `ROADMAP.md`, `CONTRIBUTING.md` |

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-rows-route` | A window of a stored table can be read by URL | 1 |
| `02-cut-tables` | A query over the row limit is flagged in the service's answers | 1 |
| `03-tables-load-on-scroll` | Tables open with their first rows and load the rest on scroll, with the drawn states | 4 |
| `04-assistant-reads-structure` | The Assistant receives structure and a sample, and hears about a cut | 2 |
| `05-docs` | ROADMAP and READMEs say what exists | 1 |

## Design gaps recorded

None deferred. The three undrawn states were decided with the person on the proposal canvas "Analysis · proposal 2026-11-11 · row windows" and folded into Analysis canvas v30 and brief v13 (`Rows-Loading` A49, `Rows-Failed` A50, `Rows-Limit` A51), commit `4f175ffd` on the branch. No row was added to `docs/design/05-pending.md`.

Noticed, not changed: the artboards `Workbook-Editor-Code` and others still read "Showing 5 of 3,917 rows · 0.8 s", older than brief v6 ("3,917 rows", no cap shown). The application follows v6; artboard copy is guidance.

## Open questions

None. The briefing does not end with open questions.
