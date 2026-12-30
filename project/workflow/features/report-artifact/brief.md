# A report made from an analysis

Slug: `report-artifact` · Created: 2026-12-07 · Branch: `feat/report-artifact` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/report-artifact` · Slot: 8 · Issue: #385

## Request

`/analyze report-artifact`: the feature brief `docs/modules/03-report/report-artifact/brief.md`.

## Understanding

A person with an analysis saved to the Library asks the Assistant to turn it into a report. A page of paper opens on the right: a title, who prepared it, sections of text, a figure taken from the analysis and a section marked as still to be written. Every number that comes from the analysis is an underlined link to it, the figure is the analysis's own piece shown alone, and everything stays on the version of the analysis the report was made from and says so. The report has its own versions, one per change, is changed by asking and is saved to the Library, where it becomes a row. The analysis lists the reports that use it beside its version.

## Scope

In:
- "Turn this into a report" asked in a conversation with an analysis that is saved to the Library.
- The report as an artifact on the right: header (report icon, title, one muted subtitle, Visual | Source, Save to Library while not saved, More drawn off, Close), a line under the header with the data date and the report's version, and the page of paper.
- The page: title, "Prepared by", sections, linked numbers, a figure that is one piece of the analysis page shown alone with its "From the analysis …, version N · data as of …" line, a section still to be written, a Sources line at the end.
- The report's own versions: every change asked for is the next version by itself; the list of versions on the line under the header; an earlier version open; a change asked for from an earlier version.
- Changing by asking: rewrite a passage, add or remove a section.
- Save to Library with its line in the conversation; a report row in the Library; the Reports filter working; a saved report opened from the Library.
- Source: the text of the report with its references in view, read only.
- States: being drafted, being changed, save failed, the analysis deleted.
- On an analysis: "Used in N reports" beside its version, each report a link with the version of the analysis it uses.
- The design folded into the repo first (epic 01).

Out:
- Comments and the bar on a selected passage (`report-comments`).
- Publish, the Draft badge, Export PDF (`report-publish-and-export`). The list of a report's versions moves from that feature to this one.
- A report asked for with no analysis, or from several analyses, and telling the person that the analysis has a newer version or moving the report to it (pending row 235).
- Typing in the document.
- The earlier report pages (`/reports`, the three-step flow, templates, the editor) and their tables: left untouched; issue #486 retires them. No data is migrated (everything stored is wiped on deploy).
- A Status column in the Library (pending row 286).

## Decisions from the briefing

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | Which version of the analysis does a report read once the analysis changes? | The version it was made from, always, and the page says which. Nothing moves by itself. | Andy: what is brought from the analysis stays on its version and is transparent; nothing is made up or moved underneath a reader. |
| 2 | What version does a report carry and when does it change? | Its own version, independent of the analysis's, behaving like an analysis's: the report has a version from its first draft, every change asked for is the next version by itself, Save to Library adds no version. The number is dotted (`1.0.0`, `1.1.0`, …) and only the second number moves in this feature. | Andy: "same behaviour" as the analysis. The dotted form is the Analysis brief's rule; when the first and third numbers move belongs to `report-publish-and-export`. |
| 3 | Where is the report's version shown, and can earlier versions be opened? | Exactly as on an analysis: a line under the header with the version control and its list; earlier versions open from it; the subtitle carries no version. | Andy chose the full analysis behaviour over the artboards' subtitle. The list of versions moves here from `report-publish-and-export`. |
| 4 | Where does an analysis show the reports that use it? | A control "Used in N reports" beside the version control on the line under the header, opening a list; each row is the report's name as a link, "Report · version X · in the Library or draft, not saved yet · uses version N of this analysis", and "Earlier version" when N is not the newest. Always a list, also for one report. Absent when no report uses the analysis. No History view. | Andy asked for something like the version dropdown with a hyperlink and picked proposal A from the canvas. Closes pending row 278. |
| 5 | How does the analysis's figure reach the report? | The same piece of the analysis page, as it is in the pinned version, shown alone inside the page of paper. Not redrawn, not a picture. | Andy: everything built in an analysis is a block of code (page, SQL, Python); that same code goes to the report, isolated. |
| 6 | What does Source show for a report? | The text of the report as written, with the references to the analysis's calculations and pieces in view. Read only. | Whoever wants to check where a number comes from can, without controls on the page. |
| 7 | What happens when a linked number is pressed? | It is a link: it opens the analysis on the version the report uses; its title reads "From <analysis>, version N". The page ends with a Sources line naming the analysis, its version and the data date. | Same link gesture as the line under the figure; covers reports with numbers and no figure. |

Givens (decided by a document or by the analysis's existing behaviour, not asked):

- A report is made only from an analysis that is saved to the Library (feature brief, Design gaps). Asked for an unsaved one, the service refuses with a stable error code and the Assistant says why.
- A number is addressed `name.field` of a named calculation of the analysis (ADR 0035). A figure is addressed by the identity of a block of the analysis page in that version (the block identity `analysis-page-craft` introduces).
- When a report is created, the results of the calculations of the analysis version it uses are kept with the report, with their "data as of", so the report never reads live results. (Found in exploration: the newest version of an analysis keeps no results until the next version is made.)
- A piece that depends on the page's controls (period, hospital, service) is shown with the default values the page has in that version. A report has no controls.
- The Assistant creates and changes reports through typed tools of the service (ADR 0020). The Assistant decides what the report says and how it is split into sections; nothing scripts its behaviour per scenario.
- An unsaved report belongs to its conversation and is removed with it, like an unsaved analysis.
- The analysis deleted: the page says "source deleted" in place of each number, the figure is a marked gap, the Sources line says so; no stale number is shown (pending row 183's rule).
- Vocabulary: AGENTS.md rule 9. Copy on the proposal boards is guidance; where a board's text disagrees with existing honest wording of the product, the existing wording wins and a pending row is raised.
- One predefined person owns everything until identity exists (pending row 234): "Prepared by" is that person and the Organization.
- A change asked for from an earlier version, the working states and the save-failed line behave as on an analysis.

## Contracts every ticket shares

- The new report is a model of its own beside the earlier one; the earlier `reports` tables, `/reports` endpoints, pages and MCP tools are untouched.
- Service routes (Organization-scoped, verbs, headers and error shape as the page-analysis routes): `POST /reports/pages` (no text, no version yet), `GET /reports/pages?conversationId=`, `GET /reports/pages/{id}`, `PUT /reports/pages/{id}/text` (first write is `1.0.0`, later writes move the second number), `GET /reports/pages/{id}/versions[/{version}]`, start from an earlier version as the analysis does, `PUT /reports/pages/{id}/library` (no undo, no version), `DELETE /reports/pages/{id}`, `POST /reports/pages/delete-by-conversation`, `GET /analyses/{id}/used-in`, `GET /library` with kind `report` and a `reports` count.
- Error codes: `analysis-not-found`, `analysis-not-in-library`, `unknown-reference`, `report-not-found`, `report-not-written`, `version-not-found`.
- Report text: Markdown; `{{name.field}}` or `{{name.field#N}}` for a number; `::figure <fingerprint> · title "…"` for a piece (the block's fingerprint in the pinned analysis version); `::to-write "…"` for a section still to be written.
- MCP tools: `titration_create_page_report`, `titration_get_page_report`, `titration_write_page_report`, `titration_edit_page_report`, `titration_save_report_to_library`, `titration_list_report_versions`, `titration_start_from_report_version`; each carries the link `/conversations/<conversationId>?report=<id>`. Assistant skill: `report-from-analysis`.
- Frame: optional `block` on `load`, a `height` message, failure kind `block`.
- Web: `report=<id>`, `view`, `version=<dotted label>` beside a conversation; `/library/reports/<id>` for a saved report; turn context item `{kind:"report", id, label, version:{open, newest}}`.

## Dependency on `analysis-page-craft`

`feat/analysis-page-craft` (unmerged on 2026-12-07) replaces the declared `AddedComponent` ids with per-block identity (`PageBlock`: fingerprint, line, order, stored per version) and adds the server page renderer. Epic 04 ticket 01 and epic 02 ticket 03 address a figure by that identity. `/execute report-artifact` starts after `analysis-page-craft` is on `main`; the orchestrator merges `origin/main` into `feat/report-artifact` before the first ticket.

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `docs/design` | Fold the proposal boards, briefs, pending rows, artifacts registry | `.agents/skills/refine-canvas/SKILL.md`, `.agents/skills/mockup-artboards/SKILL.md`, `.agents/skills/design-brief/SKILL.md`, `docs/design/modules/03-report/brief.md`, `docs/design/modules/02-analysis/brief.md`, `docs/design/mockups/conversation-first/` |
| `services/titration` | The new report: model, use cases, endpoints, Library, Used in | `.agents/skills/backend/SKILL.md`, `services/titration/README.md`, `Titration.Domain/Analyses/Pages/`, `Titration.Application/Analyses/` (CreatePageAnalysis, WritePage, SaveAnalysisToLibrary, ListPageAnalysisVersions, GetPageAnalysisVersion, StartFromPageAnalysisVersion, ListLibrary, DeleteConversationAnalyses), `Titration.Api/Analyses/AnalysesEndpoints.cs`, `LibraryEndpoints.cs`, migrations `036`, `044`–`048`, `docs/decisions/0035-*.md` |
| `services/mcp` | Report tools for the Assistant | `services/mcp/README.md`, `services/mcp/Titration/PageAnalysisTools.cs`, `PageAnalysisVersionTools.cs`, `ReportTools.cs`, `Results/ToolResult.cs` |
| `services/assistant` | What the Assistant knows about reports | `services/assistant/.agent/README.md`, `.agent/skills/product/analysis-page/`, the earlier `page-report-*` and `report-section` skills, `src/conversation/commands/selection-commands.ts` |
| `packages/ui` | The page of paper, the linked number, the section to be written, the embedded figure | `.agents/skills/ui/SKILL.md`, `packages/ui/README.md`, `docs/decisions/0012-helios-ui-component-library.md`, `src/components/document-view/`, `figure/`, `rich-text/`, `artifact/`, `version-list/` |
| `apps/web` | The report panel, its row, versions, Source, Save, Library rows, Used in | `apps/web/README.md`, `src/pages/conversation/` (ConversationPage, AnalysisPanel, AnalysisVersionView, AnalysisVersionLine, AnalysisSource, AnalysisPageFrame, useSaveToLibrary, savedSubtitle), `src/artifact-frame/`, `src/shell/` (AssistantTurnArtifacts, analysisLinks, savedVersionLines, useOpenAnalysis, openedOnTheRight), `src/stores/` (page-analysis, page-version, page-version-list, saved-versions, library-list), `src/pages/library/` |

Design sources for every UI ticket: the proposal boards kept in `/home/andres/Helios/titration/.claude/workflow/features/report-artifact/proposal/project/` until epic 01 folds them into `docs/design/mockups/conversation-first/project/`: `Report.dc.html`, `Report-Making.dc.html`, `Report-Updating.dc.html`, `Report-Version-Menu.dc.html`, `Report-Version-Earlier.dc.html`, `Report-Save-Failed.dc.html`, `Report-Source.dc.html`, `Report-Source-Deleted.dc.html`, `Library-Report.dc.html`, `Main.dc.html` (Used in, closed; folded as `Artifact-Used-In.dc.html`), `Used-A-Open.dc.html` (Used in, open; folded as `Artifact-Used-In-Open.dc.html`).

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-design-to-repo` | The confirmed proposal is in the repo's design sources, briefs and pending rows | 1 |
| `02-report-service` | The service creates a report from a saved analysis, keeps its versions, resolves its references, saves it to the Library and answers which reports use an analysis | 6 |
| `03-assistant-reports` | Asked in a conversation, the Assistant drafts, changes and saves a report | 2 |
| `04-page-pieces` | `@helios/ui` and the page frame can draw the page of paper, a linked number, a section to be written and one piece of an analysis alone | 3 |
| `05-report-in-conversation` | The report opens on the right of its conversation with its header, page, versions, Source, Save and working states | 5 |
| `06-library-and-used-in` | A saved report is a row of the Library and an analysis lists the reports that use it | 2 |

## Design gaps recorded

Rows added to `docs/design/05-pending.md` by the first commit of `feat/report-artifact`:

- 291: Report boards R2 to R5 and Task-FromReport still draw the version in the subtitle; redraw with the line under the header when `report-comments` and `report-publish-and-export` are built.
- 292: when the first and the third number of a report's version move; decided for now: only the second moves.
- 293: a piece of an analysis that depends on the page's controls is shown in a report with the page's defaults; open: letting the report fix other values.
- 294: three places no board draws, built from what an analysis already shows (the column beside a report opened from the Library, a piece that cannot be shown, the status word beside the header).

Rows changed by epic 01: 278 closed (Used in lives on the line under the header; no History view), 235 narrowed (the pinned version is decided; the newer-version notice stays open), 286 unchanged.

## Open questions

None. The briefing does not end with open questions.
