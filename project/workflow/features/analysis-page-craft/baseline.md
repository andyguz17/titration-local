# Page check baseline (analysis-page-craft)

Date: 2026-12-07, slot 6 stack (web 5774, assistant 3600), Northgate sample loaded (32,452 resources, 2,671 DiagnosticReports).

How measured: headless Chromium (Playwright script .playwright-mcp/baseline-run.mjs) kept the tab open, sent three turns one after another in one conversation, waited for each to end `answered`. Durations are `durationMs` of every `check_analysis_page` step in the stored turns (GET /conversations/{id}), i.e. the client tool step from "Checking the page..." until it finished.

Turns: (1) laboratory reports by status and month, (2) tests repeated most often during a stay, (3) "Add a short summary at the top."

| Turn | Check durations (ms) |
|---|---|
| 1 | 264, 194, 189, 1273, 197 |
| 2 | 237 |
| 3 | 265, 273 |

Count: 8 checks. Sorted: 189, 194, 197, 237, 264, 265, 273, 1273.
Median: 250.5 ms (min 189, max 1273; the 1273 ms one followed a titration_write_page in turn 1).
Turn wall times: 68 s, 23 s, 18 s (turn 1 includes a 26 s titration_get_resource_shape on a cold stack).
