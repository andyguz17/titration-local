# Ticket 01 · The report's content as ordered blocks

Feature: `report-studio-page` · Epic: `03-report-content-blocks` · Size: L · Depends on: `01-parts-with-id-and-title/04-report-references-by-id`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 11, 12, 13, 20)
- `.agents/skills/backend/SKILL.md`, `.agents/skills/ui/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/report-studio-page/brief.md` (sections "Contracts fixed here", "Settled by logic" 12, 15, 16) and `docs/modules/03-report/report-studio-page/brief.md` (section "Contracts and data")
- `services/titration/Titration.Domain/Reports/Pages/` (`PageReport.cs`, `PageReportVersion.cs`, `PageReportVersionNumber.cs`)
- `services/titration/Titration.Application/Reports/Pages/` (`PageReportDto.cs`, `PageReportVersionDto.cs`, `FirstReportText.cs`, `ReportReferences.cs`, `PageReportResolver.cs`, `KeptAnalysis.cs`, `IPageReportReader.cs`, `IPageReportWriter.cs`)
- `services/titration/Titration.Application/Reports/` (`CreatePageReport/`, `GetPageReport/`, `GetPageReportVersion/`, `ListPageReportVersions/`, `StartFromPageReportVersion/`, `WritePageReportText/`)
- `services/titration/Titration.Api/Reports/PageReportsEndpoints.cs`
- `services/titration/Titration.Infrastructure/Reports/Pages/` (`NpgsqlPageReportReader.cs`, `NpgsqlPageReportWriter.cs`), `services/titration/Titration.Infrastructure/Database/Migrations/050_page_reports.sql`
- `services/titration/Titration.Tests/Reports/` (`PageReportsPersistenceTests.cs`, `PageReportVersionsPersistenceTests.cs`, `PageReportReferencesTests.cs`, `FirstReportTextTests.cs`, `PageReportsOpenApiTests.cs`, `InMemoryReports.cs`)
- `services/mcp/Titration/PageReportTools.cs`, `services/mcp/Titration.Mcp.Tests/PageReportToolTests.cs`, `services/assistant/.agent/skills/product/report-from-analysis/SKILL.md`
- `apps/web/src/services/page-reports/index.ts`, `apps/web/src/stores/page-report.ts`, `page-report-version.ts`, `page-report-version-list.ts`, `apps/web/src/pages/conversation/ReportPaper.tsx`, `ReportSource.tsx`, `ReportFigure.tsx`, `ReportVersionView.tsx`, `reportPage.ts`

## Requirement

The content of a report made from a page analysis is an ordered list of blocks, stored per version, and it is what the report's routes answer. The contract is fixed by the feature folder's brief and quoted here:

