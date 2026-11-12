# Ticket 03 · Titration runs, views and versions tools

Feature: `analysis-assistant` · Epic: `02-mcp-tools` · Size: M · Depends on: `02-mcp-tools/01-mcp-foundation`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/analysis-assistant/brief.md` (decisions 2, 5, 8)
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `services/mcp/README.md` and the layout of ticket 01
- `services/titration/Titration.Api/Analyses/AnalysesEndpoints.cs` (runs, views, versions, publish, deprecate, clinical draft routes), `Titration.Application/Analyses/Runs/`, `Versions/`, `GetViewProfile/`, `RequestClinicalDraftChanges/`
- `apps/web/src/services/analyses/index.ts`
- `docs/modules/02-analysis/analysis-runs/brief.md`, `analysis-versions/brief.md` ("Behaviour", "Contracts and data"), `docs/decisions/0019-analysis-runs-execution.md`
- `docs/design/modules/00-shell/brief.md`, "Agent interactions" (the sources line: run, data mode, data as of)

## Requirement

The runs, views and versions tools in `RunTools`, `ViewTools` and `VersionTools`.

| Tool | Input | readOnly | `line` |
|---|---|---|---|
| `titration_run_analysis` | `analysisId` | false | "Started a run of <name>" with `data.runId` |
| `titration_run_block` | `analysisId`, `blockId`, `code?` | false | "Started a run of block N" |
| `titration_list_runs` | `analysisId`, `filter?` (all, failed) | true | "N runs" |
| `titration_get_run` | `analysisId`, `runId`, `includeResults` (default true) | true | "Read run <when>" and `sources` when the run has results |
| `titration_re_run` | `analysisId`, `runId` | false | "Started a re-run" |
| `titration_list_views` | `analysisId?` | true | "N views" |
| `titration_get_view_sample_rows` | `analysisId`, `viewName` | true | "Read 3 sample rows of <view>" with `sources` |
| `titration_get_view_profile` | `analysisId`, `viewName` | true | "Read the profile of <view>" |
| `titration_save_version` | `analysisId`, `message`, `blocks?` (`[{ id, code }]`) | false | "Saved version <number> · <message>" |
| `titration_list_versions` | `analysisId` | true | "N versions, latest <number>" |
| `titration_get_version` | `analysisId`, `number` | true | "Read version <number>" |
| `titration_restore_version` | `analysisId`, `number` | false | "Restored version <number> as <new number>" |
| `titration_get_publish_checks` | `analysisId` | true | "N of M checks pass" |
| `titration_publish_version` | `analysisId`, `message` | false | "Published <number>" |
| `titration_deprecate_analysis` | `analysisId` | false | "Deprecated <name>" |
| `titration_request_clinical_draft_changes` | `analysisId`, `blockId` | false | "Requested changes on block N" |

- `titration_get_run` waits for nothing: it returns the run as it is (queued, running, finished, failed); `data.status` says which. `sources` has `{ run: <id>, data: "de-identified", asOf: <data-as-of> }` when the run finished with results.
- `titration_run_block` with `code` runs that code without storing it (the API's override), which is what the Editor's Run block does with unsaved code.
- `titration_save_version` without `blocks` saves the stored blocks.

## Acceptance

1. Given `tools/list`, when it is read, then the sixteen tools above exist with their `readOnlyHint`.
2. Given `titration_run_block` on `pending-by-weekday` block `pending-by-weekday-b1`, when it runs, then `data.runId` is set, and `titration_get_run` with that id answers within 60 s of polling with `data.status` `finished` (or the API's word for it), rows in the output and `sources.run` equal to the id.
3. Given `titration_get_view_sample_rows` on a view of `pending-by-weekday`, when it runs, then `data.rows` has 3 entries and `sources.data` is `de-identified`.
4. Given `titration_save_version` with message "From the MCP", when it runs, then `GET /analyses/pending-by-weekday/versions` lists it as latest and the line names the number.
5. Given `titration_get_publish_checks`, `titration_publish_version`, `titration_restore_version` and `titration_deprecate_analysis` run in that order on a fresh analysis created with ticket 02's tool, when each finishes, then `GET /analyses/<id>` shows status Published then a new version then Deprecated, and each line matches the table.
6. Given `titration_run_analysis` on a deprecated analysis, when it runs, then the tool errors with the API's sentence.

## Constraints

- Mapping only; no waiting loops in tools (the agent polls `titration_get_run`, the Analysis client tool of epic 04 waits in the page).
- `sources` are built only from fields the API returns; never from the tool's own clock.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Approving a clinical draft; downloading CSV; the Previews filter (there are no preview runs, pending row 104 closed).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass (one per tool against the fake handler).
- `pnpm --filter @titration/mcp check` and `pnpm --filter @titration/mcp test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
