# Ticket 01 · The row and the report panel

Feature: `report-artifact` · Epic: `05-report-in-conversation` · Size: M · Depends on: `03-assistant-reports/01-report-tools`, `04-page-pieces/03-embedded-figure`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 20)
- `.agents/skills/ui/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/report-artifact/brief.md` (decisions 1 to 7, Givens) and `docs/modules/03-report/report-artifact/brief.md`
- `apps/web/README.md` (Rules: pages never call HTTP, stores do; only `shell/` imports the router; `shell/boundary.test.ts`)
- Design boards: `docs/design/mockups/conversation-first/project/` (after epic 01 folds them; until then `/home/andres/Helios/titration/.claude/workflow/features/report-artifact/proposal/project/`): `Report.dc.html`, `Report-Source-Deleted.dc.html`
- The analysis panel this one imitates, part by part: `apps/web/src/pages/conversation/` (`ConversationPage.tsx`, `AnalysisPanel.tsx`, `AnalysisVersionView.tsx`, `AnalysisVersionLine.tsx`, `AnalysisSource.tsx`, `useSaveToLibrary.ts`, `savedSubtitle.ts`, `analysisStatus.ts`), `apps/web/src/shell/` (`AssistantTurnArtifacts.tsx`, `analysisLinks.ts`, `savedVersionLines.ts`, `useOpenAnalysis.ts`, `useOpenAnalysisByItself.ts`, `openedOnTheRight.ts`), `apps/web/src/stores/` (`page-analysis.ts`, `page-version.ts`, `page-version-list.ts`, `saved-versions.ts`), and the tests `apps/web/src/shell/ConversationAnalysisPanel.test.tsx`, `ConversationAnalysisVersions.test.tsx`, `ConversationVersionLines.test.tsx`

## Requirement

A report opens beside its Conversation as the analysis does, from a row under the answer that made it or from the address, and shows the page of paper.