> Report content, as returned by the report's GET and stored per version: `blocks`, an ordered array. Each block has `id` (unique in the report, stable across versions) and `kind`:
>
> - `part`: `part` (the id of the part in the analysis), `title` (the part's title at the report's analysis version).
> - `text`: `title`, `text` (plain paragraphs; numbers of the analysis appear only as references to it, as today), `writtenBy` (`person` or `assistant`).
> - `place`: `title`, `sentence`.
>
> A version of a report carries `madeBy` (the person's name, as today), `madeWith` (as today, plus the value `person` for a change made by hand in the page) and `change`, which is `null` on the first version and otherwise either `{ "sentence": "<the Assistant's words>" }` or `{ "action": "edited" | "moved" | "removed", "title": "<title of the block>" }`.

1. `GET /reports/pages/{id}` answers `blocks` of the newest version; `GET /reports/pages/{id}/versions/{version}` answers `blocks` as that version kept them; a later version never changes an earlier one.
2. `GET /reports/pages/{id}/versions` answers each version with its `change` beside `madeBy` and `madeWith`; `change` is null on "1.0.0".
3. A `part` block is resolved as a figure is today: the report still answers what the web needs to draw it (the kept page, the kept results, `sourceDeleted` once the analysis is deleted) from the report's own copy of its analysis version.
4. Creating a report writes its first version as blocks (what the first version holds is ticket `04-places-in-new-report`; the composition of the parts stays as built: one per part of the page in page order, a part that is only a control left out).
5. Starting from an earlier version makes the next version with that version's blocks.
6. The storage is changed in place in `050_page_reports.sql`: nothing stored is carried over (everything stored is wiped on deploy).
7. The web reads `blocks` and draws the report page from them: the title, the "Prepared by" line, each block in order (a part as its figure, a text as text of the page with its references resolved, a place for text as the section still to be written is shown today) and the Source line. The page looks as it did.
8. The whole-content write of today is replaced, as the feature folder's brief fixes it:

   > The whole-content write of today (`PUT …/text` and the `source` field) is replaced in ticket `03-report-content-blocks/01-block-model` by `PUT …/{reportId}/blocks` (the whole ordered list, used by the Assistant; next version, `madeWith: assistant`, change = its sentence), and the existing MCP write tool sends blocks from that ticket on; the find-and-replace edit tool is removed there. `source` leaves the report's DTO; Source shows the block list.

   `PUT /reports/pages/{id}/blocks` answers 200 with the report as its GET returns it. Every `part` it names must be a part the report keeps of its analysis version, and the references inside a text are checked as the text is checked today; a list that fails is refused and nothing is written. Unknown report: 404. A body that is not the shape: 400. `PUT /reports/pages/{id}/text` no longer exists. The MCP tool `titration_write_page_report` sends the block list, `titration_edit_page_report` is gone, and no tool takes Markdown with `::figure` lines; the Assistant's report skills name only the tools that exist.
9. The Visual | Source switch shows, under Source, the block list as the stored document; its exact text form is the implementer's (not product copy).

## Acceptance

1. Reading a report just made from an analysis with four parts answers 200 with `version` "1.0.0" and `blocks`, an array in which every entry has `id` and `kind`, no `id` is used twice, and each `part` entry has `part` (the id the part has in the analysis) and `title` (the title the part has in the analysis), in page order.
2. After a change that makes version "1.1.0", `GET …/versions/1.0.0` still answers the blocks of "1.0.0" in their order, and the blocks that exist in both versions have the same `id` in both.
3. `GET …/versions` answers every item with `madeBy`, `madeWith` and `change`; the item of "1.0.0" has `change` null; the item of a version made by moving a block has `change` exactly `{"action":"moved","title":"<title of the block>"}` and `madeWith` "person".
4. A `text` block answers `title`, `text` and `writtenBy`; a `place` block answers `title` and `sentence`.
5. The report opened in the web shows its title, "Prepared by Maya Okafor", every part of the analysis in order with its own content, and the Source line "Every number, chart and table comes from the analysis …, version …".
6. Under Source the page shows the block list: the title of every block of the report is in it.
7. After the analysis is deleted the report still answers its blocks, and the parts are marked as coming from a deleted source as figures are today.
8. `PUT /reports/pages/{id}/blocks` with the report's blocks in another order and a sentence answers 200 with the report: the next version, the blocks in the order sent with the ids they had, and that version's `change` is `{"sentence":"<the sentence sent>"}` with `madeWith` "assistant". A list naming a part the analysis version does not have is refused and the version stays.
9. The report's GET has no `source` field, and `PUT /reports/pages/{id}/text` is not a route (404 or 405).

## Constraints

- Skills and tool descriptions for the Assistant are written as capabilities, never as what it cannot do or what used to exist; never script how the Assistant answers.
- AGENTS.md rule 9 vocabulary: Assistant, Conversation, Organization; never "chat", "commit", "mapping", "import", "sync". Rule 10: no undesigned UI; this ticket changes no look of the page. Rule 20: tests that describe the earlier content shape change or go in the same change.
- The contract quoted above is not extended or renamed. Field names are exactly `blocks`, `id`, `kind`, `part`, `title`, `text`, `writtenBy`, `sentence`, `change`, `action`, and on a version `madeBy`, `madeWith`.
- Identity of a part is its id (epic 01); the fingerprint is used only to tell that a part changed between analysis versions.
- No migration of stored content and no new migration file for it: `050_page_reports.sql` is edited in place.
- No mocked data, no example data and no compared magic strings in product code. The `change` of a version is data; nothing compares sentences.
- The route prefix `/reports/pages`, its headers (`X-Organization-Id`, `X-User-Id`, `X-Turn-Id` where accepted) and its error format (`ErrorDto` with `code` and `message`) stay.
- Version numbers stay as built: "1.0.0" first, then only the second number moves.
- No protected health information in logs: ids, versions and counts only, never titles, text or result values.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The use cases that change the blocks and their endpoints (tickets `02-change-use-cases`, `03-endpoints`).
- The two places for text of a new report (ticket `04-places-in-new-report`).
- The dashed line, the typed text with its tag, the block bar, typing (epics 05 and 06); the version button's label for a change by hand (`06-block-under-pointer/02-move-and-take-out`).
- The Assistant's tools that move a block, take one out, put a part back or write a text at a place (`07-by-the-assistant/01-report-block-tools`), and what the Assistant is told about the studio (`07-by-the-assistant/02-studio-context-and-skill`).
- The + and its picker (`report-studio-add-part`).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check`, `pnpm --filter @titration/titration test`, `pnpm --filter @titration/mcp check`, `pnpm --filter @titration/mcp test`, `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- The OpenAPI document is updated for every route this ticket changes.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
