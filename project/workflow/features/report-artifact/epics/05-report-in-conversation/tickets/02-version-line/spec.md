# Ticket 02 · The version line

Feature: `report-artifact` · Epic: `05-report-in-conversation` · Size: M · Depends on: `05-report-in-conversation/01-row-and-panel`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 20)
- `.agents/skills/ui/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/report-artifact/brief.md` (decisions 1 to 7, Givens) and `docs/modules/03-report/report-artifact/brief.md`
- `apps/web/README.md` (Rules: pages never call HTTP, stores do; only `shell/` imports the router; `shell/boundary.test.ts`)
- Design boards: `docs/design/mockups/conversation-first/project/` (after epic 01 folds them; until then `/home/andres/Helios/titration/.claude/workflow/features/report-artifact/proposal/project/`): `Report.dc.html`, `Report-Version-Menu.dc.html`, `Report-Version-Earlier.dc.html`, `Report-Source-Deleted.dc.html` (conversation lines `Version 1.1.0`)
- The analysis panel this one imitates, part by part: `apps/web/src/pages/conversation/` (`ConversationPage.tsx`, `AnalysisPanel.tsx`, `AnalysisVersionView.tsx`, `AnalysisVersionLine.tsx`, `AnalysisSource.tsx`, `useSaveToLibrary.ts`, `savedSubtitle.ts`, `analysisStatus.ts`), `apps/web/src/shell/` (`AssistantTurnArtifacts.tsx`, `analysisLinks.ts`, `savedVersionLines.ts`, `useOpenAnalysis.ts`, `useOpenAnalysisByItself.ts`, `openedOnTheRight.ts`), `apps/web/src/stores/` (`page-analysis.ts`, `page-version.ts`, `page-version-list.ts`, `saved-versions.ts`), and the tests `apps/web/src/shell/ConversationAnalysisPanel.test.tsx`, `ConversationAnalysisVersions.test.tsx`, `ConversationVersionLines.test.tsx`

## Requirement

The line under the header of the report panel, the report's own versions, and the lines the versions leave in the Conversation. It is the line of the analysis (`AnalysisVersionLine`, `VersionLine`, `VersionList` of `@helios/ui`) generalised so a version is shown by its label (`1.1.0`) and not only by a number; the analysis keeps showing `Version 2` exactly as today.