1. The row. A turn whose tool results carry a link with `?report=<id>` leaves, at the end of its answer, one row per report (in the order they were first linked, each with the latest title the tools gave): the report icon, the title, and the muted line `Report`; while that report is open on the right the line reads `Report · open on the right` and the row is outlined as the analysis's is. Pressing the row goes to `/conversations/<conversation id>?report=<id>`. As for an analysis, the row is drawn only when the turn is no longer running. A turn that links to an analysis and a report leaves both rows, the analysis first or second as the tools linked them.
2. The address. `report=<id>` in the address of a Conversation opens the report panel on the right (`ConversationPage` picks the report panel in place of the analysis panel); the address is the state, so a reload and the browser's back keep it. One thing is on the right at a time: opening a report takes `analysis`, `document`, `page`, `cite`, `view` and `version` out of the address; opening an analysis or a document takes `report` out. The last one opened is on the right and the rows of both stay in the Conversation and reopen each. If a hand-written address carries both `analysis` and `report`, the report is shown.
3. Opening by itself. While a turn runs, the first tool result that links to a report opens it on the right, by the rule `useOpenAnalysisByItself` follows for an analysis (generalised to both kinds): a turn that already linked to one when the page was reached, or that opened one once, never opens it again, so Close is respected; a report already open stays as it is.
4. The header: the report icon; the title; one muted subtitle; the segmented `Visual | Source` (Visual selected); `Save to Library` while the report is not in the Library; `More`, drawn but disabled with the hint `Nothing here yet.` (as on the analysis); `Close`. Close takes `report`, `view` and `version` out of the address and the panel goes; the menu rests on its rail while a report is open and comes back as the person left it.
5. The subtitle. A report made from an analysis that came from a playbook reads `Report · draft, not saved yet · from the playbook <name>`, the name a link to the Playbooks page (`/playbooks`); any other reads `Report · draft, not saved yet · made by the Assistant`. A report in the Library reads `Report · in the Library · <the same origin>` (the change of the subtitle on saving is ticket 04's). The origin is the origin of the analysis the report was made from.
6. Visual shows the page of paper from the report's text and its `values`: the title; the line `Prepared by <person> · <Organization>` as the report's `preparedBy` says; the sections as headings in the order written; each linked number as the value the service resolved, underlined as a link whose title reads `From <analysis title>, version <n>`; each figure through the embedded figure of `04-page-pieces/03-embedded-figure`, with its line `From the analysis <title>, version <n> · data as of <date>`; each `::to-write` as the slot `<its sentence>` still to be written, drawn by the page of paper of `04-page-pieces/02-paper-number-slot`; at the end the Sources line `Every underlined number and the figure come from the analysis <title>, version <n> · data as of <date>` (without the date when the analysis version has none).
7. Pressing a linked number opens the analysis on the version the report uses, beside this same Conversation: the address becomes `/conversations/<this conversation id>?analysis=<analysis id>&version=<n>` and the analysis panel shows that version (the Library address `/library/<analysis id>` is not used here, so the person stays in the Conversation; the report's row stays and reopens the report; opened from `/library/reports/<id>` a number opens the analysis's Library address, epic 06 ticket 01).
8. The analysis deleted. When the report says its analysis is deleted, the page shows `source deleted` in place of each number, the figure is a marked gap with the words `The analysis this figure came from was deleted.`, its line reads `From the analysis <title>, version <n> · deleted`, and the Sources line reads `The analysis <title> was deleted. Its numbers and its figure are no longer shown.` No stale number is shown anywhere. Nothing else on the panel changes (board `Report-Source-Deleted`).
9. Not found and not read. A report id that does not exist for the Organization shows the Close-only header and `This report does not exist.`. A read that fails shows the Close-only header, `This report could not be loaded.`, `Nothing was lost. Try again in a moment.` and a `Try again` button that reads again. (The loading form is ticket 05's.)
10. The composer. While a report is open the composer names it to the Assistant as the item of the page: the item `{kind: "report", id, label, version: {open, newest}}`: `label` its title, `open` and `newest` the ordinal places (first version = place 1) of the version shown and of the newest in the report's list of versions (the analysis does the same with kind `analysis`; the Assistant reads this item, epic 03 ticket 02); the composer's placeholder is the one the analysis's open state uses.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given a Conversation whose answer linked to a report, when it is opened, then under that answer there is a row with the report icon, the title and `Report`; with the report open the line reads `Report · open on the right`.
2. Given the address `/conversations/<id>?report=<report id>`, when it is opened, then the panel `Report` is on the right with the title in its header, the buttons `Visual`, `Source`, `Save to Library`, `More` (disabled) and `Close`, and no panel `Analysis`.
3. Given the report is not in the Library and was made from a playbook analysis, then its subtitle reads `Report · draft, not saved yet · from the playbook <name>` with the name a link; made from an analysis of no playbook, `Report · draft, not saved yet · made by the Assistant`.
4. Given the report has two linked numbers, a figure and a `::to-write` line, when Visual shows, then the title, `Prepared by <person> · <Organization>`, the two numbers as the resolved values (links with the title `From <analysis title>, version <n>`), the figure with its `From the analysis` line, the to-write slot and the Sources line are all on the page.
5. Given a linked number, when it is pressed, then the address becomes `/conversations/<id>?analysis=<analysis id>&version=<n>` and the analysis panel shows that version; the report row is still under the answer and, pressed, brings the report back with `analysis` gone from the address.
6. Given the analysis of the report was deleted, when the report opens, then `source deleted` stands in place of each number, the figure is a marked gap, and the Sources line says the analysis was deleted; no number of the analysis shows.
7. Given `?report=<an id that does not exist>`, then `This report does not exist.` shows; given a failing read, then `This report could not be loaded.` with `Try again`, and pressing it reads again.
8. Given a turn that creates a report while the Conversation is open, then the report opens on the right by itself once; after Close, the same turn does not open it again; and when the panel was closed, the answer's row opens it.
9. Given an analysis open on the right and then the report row pressed, then the report is on the right and `analysis` is out of the address; pressing the analysis row brings the analysis back; both rows stay.
10. Given the report open and a turn sent, then the turn's context carries the item `{kind: "report", id, label: <title>, version: {open: n, newest: n}}`.
11. Given the report open, when Close is pressed, then the panel goes, the address has no `report`, and the menu is whole again; while open the menu is a rail.

## Constraints

- The new report is a new model beside the earlier one. The earlier `reports` tables, `/reports` endpoints, pages, the `reports` store and the MCP tools `titration_list_reports`, `titration_get_report`, `titration_list_report_run_outputs` are not changed or removed; the new report's store and service modules get their own names (`page-report`, `page-report-version`, `page-report-version-list` for stores) and never reuse the old `reports` ones.
- The report is read and changed only through the service routes `GET /reports/pages/{id}`, `GET /reports/pages?conversationId=<id>`, `GET /reports/pages/{id}/versions`, `GET /reports/pages/{id}/versions/{version}` and `PUT /reports/pages/{id}/library`, and the Assistant's tools; the web never writes the text of a report. The list route gives the reports of a Conversation (id, title, version, inLibrary) the way `listConversationAnalyses` gives its analyses; the `?report=<id>` link in a turn's tool result is what makes the row of that turn.
- The report panel imitates the analysis panel part by part. A part both panels need (the header skeleton with its Close and disabled More, the version line with its list, the saving hook and the failure line, the not-found / failed / loading forms, the read-only line-numbered view) is generalised so both use it; it is not copied. The analysis's behaviour and copy do not change: the existing `ConversationAnalysis*.test.tsx` and `ConversationVersionLines.test.tsx` stay green.
- The report reads come from stores (`page-report`, and for a version `page-report-version`), the services layer holds the HTTP calls; no page calls HTTP; only `shell/` knows the router (the hook for the `report` address parameter and the report row live in `shell/` next to `useOpenAnalysis` and `AssistantTurnArtifacts`).
- Copy exactly as above; the report icon is the one `@helios/ui` draws for a report (the Library's report row uses it too); if none exists the ticket adds it to `@helios/ui/icons`.
- The numbers and the figure are those the service answers in `values` and the pinned analysis version; the web resolves nothing itself and never reads live results of the analysis.
- `openedOnTheRight.ts` is the memory of what was opened: it stays as it is unless the report needs a new kind there; do not make Close bring back a previously opened analysis (the analysis's Close does not).
- AGENTS.md rule 9: the words in the interface and the copy are Assistant, Conversation, Organization; never "chat", "commit", "mapping", "import" or "sync".
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The line under the header with the data date and the version control, versions, an earlier version, `version` in the address (ticket 02).
- Source (ticket 03), the save and its lines in the Conversation (ticket 04), the Being made / Updating states and the loading form (ticket 05).
- The Library rows and `/library/reports/<id>` (epic 06), the comments bar, Publish, Export PDF.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green (the boundary test included).
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
