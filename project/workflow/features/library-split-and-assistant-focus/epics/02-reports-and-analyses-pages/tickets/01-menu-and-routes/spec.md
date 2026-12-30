# Ticket 01 · Menu items and routes for Analyses and Reports

Feature: `library-split-and-assistant-focus` · Epic: `02-reports-and-analyses-pages` · Size: M · Depends on: none

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/library-split-and-assistant-focus/brief.md`
- `.agents/skills/ui/SKILL.md`
- `AGENTS.md` rules 2, 9, 10, 13, 20
- `apps/web/src/shell/entries.ts` (`entries`, `menu`, `pageTitles`)
- `apps/web/src/shell/router.tsx` (library routes l.29, 53-54; /analyses and /reports routes l.24-25, 58-73)
- `apps/web/src/shell/router.test.ts`, `apps/web/src/shell/AppSidebar.test.tsx`
- `docs/design/modules/00-shell/brief.md` (menu S17, after 01-design/02-docs)

## Requirement

The menu reads New conversation, Search (no destination, drawn disabled as today), Playbooks, Reports, Analyses, Tasks; foot Data, Admin. The entry `library` and its routes `/library`, `/library/:analysisId`, `/library/reports/:reportId` are removed with no redirect. `/analyses` and `/reports` lead to the new list pages (02, 03 fill them; this ticket may route them to the Library's existing tables split by kind so the app stays usable). `/analyses/:id` opens a saved page analysis on its own (what `/library/:analysisId` showed) and `/reports/:id` a page report (what `/library/reports/:reportId` showed); an id of a block analysis or an earlier-design report keeps the earlier page on the same address and its sub-routes (`/editor`, `/runs`, `/history`, `/publish`, `/document`) stay as they are. The landings of the earlier design on `/analyses` and `/reports` (`AnalysesLanding`, `ReportsLanding`) are no longer routed; remove them with whatever only they use, after checking every consumer (rule 2). The menu marks Analyses current on `/analyses…` and Reports on `/reports…`.

## Acceptance

1. The menu shows the six items in order; Search is disabled; Analyses and Reports navigate to /analyses and /reports and are marked current there.
2. /library, /library/<id> and /library/reports/<id> show the product's not-found page.
3. Opening a saved page analysis at /analyses/<id> and a page report at /reports/<id> shows the item as /library/... did.

## Constraints

- Every link, route and page kind is built from `entries` (keep that single table).
- Vocabulary (AGENTS.md rule 9): Assistant, Conversation, Organization; never chat, mapping, import, sync. The word Library never appears in what a person or the Assistant reads.
- The Assistant's page awareness (`shellClientTools.ts`, `currentPage`) names the new pages Analyses and Reports.
- Work in `/home/andres/Helios/titration/.claude/worktrees/library-split-and-assistant-focus` on `feat/library-split-and-assistant-focus`. Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The content of the two list pages beyond moving the existing tables (02, 03).
- Retiring block analyses (#486).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; tests that contradict the change are changed or deleted (AGENTS.md rule 20).
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green (and `@helios/ui` when touched).
- No dead code, no commented-out code, no TODOs, no comment that repeats the code. No test of colours, borders or CSS classes.
- Nothing committed; the report lists the files touched.
