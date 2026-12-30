# Ticket 02 · The Library in two tabs

Feature: `library-analyses-by-playbook` · Epic: `02-two-tabs` · Size: M · Depends on: `02-two-tabs/01-tab-with-count`

## Read first

- `AGENTS.md` (rules 1, 2, 3, 9, 10, 11, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/library-analyses-by-playbook/brief.md` ("Decisions from the briefing" and "Settled by logic" bind this ticket)
- `docs/modules/11-library/library-analyses-by-playbook/brief.md`
- `docs/design/modules/11-library/brief.md`
- `.agents/skills/ui/SKILL.md`, `packages/ui/README.md`
- Board L1, `docs/design/mockups/conversation-first/project/Library-By-Playbook.dc.html`, and the rules `.px-libt`, `.px-group`, `.px-grouprow`, `.px-replink`, `.px-none`, `.px-tabs--lib` of `conversation-first.css`
- `apps/web/src/pages/library/` (page, table, states and their tests), `apps/web/src/stores/library-list.ts`, `apps/web/src/services/analyses/index.ts` (`listLibrary`)
- `apps/web/README.md`, `docs/decisions/0013-*.md`

Where the repo's feature brief and this ticket differ, this ticket carries the later decision of 2026-12-15.

## Requirement

The use case is "list what is saved". The page shows two folder tabs in place of the filter All, Analyses, Reports.

- Head: title "Library", the sentence "Everything you and your team saved. Reports are in their own tab.", the primary button New conversation at the right.
- Tabs Analyses and Reports, each with its icon and its count, joined to the panel that holds the search and the list. All is gone. Entering the Library opens Analyses with an empty search, as today.
- Analyses lists only analyses; Reports lists only reports.
- **Reports is live** and keeps the table the Library shows today for reports: Name with its second line, Data, Owner, Updated. Its own table comes with `library-reports-tab`.
- The search "Search by name, playbook or person" is one for the page: it stays when the tab changes, and both counts follow it.
- Rows are read 50 at a time as the person scrolls, in either tab, as today.

## Acceptance

Observable statements; the validator checks them from the outside.

1. There are exactly two tabs, Analyses and Reports, with their counts; All is nowhere.
2. Analyses shows no report and Reports no analysis.
3. The search stays when the tab changes and both counts follow it.
4. Picking a report opens it; Close comes back to the Library.
5. The head reads as quoted.

## Constraints

- Use the folder tabs of `@helios/ui` (ticket 01).
- The service already answers `kind` and the counts: no contract change here.
- Vocabulary of AGENTS.md rule 9. Copy exactly as quoted here.
- Follow the existing structure of the workspace; no new pattern or dependency without stating it in the report.

## Out of scope

- The columns of Analyses (epic 03), groups and By date (epic 04), the final table of Reports (`library-reports-tab`).

## Definition of done

- Tests for the new rule pass; tests that pinned the old behaviour are changed or removed in this ticket and listed in the report with the reason.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- READMEs that describe what changed stay true. No dead code, no commented-out code, no TODOs.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
