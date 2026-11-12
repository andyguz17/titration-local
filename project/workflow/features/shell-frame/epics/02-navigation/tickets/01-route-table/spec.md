# Ticket 01 · Route table

Feature: `shell-frame` · Epic: `02-navigation` · Size: M · Depends on: `01-app-foundation/03-theme-store`

## Read first

- `docs/modules/00-shell/shell-frame/brief.md` (Scope: router and route table; Contracts: "One route table is the single source")
- `/home/andres/Helios/titration/.claude/workflow/features/shell-frame/council/2026-10-20-router.md` (Verdict: react-router 7 data mode, clean paths, typed `href()`, shell-only import boundary)
- `/home/andres/Helios/titration/.claude/workflow/features/shell-frame/brief.md` (decisions 1, 8, 9)
- `docs/design/05-pending.md` row 48 (groups and entries, order)
- `AGENTS.md` (rules 3, 9, 11, 13)
- `apps/mvp/src/app/App.tsx` and `apps/mvp/src/shell/Shell.tsx` (the demo's layout route; reference only, do not copy its three path lists)
- `packages/ui/src/index.ts` (`SidebarProvider`, `SidebarInset`, `PageHead`)

## Requirement

`apps/web/src/shell/` owns the router. A typed entries array `entries` (file `shell/entries.ts`) is the single source for the menu: each entry has `id`, `path`, `label`, `group` (`work` | `data` | `explore` | `manage`), `icon` (a library icon component) and `head` (the page head title). The order of the array is the menu order of pending row 48. The paths are fixed: `/` (home), `/analyses`, `/reports`, `/cds-hooks`, `/tasks`, `/data/sources`, `/data/transforms`, `/data/monitoring`, `/explore/view-definitions`, `/explore/sql-queries`, `/explore/sql-views`, `/admin`. A typed `href(id)` builder (file `shell/href.ts`) returns the path of an entry; it is the only way the app builds an internal URL.

The router (file `shell/router.tsx`) is react-router 7 in data mode (`createBrowserRouter`, `RouterProvider`); `main.tsx` renders the provider. One parent layout route renders the Shell frame (`shell/Shell.tsx`: `SidebarProvider`, an empty `Sidebar` slot for ticket 04, `SidebarInset` with a `main` holding the `Outlet`); one child route per entry whose element comes from `pages/<id>/routes.tsx` (ticket 02 writes the pages; this ticket creates the twelve folders with a placeholder-free route exporting a `PageHead` titled with the entry's `head`). The root path is Home. Any other path renders the frame with an empty `main` and no current entry (pending row 61). A shell link component `shell/AppLink.tsx` wraps react-router's `Link` and takes an entry id, never a string path.

Two tests enforce the contract: (a) every `href(id)` resolves through `matchRoutes` to the route of that same entry; (b) no file under `apps/web/src` outside `src/shell/` imports from `react-router` (read the files with Node's `fs`, fail with the offending path).

## Acceptance

1. Given the dev server, when the person opens `/`, then the centre shows the page head "Home" placeholder from this ticket (replaced by the greeting in ticket 02) inside the frame.
2. Given the dev server, when the person opens `/data/sources`, `/explore/sql-views` and `/admin`, then the centre shows the page heads "Sources", "FHIR SQL views" and "Admin".
3. Given the dev server, when the person opens `/nowhere`, then the frame renders and `main` has no heading.
4. Given `pnpm --filter @titration/web test`, when it runs, then the two contract tests pass.
5. Given a file under `apps/web/src/pages/` that imports from `react-router`, when the tests run, then test (b) fails naming that file (verified by the implementer, not left in place).
6. Given `apps/web/package.json`, when it is read, then it depends on `react-router` at the 7.x version `apps/mvp` uses for `react-router-dom`.

## Constraints

- Install `react-router` (the single package of version 7), not `react-router-dom`.
- `entries` carries labels exactly as pending row 48 writes them; never "Mappings" (rule 9, row 55).
- Groups render in the order Work, Data, Explore, Manage; the array order is the order.
- Pages export their routes from `pages/<id>/routes.tsx`; the shell composes them. Pages never import `react-router`; they use `AppLink` and `href` from the shell.
- No loaders, no actions: data flows page → store → service (brief, Contracts).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The visible sidebar, topbar and palette (later tickets); search parameter schemas (council: deferred); redirects (no retired path exists yet).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check`, `test` and `build` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched (including `pnpm-lock.yaml`).
