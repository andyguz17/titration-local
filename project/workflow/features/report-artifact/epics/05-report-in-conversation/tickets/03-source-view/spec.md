# Ticket 03 · Source of a report

Feature: `report-artifact` · Epic: `05-report-in-conversation` · Size: S · Depends on: `05-report-in-conversation/01-row-and-panel`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 20)
- `.agents/skills/ui/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/report-artifact/brief.md` (decisions 1 to 7, Givens) and `docs/modules/03-report/report-artifact/brief.md`
- `apps/web/README.md` (Rules: pages never call HTTP, stores do; only `shell/` imports the router; `shell/boundary.test.ts`)
- Design boards: `docs/design/mockups/conversation-first/project/` (after epic 01 folds them; until then `/home/andres/Helios/titration/.claude/workflow/features/report-artifact/proposal/project/`): `Report-Source.dc.html`
- The analysis panel this one imitates, part by part: `apps/web/src/pages/conversation/` (`ConversationPage.tsx`, `AnalysisPanel.tsx`, `AnalysisVersionView.tsx`, `AnalysisVersionLine.tsx`, `AnalysisSource.tsx`, `useSaveToLibrary.ts`, `savedSubtitle.ts`, `analysisStatus.ts`), `apps/web/src/shell/` (`AssistantTurnArtifacts.tsx`, `analysisLinks.ts`, `savedVersionLines.ts`, `useOpenAnalysis.ts`, `useOpenAnalysisByItself.ts`, `openedOnTheRight.ts`), `apps/web/src/stores/` (`page-analysis.ts`, `page-version.ts`, `page-version-list.ts`, `saved-versions.ts`), and the tests `apps/web/src/shell/ConversationAnalysisPanel.test.tsx`, `ConversationAnalysisVersions.test.tsx`, `ConversationVersionLines.test.tsx`

## Requirement

The `Source` view of the report panel shows the report's text, read only, as the analysis's Source shows its code: monospaced, one line per line of the text, with line numbers. It is the analysis Source (`AnalysisSource`, the `CodeBlock` of `@helios/ui/code`) used for a text with no tabs: the report has one file.

1. Pressing `Source` puts `view=source` in the address; pressing `Visual` takes it out; a reload keeps the view. `Source` shows the text exactly as the service stores it for the version open, line by line, with the line numbers 1 to N at the left, in a monospaced face; the references of the text (`{{name.field}}`, `{{name.field#N}}`, `::figure …`, `::to-write "…"`) are visible as written, not resolved.
2. It is read only: nothing in it can be typed into or edited, and no control of editing is drawn.
3. It works for an earlier version: with `version=<v>` open, `Source` shows the text of that version, and the line under the header stays (tinted for an earlier version). Opening the newest version again shows the newest text.
4. The panel's header and line under it do not change between Visual and Source; the page of paper is not drawn while `Source` shows. The view switch behaves the same for a report whose analysis was deleted (the text is the same as written, the references are visible).
5. A report with no text yet shows `Nothing is written yet.` in `Source`.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given a report with text, when `Source` is pressed, then the address holds `view=source`, the text shows with line numbers starting at 1 and as many numbered lines as the text has lines, the text `{{pending_totals.rate}}` is visible as written, and so are the `::figure` and `::to-write` lines.
2. Given `Source` shows, then it cannot be edited (no editable field takes typing) and no editing control is drawn.
3. Given `Visual` is pressed, then the page of paper shows again and `view` is gone from the address; a reload at `?report=<id>&view=source` opens on Source.
4. Given an earlier version is open (`version=<v>&view=source`), then Source shows that version's text (the one that differs from the newest in its Summary line) and the tinted line stays.
5. Given a report with no text yet, then Source says `Nothing is written yet.`.

## Constraints

- The new report is a new model beside the earlier one. The earlier `reports` tables, `/reports` endpoints, pages, the `reports` store and the MCP tools `titration_list_reports`, `titration_get_report`, `titration_list_report_run_outputs` are not changed or removed; the new report's store and service modules get their own names (`page-report`, `page-report-version`, `page-report-version-list` for stores) and never reuse the old `reports` ones.
- The report is read and changed only through the service routes `GET /reports/pages/{id}`, `GET /reports/pages?conversationId=<id>`, `GET /reports/pages/{id}/versions`, `GET /reports/pages/{id}/versions/{version}` and `PUT /reports/pages/{id}/library`, and the Assistant's tools; the web never writes the text of a report. The list route gives the reports of a Conversation (id, title, version, inLibrary) the way `listConversationAnalyses` gives its analyses; the `?report=<id>` link in a turn's tool result is what makes the row of that turn.
- The report panel imitates the analysis panel part by part. A part both panels need (the header skeleton with its Close and disabled More, the version line with its list, the saving hook and the failure line, the not-found / failed / loading forms, the read-only line-numbered view) is generalised so both use it; it is not copied. The analysis's behaviour and copy do not change: the existing `ConversationAnalysis*.test.tsx` and `ConversationVersionLines.test.tsx` stay green.
- The text shown is the `source` the service returns for the report or for the version; the web adds, resolves and rewrites nothing, and adds no line of its own.
- No syntax highlighting is needed beyond what the shared code view gives for plain text or Markdown; if the shared view has no such language the ticket adds the plain one to it.
- AGENTS.md rule 9: the words in the interface and the copy are Assistant, Conversation, Organization; never "chat", "commit", "mapping", "import" or "sync".
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Editing the text, typing in the document, comments, selection (out of the feature).
- The Visual page (ticket 01), the version line (ticket 02).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green (the boundary test included).
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
