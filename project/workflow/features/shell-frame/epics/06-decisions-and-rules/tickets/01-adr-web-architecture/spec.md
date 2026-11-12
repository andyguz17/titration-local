# Ticket 01 · ADR for the web app architecture

Feature: `shell-frame` · Epic: `06-decisions-and-rules` · Size: S · Depends on: `04-palette/03-shortcuts-mode-and-sequences`, `05-http-and-proxy/02-assistant-proxy`

## Read first

- `docs/modules/00-shell/shell-frame/brief.md` (Scope: "An ADR that fixes the layers, the router and the state library for `apps/web`")
- `/home/andres/Helios/titration/.claude/workflow/features/shell-frame/brief.md` (decisions 1 to 9) and `/home/andres/Helios/titration/.claude/workflow/features/shell-frame/council/2026-10-20-router.md` (Verdict, Dissent, Reopen if)
- `docs/decisions/0000-template.md`, `docs/decisions/README.md` (index format), `docs/decisions/0012-helios-ui-component-library.md` (tone and length of a recent ADR)
- `AGENTS.md` (rules 3, 8, 13)
- `apps/web/src/` as built: `shell/entries.ts`, `shell/href.ts`, `shell/shortcuts.ts`, `shell/platform.ts`, `stores/`, `services/http/`, `vite.config.ts`

## Requirement

`docs/decisions/0013-web-app-architecture.md` follows the template and records, as accepted on 2026-10-20, the architecture of `apps/web`: the layers (`pages/` one folder per menu entry exporting its routes; `shell/` the frame, router, entries table, palette and key handling; `stores/` zustand, one per domain, persisted under `titration.<domain>` where stated; `services/<resource>/` one function per backend operation; `services/http/` the single fetch wrapper) and their three rules (pages never call HTTP, services never import React, only the shell imports `react-router`), enforced by tests; the router: react-router 7 data mode, clean paths, one typed entries array as the single source for routes, sidebar, palette and `href()`, retired paths keep redirects, typed search state deferred with the reopen condition from the council (Assistant-written search parameters that must survive navigation, or a host without `index.html` fallback) and the alternatives considered (hash routing, TanStack Router) with why they lost; the fixed route paths; zustand as the state library; the HTTP client (interceptor chain, `x-correlation-id`, the normalized error shape, no retry policy) and why not axios, ky or RxJS; the `/api/assistant` relative base with the dev proxy reading `services__assistant__http__0` and a reverse proxy in production, with the rejected alternatives (`VITE_` URL in the bundle, `envPrefix`); the shortcuts policy (one global handler in `shell/shortcuts.ts`, the full drawn list in shortcuts mode, bind what works, later features add their bindings there); platform key caps (Ctrl on Windows and Linux, ⌘ on macOS, from `shell/platform.ts`). Consequences name what every later page must do and the test that fails when it does not. `docs/decisions/README.md` gets the row for 0013 in the index's format.

## Acceptance

1. Given `docs/decisions/0013-web-app-architecture.md`, when read, then it has the template's sections, status Accepted, date 2026-10-20, and the words: `pages/`, `shell/`, `stores/`, `services/http/`, `react-router`, `createBrowserRouter`, `entries`, `href`, `zustand`, `fetch`, `x-correlation-id`, `/api/assistant`, `services__assistant__http__0`, `TanStack`, `hash`, `shortcuts.ts`, `platform.ts`, `Ctrl`, `⌘`.
2. Given the ADR, when read, then it lists the twelve route paths and states the reopen condition for the router.
3. Given `docs/decisions/README.md`, when read, then it has a row for `0013` linking the file, in the same format as the row for `0012`.
4. Given the repository, when `grep -rn "0013" docs/decisions/README.md` runs, then at least one line matches.

## Constraints

- English, template sections, no new section names (rule 3: architecture lives in `docs/decisions/`).
- Describe what is built, not what might be built; every file name mentioned must exist in `apps/web/src`.
- Do not duplicate the brief's screen decisions (those live in `docs/modules/00-shell/shell-frame/brief.md`); link instead.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Changing any code; the app README (ticket 02); the ui skill (ticket 03).

## Definition of done

- `pnpm check` at the root is green (documentation only; nothing else changes).
- No TODOs, no placeholders, no "TBD".
- Nothing committed; the report lists the files touched.
