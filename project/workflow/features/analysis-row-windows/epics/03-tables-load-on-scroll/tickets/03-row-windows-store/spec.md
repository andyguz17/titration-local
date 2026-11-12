# Ticket 03 · The web asks for row windows, keeps them and tries a failed one again

Feature: `analysis-row-windows` · Epic: `03-tables-load-on-scroll` · Size: M · Depends on: `01-rows-route/01-read-output-rows`

## Read first

- `AGENTS.md` (rules 1, 2, 11, 13)
- `apps/web/README.md` ("Layers", "Rules", "Titration types", "Stores", "Proxy"); `src/shell/boundary.test.ts` enforces the rules
- `docs/decisions/0013-web-app-architecture.md` (HTTP: one normalized error, no retry policy), `0015-openapi-contract-titration-web.md`
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-row-windows/brief.md` (decisions 5, 9, 10)
- `apps/web/src/services/analyses/index.ts` (`getRun`, `downloadOutput`), `apps/web/src/services/titration/index.ts` (named type aliases)
- `apps/web/src/stores/analyses.ts` (`refreshOpen`, `readFollowedRun`, `loadRun`, `viewedRun`), `apps/web/src/stores/analyses.test.ts`

## Requirement

The web can hold a table whose rows arrive in windows. No page uses it yet (ticket 04 does).

Service layer: a function `getOutputRows(analysisId, runId, outputName, offset, limit)` that calls `ReadOutputRows` through the one HTTP client, typed from the generated contract, exported with a named alias for `OutputRows`.

Store: row windows for the tables of the analysis on screen, keyed by run id and output name.

- A table starts from the first window that the analysis or the run already carries; that window is never asked for again.
- Asked for a range of row indexes, the store requests the windows that cover the rows of that range it does not hold, aligned to the window size (the number of rows of the first window), one request per window, never two requests in flight for the same window.
- Each row index of a table reads as: the row, "not arrived" (its window is being requested or was never requested) or "not loaded" (the request for its window failed).
- A table reads as loading while any of its requests is in flight, and as failed while any of its windows is marked failed.
- Try again requests the failed windows of that table once more; nothing retries by itself.
- Windows of a run are never mixed with another run's: when the block's result or the viewed run changes to another run id, the table starts again from the new first window and answers from the earlier run are ignored when they arrive.
- Windows are dropped when the person leaves the analysis.
- Rows past `storedRows` are never requested.

## Acceptance

1. Given a table with `storedRows` 5000 and a first window of 500, asking for rows 2,000 to 2,040 sends exactly one request with `offset=2000&limit=500`; asking again while it is in flight sends none (store test with the service mocked).
2. Asking for rows 480 to 520 sends one request, `offset=500&limit=500`; rows 0 to 499 are never requested.
3. Before the answer, rows 2,000 to 2,499 read "not arrived" and the table reads loading; after it they read as their rows and the table no longer reads loading.
4. When the request fails, those rows read "not loaded", the table reads failed, and no further request is sent by itself; Try again sends the same request once, and on success the rows read as rows and the table no longer reads failed.
5. When the result changes to a run with another id while a request is in flight, its answer is ignored and the table holds only the new first window.
6. Asking for rows 4,990 to 5,200 of a 5,000-row table requests `offset=4500&limit=500` only.
7. `src/shell/boundary.test.ts` passes: the store calls the service layer, the service layer does not import React.

## Constraints

- Pages never call the HTTP client; services never import React (web README "Rules").
- The window size is not a constant of the web: it is the length of the first window the service sent when `storedRows` is larger than it.
- No retry, no timer, no polling for rows.
- Types come from `openapi.gen.ts` through named aliases; nothing generated is committed.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Any component or copy (ticket 04).
- `packages/ui`.
- The Assistant's client tools (ticket `04-assistant-reads-structure/02-client-tool-cut`).

## Definition of done

- Store and service tests cover acceptance 1 to 6 and the existing tests still pass. The names of those six tests contain the word "window" (the validation selects them by name).
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- `apps/web/README.md` ("Stores") names the row windows.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
