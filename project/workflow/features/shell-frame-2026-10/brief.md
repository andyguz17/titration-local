# Shell frame

Slug: `shell-frame` · Created: 2026-10-20 · Branch: `feat/shell-frame` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/shell-frame`

## Request

The feature brief `docs/modules/00-shell/shell-frame/brief.md` (module `00-shell`, roadmap SH-1, SH-2, SH-11, phase 1.1), verbatim outcome: "The web application becomes the Shell of Titration: a person opens it, sees the sidebar with the four decided groups, moves between every module and only the centre changes, collapses the sidebar to a rail, switches light and dark, opens the ⌘K palette to jump anywhere or hand a question to the Assistant, and finds their access, shortcuts, sign out and the version in the user menu. Underneath, the application is built the way every later page will be: the shared component library and the Helios theme draw everything, a router whose parent layout is the Shell, and separate layers (pages, stores, services, one HTTP client with interceptors) so that a page composes library parts and reads stores, a store calls a service, and only the service layer changes when an endpoint changes. Tests run, and the repo rules say all of this."

## Understanding

When this is done, opening the web application shows the real Titration frame instead of a placeholder: the sidebar with Work, Data, Explore and Manage, a landing page per menu entry, the topbar with the Ask field, the theme toggle and the avatar, the ⌘K palette with its Ask row and shortcuts mode, and the flat user menu. Nothing inside the modules exists yet; every landing shows only its page head. Underneath, the app has the structure every later feature will follow, a test runner, one HTTP client that is only exercised by tests, and the written decisions (ADR, app README, ui skill) that make that structure a rule.

## Scope

In:
- `apps/web` draws from `@helios/ui` with the Helios theme copy and the design fonts; no hex colour in the app.
- Light and dark from the topbar toggle; first visit follows the system; the choice survives a reload.
- react-router 7 in data mode with clean paths; the Shell is the parent layout; one child route per menu entry; root lands on Home; unknown path shows the frame with an empty centre and no entry marked.
- One typed route table in the shell is the single source for routes, sidebar, palette commands and a typed `href()` builder; pages never import the router directly; a test enforces both.
- Sidebar groups and entries exactly as pending row 48, labels styled as labels, current entry marked, rail at 76 px, sidebar at 295 px, state kept across reloads.
- Twelve landings with the module's page head; Home greets by time of day with the configured first name.
- Organization name, user, access lines and version from one app configuration file and the package version.
- Topbar with "Ask or search" and the platform key cap (Ctrl on Windows and Linux, ⌘ on macOS), theme toggle and avatar.
- The palette: Commands (one per entry, Toggle theme, Keyboard shortcuts), Items (registry, hidden while empty), always-last "Ask the assistant: <text>" row whose handover is stored; filtering, Enter acts and closes, Escape closes and returns focus.
- Shortcuts mode on `?` outside inputs and from the user menu, the full drawn list with platform key caps; ⌘K, ?, Escape and G H / G A / G R respond today.
- User menu: name and email, "Your access" lines, Keyboard shortcuts, Sign out present and disabled, "Titration v<version> · Helios FHIR Server" last.
- Layers under `apps/web/src`: `pages/`, `shell/`, `stores/` (zustand), `services/<resource>/`, `services/http/` (one fetch wrapper with interceptors, correlation id, normalized error); documented in the app README.
- Vitest with testing-library in `apps/web`; a `test` script covered by `pnpm test`.
- Vite dev proxy `/api/assistant` to the Aspire-injected service URL (default `http://localhost:3000`); `aspire run` still starts the app.
- ADR fixing layers, router, state library, HTTP client, proxy, shortcuts policy and key caps; the ui skill gains consumer setup, composition rule and a check against hand-rolled markup.

