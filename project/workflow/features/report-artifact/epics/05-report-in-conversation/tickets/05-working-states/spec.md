# Ticket 05 · The working states

Feature: `report-artifact` · Epic: `05-report-in-conversation` · Size: S · Depends on: `05-report-in-conversation/01-row-and-panel`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 20)
- `.agents/skills/ui/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/report-artifact/brief.md` (decisions 1 to 7, Givens) and `docs/modules/03-report/report-artifact/brief.md`
- `apps/web/README.md` (Rules: pages never call HTTP, stores do; only `shell/` imports the router; `shell/boundary.test.ts`)
- Design boards: `docs/design/mockups/conversation-first/project/` (after epic 01 folds them; until then `/home/andres/Helios/titration/.claude/workflow/features/report-artifact/proposal/project/`): `Report-Making.dc.html`, `Report-Updating.dc.html`
- The analysis panel this one imitates, part by part: `apps/web/src/pages/conversation/` (`ConversationPage.tsx`, `AnalysisPanel.tsx`, `AnalysisVersionView.tsx`, `AnalysisVersionLine.tsx`, `AnalysisSource.tsx`, `useSaveToLibrary.ts`, `savedSubtitle.ts`, `analysisStatus.ts`), `apps/web/src/shell/` (`AssistantTurnArtifacts.tsx`, `analysisLinks.ts`, `savedVersionLines.ts`, `useOpenAnalysis.ts`, `useOpenAnalysisByItself.ts`, `openedOnTheRight.ts`), `apps/web/src/stores/` (`page-analysis.ts`, `page-version.ts`, `page-version-list.ts`, `saved-versions.ts`), and the tests `apps/web/src/shell/ConversationAnalysisPanel.test.tsx`, `ConversationAnalysisVersions.test.tsx`, `ConversationVersionLines.test.tsx`

## Requirement

What the panel and the row show while the Assistant drafts or changes the report, and while the panel loads. The mechanisms are the analysis panel's, generalised, and nothing is invented: the report shows the same states the analysis panel shows today (`analysisStatusOf` for the status beside the header, the reads that follow the write tools of the turn, the page staying until the new version arrives), plus the two small things the boards draw for a report (the waiting bars and the word on the row).

The analysis panel has live states in code: `Being made` and `Updating` (a turn that links to the analysis is running; the first turn that linked to it is `Being made`, a later one `Updating`) and `Not finished` (the last turn that wrote it was stopped or failed), shown beside the header by `ArtifactStatus`, and `Save to Library` disabled while one shows. The report takes the same three words by the same rule (a turn whose tool results link to this report), through the same function generalised.

1. Being made. While the first turn that links to the report runs, the panel is open (ticket 01 opens it by itself) and shows what exists so far: the title, the `Prepared by` line, and the text the report has at the moment, which follows the Assistant's writes without a reload (the store reads again after each tool of the turn that writes a report finishes: `titration_create_page_report`, `titration_write_page_report`, `titration_edit_page_report`, `titration_start_from_report_version`). After the last written section two grey waiting bars stand where the rest will come (board `Report-Making`). The status `Being made` shows beside the header, `Save to Library` is disabled, the version control is not shown until the report has a text, and the data date shows. The thread draws no row for the turn that is still running (rows are drawn when a turn is no longer running, as for an analysis).
2. Updating. While a later turn that links to the report runs (a change asked for), the page stays as it is, with no waiting bars, until the new version arrives, then shows it; the status `Updating` shows beside the header; and the row of the report under the earlier answer reads `Report · open on the right · updating` while the report is open and `Report · updating` while it is not (board `Report-Updating`). When the version arrives the word `updating` goes from the row, the status goes, and the control shows the new version.
3. Not finished. When the last turn that wrote the report was stopped or failed, the status `Not finished` shows beside the header, as on the analysis; the row says nothing more than `Report`.
4. Loading. While the report is read the panel shows the Close-only header and `Loading the report`; while an earlier version is read it shows `Loading the version`.
5. The page the person reads is always a version the service stored: nothing partial of a single write is drawn.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given a Conversation where the Assistant is asked to make a report, then while the turn runs the panel `Report` opens by itself, the status `Being made` shows beside the header, and `Save to Library` is disabled; once a text exists the page shows it with waiting bars after it; no row for the running turn is in the thread.
2. Given the turn ended, then the status is gone, the waiting bars are gone, the row under the answer reads `Report · open on the right`, the version control shows, and `Save to Library` is enabled.
3. Given a report open and the person asks for a change, then while the turn runs the status `Updating` shows, the page stays as it was without waiting bars, and the row under the earlier answer reads `Report · open on the right · updating`; when the turn ends the row reads `Report · open on the right`, and the page shows the new version with the control on it.
4. Given the report row of a report that is not open and a change is running, then its line reads `Report · updating`.
5. Given the last turn that wrote the report was stopped, then `Not finished` shows beside the header and the row reads `Report`.
6. Given the report is being read, then `Loading the report` shows with the Close-only header; given an earlier version is being read, then `Loading the version` shows.

## Constraints

- The new report is a new model beside the earlier one. The earlier `reports` tables, `/reports` endpoints, pages, the `reports` store and the MCP tools `titration_list_reports`, `titration_get_report`, `titration_list_report_run_outputs` are not changed or removed; the new report's store and service modules get their own names (`page-report`, `page-report-version`, `page-report-version-list` for stores) and never reuse the old `reports` ones.
- The report is read and changed only through the service routes `GET /reports/pages/{id}`, `GET /reports/pages?conversationId=<id>`, `GET /reports/pages/{id}/versions`, `GET /reports/pages/{id}/versions/{version}` and `PUT /reports/pages/{id}/library`, and the Assistant's tools; the web never writes the text of a report. The list route gives the reports of a Conversation (id, title, version, inLibrary) the way `listConversationAnalyses` gives its analyses; the `?report=<id>` link in a turn's tool result is what makes the row of that turn.
- The report panel imitates the analysis panel part by part. A part both panels need (the header skeleton with its Close and disabled More, the version line with its list, the saving hook and the failure line, the not-found / failed / loading forms, the read-only line-numbered view) is generalised so both use it; it is not copied. The analysis's behaviour and copy do not change: the existing `ConversationAnalysis*.test.tsx` and `ConversationVersionLines.test.tsx` stay green.
- The status words beside the report header (`Being made`, `Updating`, `Not finished`) are the analysis panel's own; no board draws them for a report: inferred, pending row 294. No state the analysis panel does not have is invented; the only additions are the waiting bars and the `updating` word on the row, both drawn on the boards. The difference between the boards and the analysis panel (the boards draw no status word beside the header, the analysis panel does) is resolved by keeping the analysis panel's status; the implementer says so in the report.
- The row's trailing word is a small, optional addition to the shared row (`ArtifactRow`) in `@helios/ui`; the analysis's row is unchanged.
- The turns that count as writing the report are found from the links in their tool results (`?report=<id>`), not from the text of the answer.
- Nothing scripts how the Assistant behaves; this ticket changes no prompt and no skill.
- AGENTS.md rule 9: the words in the interface and the copy are Assistant, Conversation, Organization; never "chat", "commit", "mapping", "import" or "sync".
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Making the report draft in pieces (the Assistant decides how it writes); the text the page shows is what the service holds.
- The version line and the lines in the Conversation (ticket 02), Save (ticket 04), the not-found and failed forms (ticket 01).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green (the boundary test included).
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
