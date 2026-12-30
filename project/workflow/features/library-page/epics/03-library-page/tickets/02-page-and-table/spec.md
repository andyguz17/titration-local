# Ticket 02 · The page and its table

Feature: `library-page` · Epic: `03-library-page` · Size: M · Depends on: `02-library-list/01-list-library`, `03-library-page/01-name-cell`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 20)
- `.agents/skills/ui/SKILL.md`, `apps/web/README.md`, ADR 0013, 0015
- `/home/andres/Helios/titration/.claude/workflow/features/library-page/brief.md` (decisions 4, 6, 7, 8, 9 and the copy list)
- `docs/design/mockups/conversation-first/project/Library.dc.html` (as redrawn by epic 01), `docs/design/modules/11-library/brief.md`, `docs/design/modules/00-shell/brief.md` "Patterns fixed here"
- `apps/web/src/shell/entries.ts`, `AppSidebar.tsx`, `router.tsx`, `shellClientTools.ts`, and the tests `shell/router.test.ts`, `shell/AppSidebar.test.tsx` (they assert Library is disabled and `/library` opens nothing: change them)
- `apps/web/src/pages/conversations/` (`ConversationsPage.tsx`, `ConversationsTable.tsx`, `routes.tsx`) and `apps/web/src/stores/conversation-list.ts`: the pattern to follow
- `apps/web/src/services/analyses/index.ts` (where client calls live)

## Requirement

The Library entry of the menu leads to `/library`, a page that lists `GET /library`.

- Menu: Library is enabled, current on `/library` and on any path under it. The Assistant's `navigate` client tool accepts `/library` through `entries`.
- Head: title "Library", sentence "Everything you and your team have saved: analyses and reports.", button "New conversation" (it does what the menu's New conversation does).
- Filters: "All" and "Analyses" with the counts of the answer; "Reports" disabled, no count. Picking Analyses asks `kind=analysis`.
- Table, density `library`, columns Name, Data, Owner, Updated; no Status column; no order control.
  - Name: the name cell of ticket 01; the name links to `/library/<id>`; second line "Analysis · from the playbook <name> · version <n>" or "Analysis · made by the Assistant, no playbook · version <n>".
  - Data: "As of YYYY-MM-DD HH:MM" in the Organization's zone as the artifact panel writes it; a dash when `dataAsOf` is null.
  - Owner: the name.
  - Updated: "Today HH:MM", "Yesterday", or the date, with the formatter the Conversations page uses for its last column.
- The list is read every time the page is entered; an analysis saved a moment ago is the first row.

## Acceptance

1. Picking Library in the menu opens `/library`; the entry is marked current.
2. With saved analyses, each is a row with the five pieces above; the newest update is first.
3. All and Analyses show the service's counts; Reports cannot be pressed.
4. The page has no column named Status and no control reading "Updated, newest first".
5. The name is a link to `/library/<id>`.
6. `shell/router.test.ts` and `shell/AppSidebar.test.tsx` assert the new behaviour.

## Constraints

- Library parts only (`PageHead`, `Segmented`, `Table`, the name cell); no restyling in the app; tokens only.
- Vocabulary of AGENTS.md rule 9.
- Follow the existing structure of the workspace (a `pages/library/` folder and a store like the Conversations ones); do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Search, more rows on scrolling, empty / no result / loading / error (ticket 03): until then the page may show the table only.
- What `/library/<id>` shows (epic 04): the route may be absent until then.
- The old `/analyses` and `/reports` pages.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
