# Ticket 02 · The "Used in" control

Feature: `report-artifact` · Epic: `06-library-and-used-in` · Size: M · Depends on: `05-report-in-conversation/01-row-and-panel`, `02-report-service/05-used-in-query`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/report-artifact/brief.md` (decision 4) and `docs/modules/03-report/report-artifact/brief.md`
- `.agents/skills/ui/SKILL.md`, `apps/web/README.md`, `docs/decisions/0012-helios-ui-component-library.md`
- Design: `docs/design/mockups/conversation-first/project/Artifact-Used-In.dc.html` (closed) and `Artifact-Used-In-Open.dc.html` (open). Until epic 01 lands they are `/home/andres/Helios/titration/.claude/workflow/features/report-artifact/proposal/project/Main.dc.html` and `Used-A-Open.dc.html`. Also `docs/design/modules/02-analysis/brief.md`.
- Code this ticket extends: `apps/web/src/pages/conversation/AnalysisVersionLine.tsx` and `AnalysisVersionView.tsx` (the line under the header and the version list), `AnalysisPanel.tsx`, `packages/ui/src/components/version-list/` (`VersionLine`, `VersionList`: the behaviour of the list on Escape and outside clicks), `apps/web/src/stores/page-version-list.ts` (the shape of a read store), `apps/web/src/services/analyses/index.ts`, `apps/web/src/shell/AppLink.tsx`, `apps/web/src/pages/library/LibraryAnalysisPage.tsx`, the report panel of `05-report-in-conversation/01-row-and-panel`, and the service route `GET /analyses/{id}/used-in` of `02-report-service/05-used-in-query`

## Requirement

On the analysis panel, the line under the header shows, right after the version control and before the note of what the version changed, a control that says "Used in 1 report" or "Used in N reports" when at least one report uses the analysis, and nothing when none does.

- The count and the list come from `GET /analyses/<id>/used-in`: one entry per report, newest report update first. A report counts whether it is saved or a draft.
- The control is a button in the style of the version control (a report icon, the text, a chevron), drawn after the board. It opens a list hanging under it, titled "Used in N reports" (or "Used in 1 report"). The list holds one row per report, always a list, also for one report.
- Each row: the report icon, the report's title as a link, and under it the line `Report · version <reportVersion> · <state> · uses version <N> of this analysis`, where `<state>` is "in the Library" for a saved report and "draft, not saved yet" for a draft and `<N>` is `usesAnalysisVersion`. When `isNewestAnalysisVersion` is false the row also carries the tag "Earlier version" after that line.
- The link opens the report: a saved one at `/library/reports/<reportId>`, a draft in its conversation at `/conversations/<conversationId>?report=<reportId>`. Following it closes the list.
- The list behaves as the version list does: it closes on Escape and on a click outside it, the button is reached with the keyboard and toggles with Enter or Space, the rows and links are reached with Tab, and the button reports whether the list is open.
- Reading and refreshing: the count is read when the analysis opens and again when a report is made in the same conversation (the Assistant's turn that creates a report, or a report's first appearance in the conversation), without a reload; the control appears then if it was absent. While the first read is on its way, and when it fails, the control is absent and nothing else on the line moves; there is no error text for it. When the list is open while the read refreshes, it shows the new rows.
- The control is shown beside a conversation and on the analysis opened from the Library (`/library/<analysisId>`), for the newest version and for an earlier version of the analysis (it is about the analysis, not the version shown).
- No History view is added: the views of the panel stay Visual and Source.

## Acceptance

1. An analysis used by two reports shows "Used in 2 reports" on the line under the header, after "Version N" and before the note of the version.
2. An analysis used by one report shows "Used in 1 report".
3. An analysis no report uses shows no "Used in" control and the line is as it was.
4. Pressing the control opens a list titled "Used in 2 reports" with one row per report, newest report update first, each with the report's title as a link and its second line exactly as written above; the tag "Earlier version" appears only on a report that uses a version other than the analysis's newest.
5. The link of a saved report leads to `/library/reports/<id>`; the link of a draft leads to `/conversations/<conversationId>?report=<id>`; following either shows that report's panel.
6. Escape closes the list; a click outside closes it; Tab reaches the button and Enter opens it.
7. The control is the same beside a conversation and on `/library/<analysisId>`.
8. After the Assistant makes a report from the open analysis in the same conversation, the control appears (or its count rises) without a reload.
9. The views of the panel are Visual and Source only.

## Constraints

- A report that has no text yet is never in the list: the service does not answer it (epic 02, `05-used-in-query`), so the web draws no row without a version.
- One part for the control and its list; reuse the version list's open/close behaviour and the `@helios/ui` parts it is made of. If `VersionLine` has no place for a control after the version button, add one to `@helios/ui` (a slot, documented in its story), not a copy of the line in the web.
- The state wording is the report's own: "in the Library" and "draft, not saved yet" as the subtitle of a report says them.
- Vocabulary of AGENTS.md rule 9: Library, Assistant, Conversation, report, analysis; never "chat", "commit", "mapping", "import", "sync".
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- A History view, or a list of the reports on the Library row.
- Telling the person that the analysis has a newer version or moving a report to it (pending row 235).
- The Library report rows and the report on its own (ticket 01).
- Deleting a report from this list.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green (and the same for `@helios/ui` when it is touched).
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
