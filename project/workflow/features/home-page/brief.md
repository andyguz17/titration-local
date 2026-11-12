# Home page

Slug: `home-page` · Created: 2026-10-20 · Branch: `feat/home-page` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/home-page`

## Request

`/analyze home-page`: the feature brief `docs/modules/01-home/home-page/brief.md`, narrowed in the briefing: the service answers one fixed, disposable sample (the lead's H1) through the interface the page needs; nothing is hard-wired to the sample's values.

## Understanding

A person who opens Titration lands on Home and sees the lead's morning: a greeting, one line about the data with a link to Sources, what needs them with one button per row, the items they touched last and the runs coming up. The page reads everything from a new backend service built in .NET with clean architecture, which for now answers placeholder data that later modules and the external HIE replace without touching the page. While data loads each section shows skeletons; if the service is down each section says so and offers Retry; the dark theme shows the same page.

## Scope

In:
- `services/titration`: .NET 10, CQRS and clean architecture (Domain, Application, Infrastructure, Api projects plus tests), `GET /health`, fixed port 5162, under Aspire, using a new `services/ServiceDefaults`.
- Four queries scoped to the Organization: List attention, List recent items, List upcoming, Describe sources. Each reads through an Application interface implemented by a sample reader in Infrastructure, with a wiring note naming what replaces it.
- The service publishes its OpenAPI document; `apps/web` generates its types from it at build time.
- Web: `/api/titration` proxy, `services/home/` (one function per query), a `home` store, and the Home page: greeting, data line with link to Sources, Needs you, Pick up where you left off, Coming up, buttons that open the owning module's page.
- States: loading skeletons per section, an inline notice with Retry per section (and on the data line) that never blocks the others, dark theme.

Out:
- Every state the fixed sample does not produce: "N more" overflow, amber data line and "Source late" row, "Failed rows in a load", "Task for you" row and task counts, quiet sentence, Start here, a done row disappearing, Needs you count on the sidebar. They land with the feature that first produces their data (pending row 67).
- The Ask icon and every Ask button: `home-assistant-actions`.
- Role and assignment filtering: `home-role-routing`. The web sends no role; the service ignores it.
- Persistence: no database (ADR 0011 stays Proposed). Real data from Tasks, Reports, Analysis and the external HIE.
- The "Schedules" link in Coming up: no page exists (pending row 64).
- Migrating `services/mcp` to `ServiceDefaults`.

## Decisions from the briefing

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | Runtime of `services/titration` | .NET 10, CQRS with clean architecture | The service owns the product's own backend (tasks, reports, analyses, Home). Data (Sources, Transforms) comes from an external HIE service; Explore talks to HFS directly; both reach Titration through adapters in Infrastructure |
| 2 | Contract between service and web | OpenAPI: the service publishes its document at build time, the web generates its TypeScript types from it; nothing generated is committed | One source of truth across two languages; a renamed field breaks the web's typecheck instead of the page. Closes the open question in `docs/decisions/README.md` |
| 3 | Where the sample data lives | In memory in the service, in Infrastructure, behind Application interfaces | Replaced by real data later without touching handlers or the page; no database for four fixed answers |
| 4 | How states are produced from sample data | They are not: one fixed sample (H1); no scenario switches | The data is a disposable placeholder and its shape may change with the real models |
| 5 | States the sample does not produce | Not built in this feature; nothing is coded against the sample's values | Placeholder data must not harden into rules; producing features build their states (pending row 67) |
| 6 | Colours and statuses across the boundary | The service sends meaning, never colours: display texts, a closed `tone` enum (`neutral`, `accent`, `ok`, `warn`, `danger`), `lifecycle` for badges, ISO 8601 times, `target` as Shell entry id plus item id. The web keeps one exhaustive `tone` → component map and treats an unknown value as `neutral` | A new row kind needs no web change; dark theme and design tokens stay in `@helios/ui`; the Assistant reads meaning, not hex. `accent` added because H1 draws "Changes requested" in accent |

## Contract (provisional; later modules may change it)

All endpoints are `GET`, answer `application/json`, camelCase fields, enums as lowercase kebab strings.

| Endpoint | Query handler | Answer |
|---|---|---|
| `/home/attention` | `ListAttention` | `{ items: AttentionItem[] }` |
| `/home/recent` | `ListRecentItems` | `{ items: RecentItem[] }` |
| `/home/upcoming` | `ListUpcoming` | `{ items: UpcomingItem[] }` |
| `/home/sources` | `DescribeSources` | `SourcesSummary` |

- `Target`: `{ entry: string, id: string }`; `entry` is a Shell entry id (`analyses`, `reports`, `sources`, `tasks`, ...).
- `AttentionItem`: `id`, `kindLabel`, `tone`, `title`, `context`, `at` (ISO), `actionLabel`, `target`.
- `RecentItem`: `id`, `title`, `detail`, `at` (ISO), `lifecycle` (`draft`, `validated`, `published`, `hook`, `deprecated`, `in-review`, `approved`, `superseded`, or null), `typeLabel` (shown as a neutral badge when `lifecycle` is null), `byAssistant` (boolean), `target`.
- `UpcomingItem`: `id`, `at` (ISO), `title`, `note`, `tone`, `target`.
- `SourcesSummary`: `lastDataAt` (ISO), `summary` (text, for example "all four sources receiving"), `tone`.

Sample (H1, times relative to the moment the service answers): attention rows "Needs review" (warn, Review, analyses), "Changes requested" (accent, Open comment, reports), "Run failed" (danger, Open run, analyses), "Broken reference" (danger, Fix, reports) with the titles and contexts of `packages/ui/src/screens/home-home-lead.screen.tsx`; recent items Tests Pending at Discharge (published, analyses), Q3 2026 Executive Briefing (in-review, by the Assistant, reports), Physician Benchmarking (draft, analyses), run_01JA7Q… (no lifecycle, type "Run", analyses); upcoming Tests Pending at Discharge "last run ok" (neutral), Minimum Retest Interval "last run failed" (warn), Tests Pending at Discharge "Shadow preview" (neutral), all targeting analyses; sources last data today 04:12, "all four sources receiving", neutral.

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `docs/decisions/` | ADR 0014 for the service, the OpenAPI contract and the tone rule; 0004 lists the third service; README closes the contracts question | `docs/decisions/0000-template.md`, `0004-services-one-folder-each.md`, `0005-cqrs-and-clean-boundaries.md`, `README.md` |
| `services/titration`, `services/ServiceDefaults` | New .NET service and shared Aspire defaults | `.agents/skills/backend/SKILL.md`, `.agents/skills/repo-hygiene/SKILL.md`, `services/mcp/` (the .NET pattern), `services/assistant/src/health/` (health answer shape) |
| `apphost/` | `AddProject("titration", ...)`, web references it | `.agents/skills/aspire-apphost/SKILL.md`, `apphost/apphost.cs`, `apphost/README.md` |
| `apps/web` | Generated types, proxy, `services/home`, `home` store, Home page | `.agents/skills/ui/SKILL.md`, `docs/decisions/0013-web-app-architecture.md`, `apps/web/README.md`, `apps/web/vite.config.ts`, `apps/web/src/services/http/`, `apps/web/src/stores/session.ts`, `apps/web/src/shell/entries.ts`, `apps/web/src/pages/home/` |
| `packages/ui` | Reference compositions only; fix a gap there if one appears | `packages/ui/src/screens/home-home-lead.screen.tsx`, `packages/ui/src/screens/home-home-dark.screen.tsx` |
| Design | The page and its states | `docs/modules/01-home/home-page/brief.md`, `docs/design/modules/01-home/brief.md`, `docs/design/05-pending.md` rows 64-67 |

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-titration-service` | `titration` runs under Aspire and `/health` answers | 3 |
| `02-home-reads` | The four Home endpoints answer the sample and the OpenAPI document describes them | 3 |
| `03-web-connection` | The Home head shows the greeting and the data line read from the service | 3 |
| `04-home-sections` | Needs you, Pick up and Coming up as on H1, with loading, per-section error with Retry and dark theme | 4 |

## Design gaps recorded

Rows added to `docs/design/05-pending.md` (committed on `feat/home-page`): 64 (no Schedules page for Coming up's link), 65 (inline section error notice not drawn; interim copy), 66 (final data line sentence; interim wording), 67 (Home states deferred until their data exists).

## Open questions

None. The briefing does not end with open questions.
