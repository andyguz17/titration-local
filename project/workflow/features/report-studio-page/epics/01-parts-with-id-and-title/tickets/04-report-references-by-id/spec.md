# Ticket 04 · A report references a part by its id

Feature: `report-studio-page` · Epic: `01-parts-with-id-and-title` · Size: M · Depends on: `01-parts-with-id-and-title/03-blocks-by-id`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 11, 12, 13, 20)
- `.agents/skills/backend/SKILL.md` and `.agents/skills/ui/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/report-studio-page/brief.md` ("Precondition for /execute"; decision 4; "Settled by logic" 13, 14, 14a, 15; "Contracts fixed here", which epic 03 builds on what this ticket leaves) and `docs/modules/03-report/report-studio-page/brief.md`
- `docs/decisions/0020-assistant-skills-agents-and-client-tools.md`
- GitHub issue #603 (acceptance: "A report keeps showing a part after the text of that part changes …, because it is referenced by id"); its sentence about tables going in only when asked for is void
- The report as pull request #613 leaves it: `services/titration/Titration.Application/Reports/Pages/FirstReportText.cs`, `ReportReferences.cs`, `PageReportResolver.cs`, `PageReportDto.cs` (`PageReportFigureDto`, `PageReportBlockDto`, `PageReportOffersDto`), `KeptAnalysis.cs`, `PageReportRejections.cs`, `services/titration/Titration.Application/Reports/CreatePageReport/`, `WritePageReportText/`, `services/titration/Titration.Domain/Reports/Pages/`, `services/titration/Titration.Infrastructure/Reports/Pages/NpgsqlPageReportReader.cs`, `NpgsqlPageReportWriter.cs`, `services/titration/Titration.Infrastructure/Database/Migrations/050_page_reports.sql`, `services/titration/Titration.Api/Reports/PageReportsEndpoints.cs`, `services/titration/openapi/titration.json`
- Tests: `services/titration/Titration.Tests/Reports/FirstReportTextTests.cs`, `PageReportReferencesTests.cs`, `PageReportsPersistenceTests.cs`, `PageReportVersionsPersistenceTests.cs`, `PageReportsOpenApiTests.cs`
- MCP: `services/mcp/Titration/PageReportTools.cs` (`titration_get_page_report`, `offers`), `services/mcp/Titration.Mcp.Tests/PageReportToolTests.cs`
- The web: `apps/web/src/pages/conversation/ReportFigure.tsx`, `ReportFigure.test.tsx`, `ReportPaper.tsx`, `reportPage.ts`, `apps/web/src/stores/page-report.ts`, `apps/web/src/services/page-reports/index.ts`, `apps/web/src/artifact-frame/messages.ts` (`PieceBlock`), `useArtifactFrameHost.ts`, `apps/web/src/services/titration/openapi.gen.ts` (generated)
- The Assistant's knowledge: `services/assistant/.agent/skills/product/report-from-analysis/SKILL.md`, `services/assistant/.agent/skills/pages/page-report-document/`, `page-report-editor/`, `page-reports/`, `services/assistant/src/conversation/infrastructure/agent-knowledge-files.spec.ts`

## Requirement

A report recognises a part of its analysis by the part's id, and knows its title.

1. Wherever a report names a part of its analysis (its stored content, what it answers on read, what it accepts on write, the first content the service composes), the reference is the part's id. The fingerprint of a block is not a reference anywhere in a report.
2. Each part a report shows carries the part's title at the report's analysis version. The title is data: it is the accessible name of the figure (and, in later epics, what the bar and the version label read). The paper draws no heading of its own above a part.
3. What a report offers of its analysis lists the parts as id, title and kind (`text`, `number`, `table`, `part`; a `control` and the `head` never go into a report). The MCP result that carries `offers` lists them that way, and the descriptions of the report tools speak of a part by its id and title.
4. A reference to an id the report's analysis version does not have is refused as an unknown reference is refused today (`unknown-reference`, naming it, nothing written).
5. A report keeps showing a part after the text of that part changes in the analysis version the report is on: the reference holds because it is the id.
6. The web draws a figure from the part's id: the frame finds the part by it, and the key of a figure's frame is built from the id.
7. The skill `product/report-from-analysis` (and the page guides of the report that name a figure) speak of the parts of the analysis by id and title: which parts the analysis has is read from `offers`, a part is named by its id, and its title is what the person reads.
8. Stored reports carry the reference by id; the migration is edited in place (everything stored is wiped on deploy).

A report still starts with every part of its analysis, in page order, a block of controls left out (pull request #613). No rule depends on a part being a table or a chart.

## Acceptance

1. A report created from an analysis whose page has the parts `opening`, `totals`, `by-week` and `week-table` lists, on read, those four parts in page order, each by its id and with the title the page gives it.
2. No reference to a part in what the report answers is a fingerprint: each is an id of the page (lowercase letters, digits and hyphens).
3. After the page of the analysis is written again with other text inside `by-week`, the report still lists `by-week` with its title, and its version has not changed.
4. The MCP tool that reads a report answers `offers` whose parts each have `id`, `title` and `kind`; the ids are those of the page.
5. Writing to a report a reference to a part id the analysis does not have is refused with `unknown-reference` and writes nothing.
6. In the web, the accessible name of the figure of a part is the part's title, and the paper shows no heading above the part that the analysis page does not draw.
7. `services/assistant/.agent/skills/product/report-from-analysis/SKILL.md` names a part by its id and title and does not mention a fingerprint.

## Constraints

- Brief, "Contracts fixed here", quoted, for what epic 03 makes of this ticket's reference: "`part`: `part` (the id of the part in the analysis), `title` (the part's title at the report's analysis version)." This ticket leaves the id and the title where that contract reads them; it does not build the `blocks` list.
- Brief, settled by logic 15, quoted: "The fingerprint stays only to tell that a part changed between versions (the \"New in version N\" mark); identity is the id."
- Brief, decision 4: the sentence of issue #603 about tables going in only when asked is void.
- AGENTS.md rule 10: no new UI. The report page looks as pull request #613 leaves it. Brief, settled by logic 14a, quoted: "In a report the title of a part is data (the accessible name of the figure, the bar, the version label); the paper draws no heading of its own above a part."
- AGENTS.md rule 9 vocabulary: Assistant, Conversation; never "chat", "commit", "mapping", "import", "sync". Rule 11: handlers, reader and writer as they are; no new use case. Rule 12: logs carry report id, analysis id, versions and part ids only. Rule 20: tests state the rule (a part is referenced by id) and the fingerprint tests of a reference are rewritten.
- The error format and the codes of the page-report routes do not change.
- Skills and tool descriptions for the Assistant are written as capabilities, never as what it cannot do or what used to exist; never script how the Assistant answers.
- No mocked data, no example data and no compared magic strings in product code.
- No migration of stored content.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The report's content as an ordered list of blocks, `madeBy`, `change`, the three use cases and their endpoints: epic `03-report-content-blocks`.
- The MCP tools that move a block, take it out, put a part back or write a text, and the removal of the whole-source write and the find-and-replace edit: epic `07-by-the-assistant`.
- The places for text "Opening" and "For decision" in a new report: `03-report-content-blocks/04-places-in-new-report`.
- Moving a report to a newer version of its analysis: `report-newer-analysis`.
- The picker of the + and the kind a part declares for it: `report-studio-add-part`.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check`, `pnpm --filter @titration/titration test`, `pnpm --filter @titration/mcp check`, `pnpm --filter @titration/mcp test`, `pnpm --filter @titration/web check`, `pnpm --filter @titration/web test`, `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
