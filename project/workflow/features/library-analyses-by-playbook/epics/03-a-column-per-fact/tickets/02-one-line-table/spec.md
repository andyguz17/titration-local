# Ticket 02 · One line per analysis, a column per fact

Feature: `library-analyses-by-playbook` · Epic: `03-a-column-per-fact` · Size: M · Depends on: `03-a-column-per-fact/01-report-count`, `02-two-tabs/02-page-in-two-tabs`

## Read first

- `AGENTS.md` (rules 1, 2, 3, 9, 10, 11, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/library-analyses-by-playbook/brief.md` ("Decisions from the briefing" and "Settled by logic" bind this ticket)
- `docs/modules/11-library/library-analyses-by-playbook/brief.md`
- `docs/design/modules/11-library/brief.md`
- `.agents/skills/ui/SKILL.md`, `packages/ui/README.md`
- Board L1, `docs/design/mockups/conversation-first/project/Library-By-Playbook.dc.html`, and the rules `.px-libt`, `.px-group`, `.px-grouprow`, `.px-replink`, `.px-none`, `.px-tabs--lib` of `conversation-first.css`
- `apps/web/src/pages/library/` (page, table, states and their tests), `apps/web/src/stores/library-list.ts`, `apps/web/src/services/analyses/index.ts` (`listLibrary`)
- `packages/ui/src/components/table/` (`TableName`, density `library`), `packages/ui/src/components/version-list/used-in.tsx` (`reportsOf`, the plural)
- `apps/web/src/pages/library/formatDataAsOf.ts`, `apps/web/src/pages/conversations/lastMessage.ts` (also used by Conversations)

Where the repo's feature brief and this ticket differ, this ticket carries the later decision of 2026-12-15.

## Requirement

The table of the tab Analyses has six columns, each row on one line:

| Column | Shows |
|---|---|
| Analysis | The icon of an analysis and its name, a link that opens it on its latest version |
| Version | "Version 6" |
| Reports | The icon of a report and "1 report" or "2 reports", a link with the hint "See it in Reports"; or "None", muted, not a link |
| Data as of | "2026-12-11 04:12", without "As of"; "–" when there is none |
| Owner | The owner's name |
| Updated | "Today 09:14", "Yesterday", "Dec 9", or "Dec 9, 2025" for another year |

- The link of a count opens the tab Reports with the search emptied, so every report is in view.
- The second line under the name and any status are gone from this tab. A long name is cut with an ellipsis and whole in its tooltip.
- The tab Reports keeps its table; its Updated column uses the same form of date.

## Acceptance

Observable statements; the validator checks them from the outside.

1. The six columns, in that order, each row on one line.
2. The count reads "1 report", "2 reports" or "None"; only the first two are links.
3. The link of a count opens the tab Reports with an empty search.
4. Picking a name opens the analysis on its latest version.
5. The matched text of a search is still marked in the name.

## Constraints

- The dates of the Conversations page do not change.
- What `@helios/ui` cannot draw is fixed in `packages/ui`, not beside it.
- Vocabulary of AGENTS.md rule 9. Copy exactly as quoted here.
- Follow the existing structure of the workspace; no new pattern or dependency without stating it in the report.

## Out of scope

- Groups, the control By playbook and By date (epic 04).
- Showing only the reports of that analysis (`library-reports-tab`).

## Definition of done

- Tests for the new rule pass; tests that pinned the old behaviour are changed or removed in this ticket and listed in the report with the reason.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- `pnpm --filter @helios/ui check`, `test`, `build` and `fidelity -- --all` are green.
- READMEs that describe what changed stay true. No dead code, no commented-out code, no TODOs.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
