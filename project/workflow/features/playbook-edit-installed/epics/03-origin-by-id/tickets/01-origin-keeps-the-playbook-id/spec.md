# Ticket 01 · The origin keeps the playbook's id

Feature: `playbook-edit-installed` · Epic: `03-origin-by-id` · Size: L · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 3, 9, 10, 11, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/playbook-edit-installed/brief.md` ("Decisions from the briefing" and "Settled by logic" bind this ticket)
- `docs/modules/12-playbooks/playbook-edit-installed/brief.md`, "Decisions of 2026-12-16" first
- `.agents/skills/backend/SKILL.md`; ADR 0038 (point 9), ADR 0043 (point 5), ADR 0015; `services/titration/README.md` (page analyses, `GET /library`); pending rows 335 and 348
- Origin: `services/titration/Titration.Domain/Analyses/Pages/AnalysisOrigin.cs`, `PageAnalysisVersion.cs` (`FirstOf`), `services/titration/Titration.Domain/Reports/Pages/PageReport.cs`; migrations 036, 040, 050, 057
- Written by: `CreatePageAnalysisHandler.cs` (the id is at hand there), `NpgsqlPageAnalysisWriter.cs` (insert and copy), `CreatePageReportHandler.cs`, `NpgsqlPageReportWriter.cs`
- Read by: `StoredPageAnalysis.cs`, `NpgsqlPageAnalysisReader.cs`, `NpgsqlPageReportReader.cs`, `NpgsqlLibraryReader.cs`, `ListLibraryHandler.cs`, `LibraryCursors.cs`, `SiblingTitles.cs` and its three callers
- Names: `services/titration/Titration.Application/Playbooks/IPlaybookCatalog.cs`, `OrganizationPlaybookCatalog.cs` (Helios playbooks are in memory, the Organization's in the database)
- Consumers: `services/mcp/Titration/PageAnalysisVersionTools.cs`, `services/mcp/README.md`, the fixtures of `apps/web`
- Tests: `SiblingTitlesTests.cs`, `ListLibraryTests.cs`, `ListLibraryHandlerTests.cs`, `AnalysesOpenApiTests.cs`, `PlaybookForTheAssistantPersistenceTests.cs`, `PageReportsPersistenceTests.cs`

Paths and names were read on `origin/main` on 2026-12-16, before #644 was merged; where #644 moved something, follow what is there now.

## Requirement

An analysis made from a playbook, its copies and the reports made from it record the playbook's id. The id is the tie; a name is only what is shown.

- **The name shown is the one the playbook has now** (the published one; a name changed in the studio counts once it is published), in every answer that carries an origin, for analyses and reports, and in the line of a first version, "Made from the playbook <name>". The name recorded when the analysis was made is kept for one case: the playbook is no longer in the catalog. A playbook that is not installed is still in the catalog.
- `origin` gains `playbookId` (null for the Assistant); `kind`, `name` and `version` stay.
- `GET /library?order=playbook` groups by id. Each group is `{ playbookId, playbook, count }`, `playbook` being the name now. Order, pages and cursors work as documented, with no analysis lost or repeated when a playbook is renamed between two pages. The search matches the name now, not an earlier one.
- Two saved analyses of one playbook never share a title, and "one playbook" is its id: it holds after a rename, and also when two saves race. Two playbooks may each have an analysis of the same title.
- The MCP tools that describe the origin say what it holds now.

Write the decision as an amendment dated 2026-12-16 of ADR 0038, mentioned where ADR 0043 says what an analysis keeps: the analysis is tied by id because a name is a label the person can change. Update rows 335 and 348 of `docs/design/05-pending.md`.

## Acceptance

Observable statements; the validator checks them from the outside.

1. After a rename and Publish, the analyses and the report made before answer with the new name and the same `playbookId`.
2. The Library has one group for them, with the new name.
3. Searching the new name finds them; searching the earlier one does not, unless a title or an owner holds it.
4. A title already saved from that playbook is refused after the rename too.
5. The playbook removed (not installed): the analyses still show its name now.

## Constraints

- No backfill and no support for rows stored before: stored data is wiped on a deploy. Follow how the latest migrations say it. Add a migration; do not edit an applied one.
- Names are resolved once per request, never once per row.
- Every query is scoped to the Organization.
- The web must still compile: adapt its fixtures to the new fields here; its behaviour is the next ticket.
- Vocabulary of AGENTS.md rule 9. Copy exactly as quoted here.
- Follow the existing structure of the workspace; no new pattern or dependency without stating it in the report.

## Out of scope

- The web's grouping, folding and links (next ticket). The count on the detail (`04-saved-by-the-team`).
- `playbook_versions` and the changes of a draft: they are history and keep the name of their moment.
- What the header says when the playbook has a newer version (`playbook-update`).

## Definition of done

- Tests guard the new rules; none pins looks or copy alone. Tests that pinned the old behaviour are changed or removed here and listed in the report with the reason.
- The titration build and `services/titration/Titration.Tests` are green, and `pnpm --filter @titration/web check` and `test` too when a contract changed.
- The MCP build and `services/mcp/Titration.Mcp.Tests` are green.
- READMEs and doc comments that describe what changed stay true. No dead code, no commented-out code, no TODOs.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
