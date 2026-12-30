# Ticket 01 · Library report rows

Feature: `report-artifact` · Epic: `06-library-and-used-in` · Size: M · Depends on: `05-report-in-conversation/04-save-and-status-lines`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/report-artifact/brief.md` (decisions 2 and 3, the Library copy) and `docs/modules/03-report/report-artifact/brief.md`
- `.agents/skills/ui/SKILL.md`, `apps/web/README.md`
- Design: `docs/design/mockups/conversation-first/project/Library.dc.html` (L1 with the report row), `docs/design/modules/11-library/brief.md`, `docs/design/modules/03-report/brief.md`. Until epic 01 lands the board is `/home/andres/Helios/titration/.claude/workflow/features/report-artifact/proposal/project/Library-Report.dc.html`.
- The precedent, which this ticket extends: `/home/andres/Helios/titration/.claude/workflow/features/library-page/epics/03-library-page/` and `04-open-from-library/`
- Code: `apps/web/src/pages/library/` (`LibraryPage.tsx`, `LibraryTable.tsx`, `LibraryAnalysisPage.tsx`, `LibraryStates.tsx`, `routes.tsx`, their tests), `apps/web/src/stores/library-list.ts`, `apps/web/src/services/analyses/index.ts` (`listLibrary`), `apps/web/src/services/titration/index.ts` (`LibraryItem`, `LibraryKind`, `LibraryCounts`), `apps/web/src/shell/useStartConversation.ts`, `apps/web/src/shell/router.tsx`, `apps/web/src/pages/conversation/AnalysisPanel.tsx` and the report panel of `05-report-in-conversation/01-row-and-panel` and `04-save-and-status-lines`

## Requirement

Saved reports are rows of the Library, and a row opens the report on its own.

The list (`/library`):

- A report saved to the Library is a row beside the analyses, in the same order (newest update first). A report that is not saved is never listed.
- The row's name cell shows the report icon (not the analysis icon), the report's title as a link to `/library/reports/<id>` (highlighted by the search as analyses are), and a second line `Report · <origin> · version <version>` where `<origin>` is "from the playbook <name>" or "made by the Assistant, no playbook", the same two wordings an analysis row uses, and `<version>` is the report's own dotted version, for example "1.1.0".
- Data shows "As of <date>" of the version of the analysis the report is pinned to, worded and zoned exactly as an analysis row words it; a dash when that version has no data date.
- Owner and Updated as for an analysis. The columns stay Name, Data, Owner, Updated. There is no Status column.
- The filter "Reports" is enabled and carries its count; "All" and "Analyses" keep carrying theirs, and "All" is the sum of the two. Picking "Reports" lists only reports; picking "Analyses" lists only analyses; the search applies to both and finds a report by its name. The counts follow the search as they do today.
- Empty, no result, loading and error states of the page are unchanged, including their texts.

The report on its own (`/library/reports/<id>`), reached by picking the name or by its address:

- Right: the report in the artifact panel exactly as it shows beside a conversation: header with the report icon, title and the subtitle "Report · in the Library · <origin>", Visual | Source, the line under the header with the version control ("Version <version>" with its list) and the data date, the page of paper, and Source. There is no Save to Library button, because it is saved. The newest version shows. A linked number and the line under a figure open the analysis at its Library address (`/library/<analysis id>`), not a conversation, since there is none here.
- Left: the conversation column with no turns, as `/library/<analysisId>` has it: heading "Ask about this report", line "Or say what to change. The page on the right updates as it is made.", the suggestions of the turn that made the report's newest version when the service says which turn it was (up to three; none and no message when there is none or they cannot be read), and the composer.
- The menu is a rail while the report is open and whole again on `/library`; Library stays the current entry; the top bar shows the report's title. Closing the panel goes to `/library`.
- No conversation is created by opening it. Reloading the address shows the same.
- The first message typed there (typed or picked from a suggestion) starts a Conversation through `useStartConversation`, as it does for an analysis, and the person lands on `/conversations/<id>?report=<report id>` with the report still on the right. The Assistant is told the page is a report of the Library: the context item is `{kind: "report", id, label: <title>, version: {open, newest}}` with ordinal places (the first version is place 1), the same item as beside a conversation. In that conversation the report follows its new versions: when the Assistant changes it, the panel shows the next version and its text without a reload, and back in the Library the row shows that version and is first.
- An id that does not exist, or a report not saved to the Library: the panel's not-found state, with the invitation on the left without suggestions.

## Acceptance

1. A saved report is a row of the Library with the report icon, its title as a link to `/library/reports/<id>`, the second line `Report · made by the Assistant, no playbook · version 1.1.0` (for a report of the Assistant's analysis changed once), Data a dash when the analysis version has none, Owner and Updated.
2. A report left as a draft is not listed.
3. "Reports" is enabled with its count; the counts of "All" and "Analyses" are right (All = Analyses + Reports); saving one report raises "Reports" and "All" by one and "Analyses" by none.
4. Picking "Reports" shows only reports, picking "Analyses" shows only analyses, and the search finds a report by its name and not by anything else of the row.
5. The column headers are Name, Data, Owner, Updated.
6. Picking the name opens `/library/reports/<id>` with the report alone on the right: subtitle, Visual | Source, "Version <version>", no "Save to Library", and on the left "Ask about this report" with its line and a composer; the menu is a rail; no conversation is created.
7. Sending the first message there lands in a new conversation at `/conversations/<id>?report=<report id>` with the report on the right and the Assistant answering about it.
8. When the Assistant changes the report in that conversation, the panel shows the next version without a reload and the Library row shows it with the row first.
9. An unknown id, and a report that is not saved, show the not-found state.
10. The empty, no-result, loading and error states of the Library page read and behave as before.

## Constraints

- Reuse the Library table, the conversation column, the artifact panel, the report panel and the suggestions part; no second report viewer and no second table.
- Vocabulary of AGENTS.md rule 9: Library, Assistant, Conversation; never "chat", "commit", "mapping", "import", "sync".
- The Library list is read from `GET /library` (kind `report`, counts `reports`) as the service shapes it; the web does not merge two reads. The version of a Library item is a number for an analysis and the dotted text for a report; the table prints each as given.
- The copy "Ask about this report" and its line follow the analysis's by analogy, since no board draws them: inferred, pending row 294.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- A Status column (pending row 286), comments, Publish, Export PDF.
- Deleting or renaming a report from the Library.
- Telling the person that the analysis has a newer version.
- The "Used in" control (ticket 02).
- Changing the earlier `/reports` pages.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass (the Library tests that pinned "Reports" disabled are changed and listed in the report).
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
