# Ticket 01 · The entries of the new menu and the routes that stay

Feature: `shell-frame` · Epic: `02-menu` · Size: M · Depends on: none

## Read first

- `docs/modules/00-shell/shell-frame/brief.md` ("Scope", "Contracts and data")
- `/home/andres/Helios/titration/.claude/workflow/features/shell-frame/brief.md` ("Decisions from the briefing" 1, 2, 5)
- `AGENTS.md` (rules 1, 2, 3, 4, 9, 10, 13, 18, 20)
- `.agents/skills/ui/SKILL.md` ("Composition"), `.agents/skills/backend/SKILL.md` ("Before changing anything")
- `docs/decisions/0013-web-app-architecture.md` (the entries table as single source, the route table, `boundary.test.ts`)
- `docs/design/modules/00-shell/brief.md` (Decision log, v2)
- `apps/web/src/shell/entries.ts`, `router.tsx`, `href.ts`, `AppLink.tsx`, `currentPage.ts`, `pageKind.ts`, `shortcuts.ts`, `shortcut-list.ts`, `shellClientTools.ts` and their tests; `apps/web/README.md`

## Requirement

The table of entries, still the single source for routes, menu, links and page kinds, describes the conversation-first menu:

- Menu entries, in order: New conversation, Search, Library, Playbooks, Tasks; at the foot: Data, Admin.
- New conversation, Search, Library and Playbooks are entries without a destination: they have no route, no page kind, no go-to key and do not appear in the palette. They exist so the menu can paint them disabled.
- Tasks keeps its routes. Data leads to `/data/sources` and owns every path under `/data/` (Sources, Transforms, Monitoring). Admin keeps leading to `/admin/credentials`.
- Home, Analyses, Reports, CDS Hooks, Transforms, Monitoring, View definitions, SQL queries and SQL views are no longer menu entries, but every route they have today keeps working unchanged, as do the links between pages (`AppLink`, `href`), their page kinds for the Assistant, the Shell's client tools, the palette and the existing shortcuts. `/` still opens Home.
- The four groups Work, Data, Explore, Manage are gone.

ADR 0013 is amended in place with a dated note: the entries and route table of the conversation-first menu, entries without a destination, pages that keep a route without a menu entry, and the fact that the palette and its shortcuts stay until Conversation retires them. `apps/web/README.md` describes the same.

## Acceptance

1. `/`, `/analyses`, `/reports`, `/cds-hooks`, `/tasks`, `/data/sources`, `/data/transforms`, `/data/monitoring`, `/explore/view-definitions`, `/explore/sql-queries`, `/explore/sql-views` and `/admin/credentials` each open the page they open today; `/admin` still lands on `/admin/credentials`.
2. `/library`, `/playbooks` and `/search` open no page (the same result as any unknown address).
3. On `/data/sources`, `/data/transforms` and `/data/monitoring` the current entry is Data; on `/analyses`, `/reports`, `/cds-hooks`, `/explore/...` and `/` no menu entry is current.
4. `docs/decisions/0013-web-app-architecture.md` names New conversation, Search, Library and Playbooks and carries a note dated 2026-11-20.
5. `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` exit 0.

## Constraints

- Rule 2: list in the report every caller and test of the entries table that was checked. About 58 `entry="…"` usages across pages must keep working without edits to their meaning.
- Rule 20: tests that assert the four groups or the twelve menu entries are changed or removed in this ticket; no compatibility path is kept for the old menu.
- Only `shell/` imports react-router (`boundary.test.ts` stays green).
- No service change: no new Assistant page kind (the Assistant refuses unknown kinds).
- Labels exactly: "New conversation", "Search", "Library", "Playbooks", "Tasks", "Data", "Admin".
- Another session may be editing `apps/web/src/shell` (rule 18): do not revert changes you did not make.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Rendering the menu (ticket 02). Removing any page, the dock, the palette or a shortcut. Routes for Library, Playbooks, Search or a conversation.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