Out:
- The Assistant dock and anything inside it (`assistant-panel`); real requests to a service (`assistant-connection`).
- Module bodies (each module's features); sections hidden by role (`viewer-shell`); organization switching; notifications; search page; `task:` prefix (Tasks).
- Authentication (Admin): no sign-in, Sign out stays disabled.
- Shared lint configuration across the repo (listed as next in the root README).
- The drawn not-found page, the drawn disabled Sign out and the `Kbd` Ctrl variant: raised as pending rows, not invented.
- Scoping the Caddy fallback so a missing `/assets/*` chunk does not answer `index.html`: an infrastructure fact for the day `apps/web` is deployed, noted in the council file.

## Decisions from the briefing

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | Which router and which URL strategy | react-router 7 in data mode, clean paths; one typed entries array in `shell/` feeds routes, sidebar, palette and a typed `href()`; pages link only through the shell; retired paths keep redirects; typed search state deferred | Council verdict (`council/2026-10-20-router.md`): clean paths are the only irreversible part and cost nothing (Caddy fallback exists); TanStack pays off only once Assistant-written filters exist |
| 2 | HTTP client base | Own thin wrapper over `fetch` with an interceptor chain | Native in Node 26 and browsers; no dependency; error shape fully ours; axios solves a 2016 problem, RxJS is not an HTTP client |
| 3 | How the Aspire-injected service URL reaches the browser | Relative base `/api/assistant`; Vite dev proxy reads `services__assistant__http__0` (default `http://localhost:3000`); Caddy proxies in production | No CORS, no URL in the bundle, one build for every environment |
| 4 | Sign out without authentication | Present and disabled | Menu matches the artboard; nobody clicks something that does not respond; Admin enables it. All sessions equal admin until roles exist |
| 5 | Phase 1 shortcut list | Full drawn list; ⌘K, ?, Escape, G H / G A / G R respond; later features activate theirs (Assistant: ⌘J, ⌘I, /, @; Analysis: ⌘Enter, ], ⌘Y, ⌘S) | The list is product documentation and matches the artboard; everything that works is bound |
| 6 | Platform key caps | Ctrl on Windows and Linux, ⌘ on macOS, in the field, the palette and the shortcuts list; the listener matches | People see the key they have; pending row asks the design system for the Ctrl variant |
| 7 | Home landing head | "Good morning / afternoon / evening, <first name>" by local hour (before 12, before 18, after) | What the artboard draws; the bands go to the landings pending row for Home to confirm |
| 8 | Unknown path (fixed by the analyst) | Frame with an empty centre, no entry marked | Provisional until the not-found state is drawn (pending row) |
| 9 | Route paths (fixed by the analyst) | `/`, `/analyses`, `/reports`, `/cds-hooks`, `/tasks`, `/data/sources`, `/data/transforms`, `/data/monitoring`, `/explore/view-definitions`, `/explore/sql-queries`, `/explore/sql-views`, `/admin` | The URL is the shared contract; fixed once, here, so the ADR and the tests carry it |

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `apps/web` | The whole feature: consumer setup, router, shell, pages, stores, services, tests, README | `docs/modules/00-shell/shell-frame/brief.md`, `docs/design/modules/00-shell/brief.md`, `.agents/skills/ui/SKILL.md`, `packages/ui/README.md`, `packages/ui/src/screens/shell-shell-dark-rail.screen.tsx`, `apps/mvp/src/app/App.tsx`, `apps/mvp/src/shell/Shell.tsx` |
| `apps/web/vite.config.ts` | Dev proxy for `/api/assistant` | `apphost/apphost.cs`, `.agents/skills/aspire-apphost/SKILL.md` |
| `docs/decisions/` | ADR 0013 for the `apps/web` architecture; README index row | `docs/decisions/0000-template.md`, `docs/decisions/0012-helios-ui-component-library.md`, `/home/andres/Helios/titration/.claude/workflow/features/shell-frame/council/2026-10-20-router.md` |
| `.agents/skills/ui/SKILL.md` | Consumer setup, composition rule, hand-rolled markup check | `packages/ui/README.md`, ADR 0012 |
| `docs/design/05-pending.md` | Rows 61, 62, 63 | the file's header and last row |
| `docs/modules/00-shell/` | Brief status `planned (feat/shell-frame)` and the README row | none |

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-app-foundation` | The app draws from the library with the Helios theme and fonts, the theme follows the system and is remembered, `pnpm test` covers `apps/web` | 3 |
| `02-navigation` | Sidebar with the four groups, a landing per entry, URLs that reload to the same page, the rail remembered | 5 |
| `03-topbar-and-menu` | Ask field with the platform key cap, theme toggle switching the whole frame, flat user menu ending with the version | 2 |
| `04-palette` | Ctrl/⌘K palette: commands, items, the always-last Ask row, shortcuts mode on `?`, G sequences | 3 |
| `05-http-and-proxy` | One HTTP client with interceptors, correlation id and normalized errors (tests); `/api/assistant` reaches the service through Vite | 2 |
| `06-decisions-and-rules` | ADR 0013, the app README describing the layers, the ui skill with consumer setup and composition rule | 3 |

## Design gaps recorded

Rows 61, 62 and 63 of `docs/design/05-pending.md`, committed on `feat/shell-frame` as the branch's first commit:
- 61: the not-found state under the Shell is not drawn; provisional behaviour is the frame with an empty centre.
- 62: module landings show the page head only until the module's features land; Home's greeting bands (before 12, before 18, after); Sign out disabled until Admin.
- 63: platform key caps: artboards draw ⌘; Windows and Linux show Ctrl; the design system needs the `Kbd` variant.

## Open questions

None. The briefing does not end with open questions.
