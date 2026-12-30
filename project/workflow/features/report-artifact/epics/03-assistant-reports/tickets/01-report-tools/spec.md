# Ticket 01 · The report tools

Feature: `report-artifact` · Epic: `03-assistant-reports` · Size: M · Depends on: `02-report-service/04-save-to-library`, `02-report-service/03-resolve-references`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/report-artifact/brief.md` and `docs/modules/03-report/report-artifact/brief.md`
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `docs/decisions/0020-assistant-skills-agents-and-client-tools.md`, `docs/decisions/0035-analysis-as-a-page-written-by-the-assistant.md`
- `services/mcp/README.md` (Tools, and the paragraphs on the page-analysis tools)
- `services/mcp/Titration/PageAnalysisTools.cs` (`GetPageAnalysis`, `EditPage`, `LinkTo`, `Problems.RefusedChange`, `ChangeDescription`), `services/mcp/Titration/PageAnalysisVersionTools.cs` (the model for save, start-from and list), `services/mcp/Titration/ReportTools.cs` (the earlier tools: not changed), `services/mcp/Results/ToolResult.cs`, `ToolRun.cs`, `ToolFailure.cs`
- `services/mcp/Titration.Mcp.Tests/PageAnalysisVersionToolTests.cs` and `ToolTests.cs` (how a tool is tested with a fake Titration)
- The routes the tools call: `/home/andres/Helios/titration/.claude/workflow/features/report-artifact/epics/02-report-service/tickets/` (specs 01 to 04) and `services/titration/Titration.Api/Analyses/AnalysesEndpoints.cs` (verbs, headers, error shape the report routes mirror)

## Requirement

Seven MCP tools in one static class `PageReportTools` (`services/mcp/Titration/PageReportTools.cs`), `[McpServerToolType]`, each a few lines that only delegate to the report routes of Titration and shape the answer as every tool does: `{line, data, sources, link}`. Names, fixed: `titration_create_page_report`, `titration_get_page_report`, `titration_write_page_report`, `titration_edit_page_report`, `titration_save_report_to_library`, `titration_list_report_versions`, `titration_start_from_report_version`. Every tool has a `[Description]` for the model (what it does and its limits, never a script of when to call it per scenario), a `title` "Titration: ..." and `readOnlyHint` (true for `get` and `list`, false for the others). The MCP server forwards `X-Turn-Id` as it does for the analysis tools; no tool takes or returns a turn id.

The tools and what they answer (`data` members in camelCase):

1. `titration_create_page_report` (`title`, `conversationId`, `analysisId`, optional `analysisVersion`): `POST /reports/pages`. Line `Created <title>`. Data `{ reportId, version, analysis: { id, title, version, dataAsOf } }` (`version` is null: the report has no text and no version yet, as a page analysis is created with no page; the first `titration_write_page_report` makes it "1.0.0"). Without `analysisVersion` the service pins the newest.
2. `titration_get_page_report` (`reportId`, optional `version`, the report's own dotted version such as "1.1.0"): reads the report with `GET /reports/pages/{id}` (or `/versions/{version}`). Line `Read <title>`. Data `{ reportId, title, text, version, inLibrary, analysis: { id, title, version, dataAsOf }, offers }`. `text` is the report's text as stored (empty and `version` null before the first write). `offers` tells the Assistant what it may reference, from the pinned analysis version: `calculations`, each `{ name, fields }` (the fields are the column names of that calculation's kept result, so `{{name.field}}` can be written), and `blocks`, each `{ fingerprint, line, order }` for every block of the page of that version (the `fingerprint`, 64 hexadecimal characters, is what is written after `::figure`). Both are the `offers` of `GET /reports/pages/{id}` as the service gives them. A version the report lacks is the result `{ found: false, reason: "version-not-found" }` with the line `The report has no version <n>`, not a tool error.
3. `titration_write_page_report` (`reportId`, `text`, `change`): `PUT /reports/pages/{id}/text` with the whole text. Line `Wrote <title>`. Data `{ written: true, version }` (the first write of a report makes "1.0.0"; each later one the next, second number plus 1).
4. `titration_edit_page_report` (`reportId`, `oldText`, `newText`, `change`): mirrors `titration_edit_page`. It reads the current text, replaces `oldText` where it appears exactly once, and writes the result as `titration_write_page_report` does, without the caller resending the text. When `oldText` is empty, absent or appears more than once, nothing is written and the result is `{ written: false, problems: [{ message }] }` with the line `The report was not edited: 1 problem` and the same two sentences `titration_edit_page` uses. Line on success `Edited <title>`; data `{ written: true, version }`.
5. `titration_save_report_to_library` (`reportId`): `PUT /reports/pages/{id}/library`. Line `Saved <title> to the Library`, data `{ saved: true }`. When it already is in the Library: line `<title> is already in the Library`, data `{ saved: false, alreadyInLibrary: true }`, and the service is not asked to save again. It adds no version.
6. `titration_list_report_versions` (`reportId`): `GET /reports/pages/{id}/versions`. Line `<n> version(s) of <title>`. Data `{ versions, inLibrary }`, versions newest first, each as the service gives it (number, change, when, who, the version it was made from, whether it is the newest).
7. `titration_start_from_report_version` (`reportId`, `number` (the dotted version), `change`): the route that starts from an earlier version. Line `Started version <new> of <title> from version <number>`, data `{ version, madeFrom }`. When `number` is the newest: `{ done: false, reason: "version-is-latest" }`; when the report has no such version: `{ done: false, reason: "version-not-found" }`; neither is a tool error.

`change` is validated as `titration_write_page` validates it (one sentence, 1 to 120 characters once trimmed, same description text); an empty or longer one is answered as `{ written: false, problems: [{ message }] }` and nothing is sent.

Every result carries the link `/conversations/<conversationId>?report=<reportId>` labelled with the report's title (all seven, as the analysis tools do; `conversationId` comes from the report). The line of every tool names its subject, the report's title, as in the list above.

Errors are tool errors (`isError` true), never results:
- A save of a report whose text was never written: `report-not-written: <the service's sentence>`; an unknown report: `report-not-found: <the service's sentence>`.
- A creation for an analysis that is not in the Library: the text is `analysis-not-in-library: <the service's sentence>`; an analysis that does not exist: `analysis-not-found: <the service's sentence>`.
- A write or edit whose text has a number or figure reference that does not exist in the pinned analysis version: the text is `unknown-reference: <the service's sentence naming the reference>`, and nothing is written (the report keeps its version and text).
- Any other refusal or failure: as every tool answers it (the service's sentence).

`services/mcp/README.md` lists the seven tools in its Tools table (a row "Page reports (`PageReportTools`)" with `titration_get_page_report` and `titration_list_report_versions` marked read-only) and describes in one paragraph, after the page-analysis ones, what each answers, the reference text format in one line (`{{name.field}}`, `{{name.field#N}}`, `::figure <block> · title "…"`, `::to-write "…"`), and that the earlier `titration_list_reports`, `titration_get_report`, `titration_list_report_run_outputs` are unchanged.

## Acceptance

1. The MCP server's tool list holds the seven names above, each with a non-empty description and a title; `titration_get_page_report` and `titration_list_report_versions` are `readOnlyHint` true and the other five false.
2. Creating a report for a saved analysis returns a `reportId`, `version` null and the analysis (id, title, version, dataAsOf), and the link `/conversations/<conversationId>?report=<reportId>` labelled with the title.
3. Creating one for an analysis that is not in the Library is a tool error whose text starts `analysis-not-in-library:` followed by a plain sentence; no report exists afterwards.
4. Reading the report returns its text, its version (null before the first write), the pinned analysis and `offers`: the calculations of the pinned version with their fields and every block of its page with fingerprint, line and order.
5. Writing text with `{{name.field}}` of an existing calculation field to a new report returns `written: true` and version "1.0.0"; a second write returns "1.1.0"; reading it shows the text.
6. Writing text with an unknown reference such as `{{nothing.total}}` is a tool error starting `unknown-reference:` and naming `nothing.total`; reading the report shows the same text and version as before.
7. Editing replaces one passage and leaves the rest of the text unchanged, and the version is the next one; an `oldText` that is not in the text, or appears twice, writes nothing and answers the problem sentence.
8. Saving to the Library a report with no text is the tool error `report-not-written:`; with text it answers `saved: true` once and `alreadyInLibrary: true` the second time; the version does not change.
9. Listing the versions returns them newest first with `inLibrary`; starting from an earlier version answers `version` and `madeFrom`, and asking from the newest answers `reason: "version-is-latest"`, an absent one `reason: "version-not-found"`.
10. The lines of the seven tools contain the report's title.
11. `titration_list_reports`, `titration_get_report` and `titration_list_report_run_outputs` answer as before.
12. The README Tools table lists the seven tools.

## Constraints

- Vocabulary: AGENTS.md rule 9 (Assistant, Conversation, Library, Organization; never "chat", "commit", "mapping", "import", "sync").
- A tool only maps its input to a client call and the response to a result: no rule of the report lives in it, except the replacement of a passage in `titration_edit_page_report` and the validation of `change`. The report's rules (references, versions, Library) stay in Titration.
- The client of Titration is the generated one (the OpenAPI document that `@titration/titration#build` writes); do not hand-write the report calls.
- Descriptions say what a tool does and its limits; they never tell the Assistant how to behave in a scenario.
- No clinical rows are returned by these tools; `sources` is empty.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The Assistant's allow-list of tools, its skill and prompts (ticket `02-assistant-knowledge`).
- Any change to the report routes of Titration, to the earlier `ReportTools.cs` or to any web code.
- A tool for deleting, publishing or exporting a report, or for comments.
- Creating a report from several analyses or from no analysis.

## Definition of done

- Tests in `services/mcp/Titration.Mcp.Tests` (`PageReportToolTests.cs`) cover every acceptance statement with a fake Titration, and the whole suite still passes (`pnpm --filter @titration/mcp test`).
- `pnpm --filter @titration/mcp check` is green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids (the tool log line of `ToolRun`), no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