1. The line. Under the header, once the report has a text: at the left the version control `Version <v>` (the version open, dotted, for example `Version 1.1.0`) with what that version changed and its time beside it as the analysis's line shows them; at the right `Data as of <date> <time>`, the data date of the pinned analysis version (`analysis.dataAsOf` the service gives), written in the Organization's time zone exactly as the analysis's data line writes it, and nothing when the analysis version has no data date. A report with no text yet shows no version control (ticket 05 owns what the page shows then).
2. The list. Pressing the control opens the list `Versions`, newest first, one row per version: `Version <v>`, the tag `Latest` on the newest, the time, and what that version changed (the version's change text as the service lists it); the open version is marked as the analysis's list marks it. While the list is read it says `Loading the versions`; when it cannot be read it says `The versions could not be loaded.` with `Try again`.
3. An earlier version. Picking an earlier row closes the list, puts `version=<v>` (the dotted label, for example `version=1.0.0`) in the address and shows that version's page and data date: the line is the tinted one of the analysis, `Version 1.0.0 of 2` (its place among the versions, of how many there are), its change text and time, and `Back to version 1.1.0`. Picking the newest row, or `Back to version <newest>`, takes `version` out of the address and shows the newest. A `version` that is not a version of this report shows the newest. The numbers in an earlier version are those that version kept (its `values`), and the Sources line and each figure line name the analysis version that earlier report version was pinned to. Reload and the browser's back keep the version open. While an earlier version is being read the panel says `Loading the version`; a version that does not exist says `This version does not exist.`; one that cannot be read says `This version could not be loaded.`, `Nothing was lost. Try again in a moment.` and `Try again` (the analysis's forms, shared).
4. A change asked for from an earlier version is made from it. While an earlier version is open, a message sent in the composer names to the Assistant the report as the item `{kind: "report", id, label: <title>, version: {open, newest}}`, `open` and `newest` being ordinal places in the list of versions (1 is the first version; `Version 1.0.0 of 2` is open 1, newest 2), as the analysis sends them; the Assistant then starts from that version with `titration_start_from_report_version`. When the turn made a version, the address goes back to the newest (the rule `useOpenNewVersionAfterChange` follows, generalised); a turn that made none (a question, a refusal, a stop) leaves the earlier version open.
5. The Conversation lines. After the answer whose turn made a version, the Conversation says `Version <v>` for every version of a report the Conversation changed except the first (`1.0.0`), and `Version <v>, made from version <m>` when that version was started from an earlier one; each sits after the last turn that started at or before its time, in time order with the other lines (`savedVersionLines` extended: `threadLines` takes the report's versions beside the analyses' and the Library lines). The reports it reads are those the turns of the Conversation linked to (`?report=<id>`), each read through the service's versions list.
6. Following new versions. While the panel is open, each version the Assistant makes in this Conversation shows without a reload: the version control, the list and the page follow it, in the Conversation that made the report and in a Conversation started from the Library beside a report made elsewhere (the fix `library-page` made for the analysis: the store follows the Conversation the report is shown beside, `open(reportId, { conversationId })` as `page-analysis` does).

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given a report with versions V1 and V2 (V2 newest), when it is open, then under the header: `Version <V2>` at the left and `Data as of <date> <time>` at the right when the pinned analysis version has a data date, none when it has not.
2. Given the control is pressed, then the list shows two rows, newest first: `Version <V2>` with the tag `Latest` and the change text of V2, `Version <V1>` without the tag and the change text of V1, each with a time; pressing outside or on the control closes it.
3. Given `Version <V1>` is picked, then the address holds `version=<V1>`, the line is tinted and reads `Version <V1> of 2` with `Back to version <V2>`, the page shows V1's text (the Summary sentence of V1, not V2's), and `Back to version <V2>` takes `version` out of the address and shows V2's text.
4. Given `?report=<id>&version=<V1>` is loaded, then the earlier version is open at once; a `version` that does not exist shows the newest; a reload keeps the version open.
5. Given an earlier version open, when the person asks for a change and the Assistant makes a version, then the address returns to the newest, the page shows the new text, and under the answer the Conversation says `Version <new>, made from version <V1>`; a question that makes no version leaves the earlier version open.
6. Given the Assistant changes the open report, then after its answer the Conversation shows the line `Version <new>` and the panel shows `Version <new>` with it in the list as `Latest`, without a reload; the first version of a report leaves no line.
7. Given a Conversation of its own with a report made in another Conversation open beside it (the case of a Conversation started from the Library), when its message asks for a change, then the panel follows the new version made there the same way.

## Constraints

- The new report is a new model beside the earlier one. The earlier `reports` tables, `/reports` endpoints, pages, the `reports` store and the MCP tools `titration_list_reports`, `titration_get_report`, `titration_list_report_run_outputs` are not changed or removed; the new report's store and service modules get their own names (`page-report`, `page-report-version`, `page-report-version-list` for stores) and never reuse the old `reports` ones.
- The report is read and changed only through the service routes `GET /reports/pages/{id}`, `GET /reports/pages?conversationId=<id>`, `GET /reports/pages/{id}/versions`, `GET /reports/pages/{id}/versions/{version}` and `PUT /reports/pages/{id}/library`, and the Assistant's tools; the web never writes the text of a report. The list route gives the reports of a Conversation (id, title, version, inLibrary) the way `listConversationAnalyses` gives its analyses; the `?report=<id>` link in a turn's tool result is what makes the row of that turn.
- The report panel imitates the analysis panel part by part. A part both panels need (the header skeleton with its Close and disabled More, the version line with its list, the saving hook and the failure line, the not-found / failed / loading forms, the read-only line-numbered view) is generalised so both use it; it is not copied. The analysis's behaviour and copy do not change: the existing `ConversationAnalysis*.test.tsx` and `ConversationVersionLines.test.tsx` stay green.
- The version number of a report is the dotted string the service gives and is never computed or reformatted by the web; `version` in the address carries it as written. Ordered by the service's list order, not by comparing strings.
- The analysis's lines, list and address (`version=2`) behave exactly as before; the shared line and list take a label and an ordinal instead of a bare number.
- The report's version reads live in stores (`page-report-version`, `page-report-version-list`) in the same shape as the analysis's; reads give up after the same deadline (`withinDeadline`).
- A report made from another version of its analysis is not a thing here: every version of one report names the analysis version it was pinned to as the service says it.
- AGENTS.md rule 9: the words in the interface and the copy are Assistant, Conversation, Organization; never "chat", "commit", "mapping", "import" or "sync".
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Used in (epic 06), telling that the analysis has a newer version.
- Source (ticket 03), Save to Library and its line (ticket 04), working states (ticket 05).
- Starting from an earlier version in the service or the tool (epics 02 and 03); only the web's part, the item sent and the return to the newest, is here.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green (the boundary test included).
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
