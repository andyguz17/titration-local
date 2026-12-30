# Ticket 03 · A report as a piece

Feature: `playbook-studio` · Epic: `03-pieces` · Size: L · Depends on: `03-pieces/02-analysis-as-piece`

## Read first

- `docs/modules/12-playbooks/playbook-studio/brief.md` and `/home/andres/Helios/titration/.claude/workflow/features/playbook-studio/brief.md` (decision 6; Givens: a report is always filled from an analysis; the format of ADR 0038)
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md` and `.agents/skills/ui/SKILL.md`
- `docs/design/modules/12-playbooks/brief.md` ("Walkthrough and why" points 4 to 7), `docs/decisions/0038-playbooks-as-files-in-titration.md`
- Artboards in `docs/design/mockups/conversation-first/project/`: `Studio-Report.dc.html` (and `Studio.dc.html` for the strip)
- The format today: `.agents/skills/playbook-authoring/SKILL.md` and its `template/`, `services/titration/playbooks/README.md`, `services/titration/Titration.Infrastructure/Playbooks/` (`PlaybookFormat.cs`, `PlaybookFolder.cs`, `PlaybookRules.cs`, `PlaybookCatalog.cs`), `services/titration/Titration.Application/Playbooks/` (`Playbook.cs`, `PlaybookDtos.cs`, `GetPlaybook/`, `ReadPlaybookPage/`, `InstallPlaybook/`), `services/titration/Titration.Api/Playbooks/PlaybooksEndpoints.cs`
- The format's tests: `services/titration/Titration.Tests/Playbooks/` (`PlaybookFormatTests.cs`, `PlaybookContentTests.cs`, `PlaybookContentCheck.cs`, `PlaybookShippingTests.cs`, `PlaybookFolders.cs`, `PlaybooksOpenApiTests.cs`)
- The report: `services/titration/Titration.Application/Reports/` (`CreatePageReport/`, `WritePageReportText/`, `GetPageReport/`, `Pages/PageReportRejections.cs`), `services/titration/Titration.Api/Reports/PageReportsEndpoints.cs`, and the text format of a report (`{{name.field}}`, `::figure`, `::to-write "…"`) in `services/mcp/README.md`
- `services/mcp/Titration/PlaybookTools.cs`, `PageReportTools.cs`, `services/mcp/Titration.Mcp.Tests/PlaybookToolTests.cs`
- `services/assistant/src/conversation/infrastructure/installed-playbooks.ts`, `services/assistant/.agent/skills/product/report-from-analysis/SKILL.md`
- `apps/web/src/pages/conversation/` (`ReportPanel.tsx`, `ReportPaper.tsx`, `ReportVersionView.tsx`, `reportPage.ts`), `apps/web/src/stores/page-report.ts`; the parts `DocumentView` and the slot still to be written in `packages/ui/src/components/document-view/`
- Ticket `03-pieces/02-analysis-as-piece` (spec): the piece routes, `piece=`, the strip, `used_by_report`

## Requirement

A report is a piece of the draft, the studio shows what fills each of its sections, and the playbook format can hold reports.

Service, the draft:

1. **A report in a studio Conversation.** A report (`POST /reports/pages`) may be made from an analysis that is a piece of the draft of the same Conversation, even though that analysis is not saved to the Library; the Library is not written. This relaxed rule applies only inside a draft's Conversation (a Conversation whose draft has the status `draft`, for an analysis that is a piece of that draft or belongs to that Conversation); everywhere else the rule of today stays (409 `analysis-not-in-library`).
2. **A piece from birth.** A report created in a Conversation whose draft has the status `draft` is added to the draft's `pieces` in the same step, as `{ kind: "report", id, name, runs }` (`name` is the report's title as it is now; `runs` is the `runs` of the analysis it reads). The analysis it reads is a piece too: if it is not, it is added in the same step, before the report.
3. `AddPlaybookPiece` accepts `kind: "report"` with the same rules as an analysis (same Conversation, idempotent) and adds the report's analysis when it is not a piece.
4. **The refusal is now real.** `RemovePlaybookPiece` of an analysis that a report piece of the draft reads answers 409 `used_by_report` with `reports: [{ id, name }]`; nothing changes. Removing the report first, then the analysis, works. `titration_remove_playbook_piece` answers it as the result `{ removed: false, reason: "used_by_report", reports }` (ticket 02 defined the shape).
5. A report that was deleted leaves the pieces with it.

The playbook format (one change, in this ticket, everywhere it is written down):

6. `playbook.json` may hold `reports[]`: one `{ name, title, summary, analysis }` per folder under `reports/`. `name` is lower kebab-case and equals the folder name; `analysis` is the `name` of one entry of `analyses[]`. `reports/<name>/report.md` holds the report's layout: the text of a report as `report-artifact` stores it (headings, prose, `{{calculation.field}}`, `::figure …`, `::to-write "…"`).
7. `PlaybookFormat` reads the reports and refuses a playbook when: an entry has no folder or a folder has no entry; `report.md` is missing or empty; `analysis` names no analysis of the playbook; a number reference names a calculation that analysis does not have. A playbook with no `reports` field and no `reports/` folder is valid exactly as today: the six native playbooks are not edited and stay valid.
8. `GET /playbooks/{id}` lists `reports` (`name`, `title`, `summary`, `analysis`), empty when there are none, and "what is inside" counts them. `GET /playbooks/{id}/reports/{name}` (use case `ReadPlaybookReport`) answers `{ name, title, analysis, source }` for an installed playbook, with the same refusals as `GET /playbooks/{id}/analyses/{name}/page`.
9. The format is written down in the same ticket: step and "Done when" of `.agents/skills/playbook-authoring/SKILL.md` (which no longer says "Not for … reports"), an example `reports/example-report/report.md` and its entry in `.agents/skills/playbook-authoring/template/`, a sentence in `services/titration/playbooks/README.md`, the "Playbooks" section of `services/titration/README.md`, and an amendment paragraph in ADR 0038.

Tools and the Assistant (tools, data and context only):

10. `titration_read_playbook` returns the playbook's `reports`; a new read-only tool `titration_read_playbook_report` (`playbookId`, `name`) returns the layout (`source`) and the analysis it reads, so the Assistant can make that report with the existing report tools once the playbook's analysis is open. It is in the MCP class `PlaybookTools` (it reads an installed playbook, not a draft) and on the Assistant's allow-list, the installed-playbooks context names the reports of each installed playbook, and `services/mcp/README.md` lists the tool. No script of when to make the report is written.

Web, the studio, view Page with a report selected (`Studio-Report.dc.html`):

11. The strip shows the report with its name and `Report`, after the analyses.
12. The panel shows the line `Each section says where its content comes from. Numbers always come from an analysis.` in the place where an analysis shows `Preview with <Organization name> data`.
13. Under it, the report's layout: its title; then each section of the text with its heading and, for each part of the section, where the content comes from:
    - prose with number references: the prose as written, each number previewed with the Organization's data as the report panel draws it, and the line `Written by the Assistant from the analysis <analysis name>`;
    - a figure: the line `The figure from the analysis <analysis name>, with its data date.` (derived copy: the board says "The table from the analysis"; a figure is not always a table);
    - a part to be written (`::to-write "…"`): the marked slot of `report-artifact` with its text, and the line `Left empty for the author.`;
    - prose with no reference: the prose and the line `Written by the Assistant` (derived copy: the board draws no such section).
14. A report with no text yet shows `Nothing is written yet.` The view is read-only; a new version of the report after a turn shows without a reload.

## Acceptance

Observable statements; the validator checks them from the outside.

1. In a Conversation with a draft, `POST /reports/pages` for the draft's analysis (not in the Library) answers 201, and `GET /playbook-drafts/{id}` lists a piece of kind `report` after the analysis; `GET /library` does not list the analysis.
2. In a Conversation with no draft, `POST /reports/pages` for an unsaved analysis still answers 409 `analysis-not-in-library`.
3. `DELETE /playbook-drafts/{id}/pieces/analysis/{analysisId}` answers 409 `used_by_report` naming the report while the report is a piece; the pieces do not change. After `DELETE …/pieces/report/{reportId}` it answers 200.
4. A report created for an analysis of the Conversation that had been removed from the pieces brings that analysis back as a piece, before the report.
5. The studio shows the report in the strip with `Report`; selected, it shows the line of point 12, each section heading, `Written by the Assistant from the analysis <name>` under a section with numbers, and the slot's text with `Left empty for the author.`
6. Asking the Assistant for a report adds a piece of kind `report`; asking it to remove the analysis leaves the pieces unchanged.
7. `GET /playbooks/{id}` of a native playbook answers `reports: []`; the six native playbooks load as before.
8. The format tests accept a playbook with a well-formed report and refuse each of the four cases of point 7.
9. The MCP server lists `titration_read_playbook_report` (read-only).
10. The authoring skill, its template, the catalog README and ADR 0038 describe `reports`.

## Constraints

- Every query and command is scoped by `X-Organization-Id`.
- Shared error codes: 404 `draft_not_found` for a draft the Organization does not have, 409 `draft_published` for any write on a published draft.
- Use cases live under `services/titration/Titration.Application/Playbooks/Drafts/`, the studio tools in the MCP class `PlaybookDraftTools`, and what the Assistant knows about them in `services/assistant/.agent/skills/product/playbook-studio/SKILL.md`; a tool this ticket adds is added to that skill and to the allow-list in this ticket.
- The shared contract is fixed: the draft's JSON, the piece routes of ticket 02, the tool names, `used_by_report`. This ticket adds the `report` kind's behaviour, `reports` in the format and in `GET /playbooks/{id}`, `GET /playbooks/{id}/reports/{name}` and `titration_read_playbook_report`.
- One report reads one analysis, as in `report-artifact`. A playbook with only a report does not exist.
- The report's own model, routes, versions and text format do not change, except the rule of point 1. The earlier `reports` model is not touched.
- The web reuses the report parts (`ReportPaper`, the slot, the number) and adds the source lines; it does not rebuild the page of paper. Pages never call HTTP; types come from `openapi.gen.ts` (generated).
- No modal, no card; only `@helios/ui` parts; tokens, not hex. Vocabulary of AGENTS.md rule 9: Assistant, Conversation, Organization, playbook, Guide; never "chat", "tenant", "template", "import", "sync", "mapping" (the folder `template/` of the authoring skill keeps its name; no text a person reads uses the word).
- Everything stored is wiped on deploy: no migration of older content beyond the schema change itself.
- Tool descriptions and context say what exists; how the Assistant words its answers and when it offers the report is its judgement.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Writing the report into the files of a draft and into Download (`04-guide-and-source/04`), requirements (`05/01`), Publish (`05/03`).
- A report that reads several analyses; editing the report's text in the studio; the report's version list and Save to Library inside the studio.
- Adding a report to any native playbook.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass: format tests (`PlaybookFormatTests`, `PlaybookContentTests`) with a playbook that holds a report and the four refusals; handler and endpoint tests for the piece rules and `ReadPlaybookReport`; tool tests; web tests for the report piece.
- `pnpm --filter @titration/titration check` and `test`, `pnpm --filter @titration/mcp check` and `test`, `pnpm --filter @titration/assistant check` and `test`, `pnpm --filter @titration/web check` and `test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
