# Ticket 03 · By playbook and By date

Feature: `library-analyses-by-playbook` · Epic: `04-by-playbook` · Size: M · Depends on: `04-by-playbook/01-groups-in-the-service`, `04-by-playbook/02-group-heading-row`, `03-a-column-per-fact/02-one-line-table`, `02-two-tabs/03-states-per-tab`

## Read first

- `AGENTS.md` (rules 1, 2, 3, 9, 10, 11, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/library-analyses-by-playbook/brief.md` ("Decisions from the briefing" and "Settled by logic" bind this ticket)
- `docs/modules/11-library/library-analyses-by-playbook/brief.md`
- `docs/design/modules/11-library/brief.md`
- `.agents/skills/ui/SKILL.md`, `packages/ui/README.md`
- Board L1, `docs/design/mockups/conversation-first/project/Library-By-Playbook.dc.html`, and the rules `.px-libt`, `.px-group`, `.px-grouprow`, `.px-replink`, `.px-none`, `.px-tabs--lib` of `conversation-first.css`
- Boards `Library-By-Date` and `Library-Folded` in `docs/design/mockups/conversation-first/project/`
- `apps/web/src/pages/library/` (page, table, states and their tests), `apps/web/src/stores/library-list.ts`, `apps/web/src/services/analyses/index.ts` (`listLibrary`)

Where the repo's feature brief and this ticket differ, this ticket carries the later decision of 2026-12-15.

## Requirement

The tab Analyses shows the analyses under the playbook they started from.

- One line above the table: the control By playbook and By date at the left, the search beside it. By playbook is chosen each time the Library is entered; the choice stays when the tab changes. The tab Reports has no such control.
- **By playbook**: one heading per group with the icon of a playbook, its name and "Playbook · 3 analyses" ("Playbook · 1 analysis"); last, with a star icon, "No playbook" and "Made by the Assistant · 2 analyses". The name is plain text, not a link. Order as the service gives it.
- **Folding**: every group is open on entering. Folding hides its rows and keeps its heading and its count. What was folded is kept while the person stays in the Library, changes tab or view, and is forgotten on leaving.
- **By date**: the same six columns in one list, newest update first, no headings and nothing about the playbook.
- **Search**: only groups with a match show, and their headings count the matches. A folded group stays folded.
- Rows are still read 50 at a time. A heading never shows before its group is reached, and its count is that of the whole group. With folded groups the list goes on reading until it fills the view or ends.

## Acceptance

Observable statements; the validator checks them from the outside.

1. By playbook is chosen on entering, with the groups, texts and order described.
2. A group folds and unfolds; the others do not move out of order.
3. By date shows one list with no headings and the same six columns.
4. A search shows only groups with a match and counts the matches.
5. Past 50 analyses every one is reached by scrolling, also with a group folded.
6. An analysis just saved from a playbook is in that playbook's group.

## Constraints

- Compare with L1, `Library-By-Date` and `Library-Folded` in light and dark before reporting.
- The order and the counts come from the service; the page does not regroup.
- Vocabulary of AGENTS.md rule 9. Copy exactly as quoted here.
- Follow the existing structure of the workspace; no new pattern or dependency without stating it in the report.

## Out of scope

- Remembering folds or the view between visits.
- A row's menu, rename, delete, Create report from a row.
- The final table of Reports.

## Definition of done

- Tests for the new rule pass; tests that pinned the old behaviour are changed or removed in this ticket and listed in the report with the reason.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- READMEs that describe what changed stay true. No dead code, no commented-out code, no TODOs.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
