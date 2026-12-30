# Ticket 04 · Save to Library and its lines

Feature: `report-artifact` · Epic: `05-report-in-conversation` · Size: S · Depends on: `05-report-in-conversation/02-version-line`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 20)
- `.agents/skills/ui/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/report-artifact/brief.md` (decisions 1 to 7, Givens) and `docs/modules/03-report/report-artifact/brief.md`
- `apps/web/README.md` (Rules: pages never call HTTP, stores do; only `shell/` imports the router; `shell/boundary.test.ts`)
- Design boards: `docs/design/mockups/conversation-first/project/` (after epic 01 folds them; until then `/home/andres/Helios/titration/.claude/workflow/features/report-artifact/proposal/project/`): `Report.dc.html` (`Save to Library`), `Report-Save-Failed.dc.html`, `Report-Source-Deleted.dc.html` (the line `Saved to the Library`)
- The analysis panel this one imitates, part by part: `apps/web/src/pages/conversation/` (`ConversationPage.tsx`, `AnalysisPanel.tsx`, `AnalysisVersionView.tsx`, `AnalysisVersionLine.tsx`, `AnalysisSource.tsx`, `useSaveToLibrary.ts`, `savedSubtitle.ts`, `analysisStatus.ts`), `apps/web/src/shell/` (`AssistantTurnArtifacts.tsx`, `analysisLinks.ts`, `savedVersionLines.ts`, `useOpenAnalysis.ts`, `useOpenAnalysisByItself.ts`, `openedOnTheRight.ts`), `apps/web/src/stores/` (`page-analysis.ts`, `page-version.ts`, `page-version-list.ts`, `saved-versions.ts`), and the tests `apps/web/src/shell/ConversationAnalysisPanel.test.tsx`, `ConversationAnalysisVersions.test.tsx`, `ConversationVersionLines.test.tsx`

## Requirement

Saving the report from its panel, the line it leaves in the Conversation, and the line when saving does not work. It is `useSaveToLibrary` and `SaveFailure` of the analysis panel used for both kinds, and `savedVersionLines` extended with the report's save.

1. Pressing `Save to Library` once saves the report through the service (`PUT /reports/pages/{id}/library`). While the request runs the button is disabled (one save at a time). It is also disabled while a turn of the Conversation is writing the report and while the report has no text yet.
2. After a save that worked: the Conversation says `Saved to the Library` (a line after the last turn that started at or before the moment the service says it was saved, in time order with the version lines); the subtitle becomes `Report · in the Library · <the same origin>`; the `Save to Library` button is gone; `Visual`, `Source`, `More` and `Close` stay; the version line and the list are unchanged and show no new version, and `GET /reports/pages/{id}/versions` lists the same versions as before. The line stays after a reload of the Conversation (read again from the report: `inLibrary` and its save moment).
3. A save that did not work (the service refuses or does not answer) says, at the right of the line under the header, beside the data date, `It could not be saved to the Library. Its versions are still here; save again.` with the first sentence in the destructive colour, announced as an alert; the subtitle stays `Report · draft, not saved yet · …`; the button stays and is enabled; the Conversation gets no `Saved to the Library` line and no version is added. Pressing the button again tries again; when it works the failure line is gone and step 2 holds. The failure line goes at the next press, not by itself.
4. The saved report keeps being the same report: the panel shows the same version it showed, the same address, and the report's row in the Conversation is unchanged.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given an unsaved report with a text, when `Save to Library` is pressed once, then the Conversation shows `Saved to the Library` once, the subtitle reads `Report · in the Library · …`, and the button is gone.
2. Given the save worked, then `GET /reports/pages/{id}/versions` has the same number of entries as before and the control still reads the same version.
3. Given the Conversation is reloaded after the save, then `Saved to the Library` is still under the answer and the button is still gone.
4. Given the save request fails with 500, when `Save to Library` is pressed, then the line `It could not be saved to the Library. Its versions are still here; save again.` shows under the header, the subtitle still says `draft, not saved yet`, the button is still there and enabled, and the Conversation has no `Saved to the Library` line.
5. Given the failure line shows and the next save works, when the button is pressed again, then the failure line is gone and the save is shown as in the first statement.
6. Given a report with no text, or a turn writing it, then `Save to Library` is disabled.

## Constraints

- The new report is a new model beside the earlier one. The earlier `reports` tables, `/reports` endpoints, pages, the `reports` store and the MCP tools `titration_list_reports`, `titration_get_report`, `titration_list_report_run_outputs` are not changed or removed; the new report's store and service modules get their own names (`page-report`, `page-report-version`, `page-report-version-list` for stores) and never reuse the old `reports` ones.
- The report is read and changed only through the service routes `GET /reports/pages/{id}`, `GET /reports/pages?conversationId=<id>`, `GET /reports/pages/{id}/versions`, `GET /reports/pages/{id}/versions/{version}` and `PUT /reports/pages/{id}/library`, and the Assistant's tools; the web never writes the text of a report. The list route gives the reports of a Conversation (id, title, version, inLibrary) the way `listConversationAnalyses` gives its analyses; the `?report=<id>` link in a turn's tool result is what makes the row of that turn.
- The report panel imitates the analysis panel part by part. A part both panels need (the header skeleton with its Close and disabled More, the version line with its list, the saving hook and the failure line, the not-found / failed / loading forms, the read-only line-numbered view) is generalised so both use it; it is not copied. The analysis's behaviour and copy do not change: the existing `ConversationAnalysis*.test.tsx` and `ConversationVersionLines.test.tsx` stay green.
- The line `Saved to the Library` is the analysis's own constant (`SAVED_TO_LIBRARY`); one wording for both.
- The save is the service's route only; the web never marks a report saved before the service answers.
- The report read carries whether it is in the Library and the moment it was saved (`inLibrary`, `savedAt`, as an analysis does); the Conversation's save line reads them through the store, with no other route.
- AGENTS.md rule 9: the words in the interface and the copy are Assistant, Conversation, Organization; never "chat", "commit", "mapping", "import" or "sync".
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Removing a report from the Library (there is no undo of a save anywhere), the Library row, `/library/reports/<id>` (epic 06).
- Used in, Publish, Export PDF, the Draft badge.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green (the boundary test included).
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
