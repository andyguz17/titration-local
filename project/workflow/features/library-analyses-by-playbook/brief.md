# The Library: two tabs, and the analyses by playbook

Slug: `library-analyses-by-playbook` · Created: 2026-12-15 · Branch: `feat/library-analyses-by-playbook` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/library-analyses-by-playbook`

## Request

`/analyze library-analyses-by-playbook`: the feature brief `docs/modules/11-library/library-analyses-by-playbook/brief.md`.

## Understanding

The Library is one list today, analyses and reports mixed. It becomes two tabs, Analyses and Reports, each with its count. Analyses is a table with a column per fact, grouped under the playbook each analysis started from; a group folds, and each row says how many reports were made from it. By date gives the same table as one list.

## Scope

In:
- Two folder tabs with counts; the filter All, Analyses, Reports goes
- The table of Analyses: Analysis, Version, Reports, Data as of, Owner, Updated
- Groups by playbook that fold, No playbook last; By playbook and By date
- The count of reports as a link to the tab Reports
- The states of each tab, drawn and built

Out:
- The final table of Reports, and showing only the reports of one analysis: `library-reports-tab`
- Renaming, deleting or a menu on a row: pending rows 213, 236, 334
- Create report from a row: not drawn
- The folder tab itself: `playbook-studio-tabs`

## Decisions from the briefing

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | What the tab Reports shows until `library-reports-tab` | It works, with the table of today; "1 report" opens it with every report in view | Nobody loses the way to their reports |
| 2 | What By date shows | The same six columns in one list, newest update first, nothing about the playbook | Owner's choice between two drawings: the cleaner table |
| 3 | The structure | Four epics, ten tickets | Agreed 2026-12-15 |

## Settled by logic

1. Groups come by their newest update; No playbook is always last (as L1 draws them).
2. On entering: Analyses, By playbook, every group open, empty search. Folds are forgotten on leaving.
3. A search hides groups with no match; tabs and headings count what it found.
4. The count is every report of the analysis, the number of "Used in N reports"; "1 report", "2 reports", "None".
5. A group is the playbook's stored name, all its versions together; an uninstalled playbook keeps its group.
6. The playbook's name in a heading is not a link.
7. Data as of has no "As of"; Updated is Today, Yesterday, "Dec 9", or "Dec 9, 2025" for another year.
8. Each tab has its states. Reports empty: "No reports yet". No match names the tab ("No analysis matches this search"), since the other tab may have matches.
9. No rename or delete from a row.
10. The Assistant lists the Library in the order of today and also gets the count of reports.
11. The folder tab is the component of `playbook-studio-tabs`; this feature adds the count.
12. The search is one for both tabs; the link of a count empties it so the report is in view.

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `docs/design/mockups/conversation-first/` | Boards | `.agents/skills/mockup-artboards/SKILL.md` |
| `packages/ui` | Count in the folder tab, heading row of a group | `.agents/skills/ui/SKILL.md`, `packages/ui/README.md` |
| `apps/web/src/pages/library`, `apps/web/src/stores/library-list.ts` | The page | `docs/design/modules/11-library/brief.md`, `apps/web/README.md` |
| `services/titration` (`ListLibrary`) | Count of reports, order by playbook, groups | `.agents/skills/backend/SKILL.md`, `services/titration/README.md` |
| `services/mcp` (`titration_list_library`) | Passes the count | `services/mcp/README.md` |

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-boards-and-brief` | The boards and briefs say what was decided | 2 |
| `02-two-tabs` | Analyses and Reports as two tabs with counts | 3 |
| `03-a-column-per-fact` | One line per analysis, a column per fact, the count of reports | 2 |
| `04-by-playbook` | Groups that fold, By playbook and By date | 3 |

## Design gaps recorded

Rows 347 and 348 of `docs/design/05-pending.md` (342 to 346 are taken by two open branches), in the first commit of `feat/library-analyses-by-playbook`.

## Open questions

None.

## Notes for the run

- **The folder tabs come from `playbook-studio-tabs`**, ticket `02-tabs/01-folder-tabs`, in progress on 2026-12-15. Before `02-two-tabs/01-tab-with-count`: if they are on `origin/main`, merge it; if not and that ticket is committed, `git cherry-pick` that one commit from `feat/playbook-studio-tabs` (the same change merges clean later); if it is not committed yet, do epics 01 and 03-ticket 01 and 04-tickets 01 and 02 first. Never build a second component.
- `lib.py` in this folder makes and removes the test data of every validation through the public routes. It was written with the feature and has not run against a stack: run `lib.py probe new`, `lib.py probe get "/library?q={N}"` and `lib.py probe clean` once before launching validators, and fix it there if a route moved.
- Load the sample data before the validators: the calculations of the test analyses read patients from HFS.
- The canvas publish of the boards is done by the orchestrator after epic 01 is committed.
- `ui-two-tone-surfaces` (PR #592, draft) changes the greys the tabs sit on; whichever merges second checks L1 again.
- On shipping, `library-reports-tab` becomes Ready in `ROADMAP.md`: its other need, `report-from-one-analysis`, is shipped.
