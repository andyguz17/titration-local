# Ticket 03 · Remove Home

Feature: `conversation-page` · Epic: `05-retire-dock-ask-palette-home` · Size: M · Depends on: `05-retire-dock-ask-palette-home/02-remove-assistant-controls-on-earlier-pages`

## Read first

- `docs/modules/01-conversation/conversation-page/brief.md` ("Scope", "Contracts and data")
- `/home/andres/Helios/titration/.claude/workflow/features/conversation-page/brief.md` ("Settled by logic": Home, Context, Keyboard shortcuts)
- `/home/andres/Helios/titration/.claude/workflow/features/conversation-page/epics/05-retire-dock-ask-palette-home/epic.md` (scenario S3, "Notes for the tickets")
- `/home/andres/Helios/titration/.claude/workflow/features/conversation-page/epics/03-start-and-conversation-page/epic.md` (note of `03-start-page`: the greeting, `formatDataAsOf` and the `sources` read were moved out of Home and must stay)
- `AGENTS.md` (rules 2, 9, 11, 12, 13, 20)
- `.agents/skills/backend/SKILL.md` and `.agents/skills/ui/SKILL.md` ("Checks")
- `services/titration/README.md` (the opening paragraph, "Endpoints", "Home data line") and `docs/decisions/0015-openapi-contract-titration-web.md`
- `apps/web/README.md` ("Titration types", "Stores")
- Web: `apps/web/src/pages/home/`, `apps/web/src/stores/home.ts`, `home.test.ts`, `apps/web/src/services/home/index.ts`, `apps/web/src/services/titration/index.ts`, `contract.test.ts`, `apps/web/src/shell/router.tsx`, `entries.ts`, `pageKind.ts`, `SourcesNavigation.test.tsx`, `apps/web/src/pages/tasks/TaskDetail.tsx`, `rows.ts`, `apps/web/src/pages/cds-hooks/HookPage.tsx`, `apps/web/src/pages/sources/SourceFileLoads.tsx`, `SourceOverview.tsx`, `setup-parts.tsx`
- Service: `services/titration/Titration.Api/Home/HomeEndpoints.cs`, `services/titration/Titration.Application/Home/`, `services/titration/Titration.Infrastructure/Home/`, `services/titration/Titration.Application/ApplicationServiceCollectionExtensions.cs`, `services/titration/Titration.Infrastructure/InfrastructureServiceCollectionExtensions.cs`, `services/titration/Titration.Tests/Home/`, `services/titration/Titration.Tests/Sources/SourcesEndpointTests.cs`

## Requirement

The Home page is deleted with Needs you, Pick up where you left off, Coming up and Start here. The Titration service stops serving `GET /home/recent` and `GET /home/upcoming`. Start keeps its greeting and its data date; `GET /home/sources`, `GET /home/attention`, `GET /organization/clock` and the MCP tools are untouched.

In `apps/web/src/` (every path verified in the worktree):

| What | Detail |
|---|---|
| `pages/home/` | The folder goes. Its files today: `ComingUp.tsx`, `HomeAsk.test.tsx`, `HomeAskButton.tsx`, `HomeDataLine.test.tsx`, `HomeDataLine.tsx`, `HomeLanding.dark.test.tsx`, `HomeLanding.tsx`, `Margin.test.tsx`, `NeedsYou.test.tsx`, `NeedsYou.tsx`, `PickUp.tsx`, `SectionState.tsx`, `SectionStates.test.tsx`, `StartHere.test.tsx`, `StartHere.tsx`, `age.ts`, `attention-row-selection.ts`, `data-line.ts`, `greeting.test.ts`, `greeting.ts`, `routes.tsx`, `tone.tsx`, `when.ts`. Whatever `03-start-and-conversation-page/03-start-page` already moved (the greeting, `formatDataAsOf`) is not there any more and is not touched where it lives now |
| `formatWhen` (`pages/home/when.ts`) | Moves next to Tasks; its only user outside Home is `pages/tasks/TaskDetail.tsx`. (`pages/monitoring/when.ts` is another file and stays) |
| `formatAge` (`pages/home/age.ts`) | Moves next to Tasks; its only user outside Home is `pages/tasks/rows.ts`. A test that guards either helper moves with it |
| `stores/home.ts`, `stores/home.test.ts` | Deleted, except what Start reads for the data date if `03-start-page` left it there (it was to move to a store that survives) |
| The `Section` and `HttpError` types exported by `stores/home.ts` | Move to a shared place of the stores. Users: `Section` in `pages/cds-hooks/HookPage.tsx`, `pages/sources/SourceFileLoads.tsx`, `pages/sources/SourceOverview.tsx`; `HttpError` in `pages/sources/setup-parts.tsx` |
| `services/home/index.ts` | `listAttention`, `listRecentItems`, `listUpcoming` and `listLibrary` go (only the Home store calls them). The data-line read (`describeSources`) stays where Start reads it |
| `services/titration/index.ts`, `contract.test.ts` | The aliases of schemas that no longer exist in the document (`RecentItem`, `UpcomingItem`, `Upcoming`) and the aliases no file reads any more go, with their lines in the contract test |
| `shell/SourcesNavigation.test.tsx` | Loses its Home part (the imports of `useHomeStore` and `NeedsYou`, and the case "a Home source target opens the named source") |
| `shell/router.tsx`, `entries.ts`, `pageKind.ts` | Any `home` entry, route import or page kind still left after `03-start-and-conversation-page/01-routes-and-new-conversation` goes |
| Left by tickets 01 and 02 | `startAsking`, `askAbout`, `detachSelection`, `stores/selection.ts`, `selection.types.ts`, `selection.test.ts` and the `selection` the web put in a turn's context: Home was their last caller (`HomeAskButton.tsx`, `NeedsYou.tsx`, `attention-row-selection.ts`). Grep each; with no caller left they are deleted here with their tests. After this ticket none of the names listed in `01-remove-dock-and-palette` survives in `apps/web/src/` |

In `services/titration/` (every path verified):

| What | Detail |
|---|---|
| The two routes | `/recent` (`ListRecentItems`) and `/upcoming` (`ListUpcoming`) in `Titration.Api/Home/HomeEndpoints.cs`. `/attention` and `/sources` stay |
| Use cases | `Titration.Application/Home/ListRecentItemsQuery.cs` (with `RecentItemsDto`, `RecentItemDto`), `ListRecentItemsHandler.cs`, `ListUpcomingQuery.cs` (with `UpcomingDto`, `UpcomingItemDto`), `ListUpcomingHandler.cs`, `RecentReports.cs` (only the recent handler uses it), and the members `Recent` and `Upcoming` of `HomeTasks.cs` (`ToDo` and `Attention` stay: `ListAttentionHandler.cs` uses them) |
| Readers | `IRecentItemsReader.cs`, `IRecentAnalysesReader.cs`, `IUpcomingReader.cs`, `IUpcomingRunsReader.cs` and, in `Titration.Infrastructure/Home/`, `EmptyRecentItemsReader.cs`, `EmptyUpcomingReader.cs`, `NpgsqlRecentAnalysesReader.cs`, `NpgsqlUpcomingRunsReader.cs` |
| Registrations | Their lines in `Titration.Application/ApplicationServiceCollectionExtensions.cs` and `Titration.Infrastructure/InfrastructureServiceCollectionExtensions.cs` |
| Tests | In `Titration.Tests/Home/`: the cases about recent and upcoming in `HomeEndpointTests.cs`, `HomeReadsHandlerTests.cs`, `HomeTasksHandlerTests.cs`, `EmptyHomeReadersTests.cs`, `HomeRunsReadersPersistenceTests.cs` and `OpenApiDocumentTests.cs` (a file left with no case is deleted); the uses of `IRecentAnalysesReader` and `IUpcomingRunsReader` in `Titration.Tests/Sources/SourcesEndpointTests.cs`. `OrganizationClockEndpointTests.cs` stays |
| Domain | A type of `Titration.Domain/Home/` (`Target.cs`, `Tone.cs`, `Lifecycle.cs`) stays while the attention read uses it; one with no user left goes |
| The document | `pnpm --filter @titration/titration build` writes `services/titration/openapi/titration.json` (git-ignored; it is not in the worktree until the service is built), and `pnpm --filter @titration/web test` regenerates the web's types from it |
| README | `services/titration/README.md`: the opening paragraph ("Other Home sections still use Northgate-only sample readers") and the "Endpoints" paragraph ("Home keeps its four routes…", "`/home/upcoming` adds clock metadata…", "Home sources/upcoming carry…") say what is served after this ticket |

Other callers checked: `services/mcp` reads only `/home/attention` (`Titration.Mcp.Tests/HomeToolTests.cs`); `services/assistant` reads none of the four; `apps/mvp/src/mock/home.ts` is the demo's own mock and is not touched; no file under `docs/` names the two removed routes.

## Acceptance

1. `/` shows Start, and neither `/` nor any other page shows "Needs you", "Pick up where you left off", "Coming up" or "Start here".
2. `g` followed by `h` changes no address.
3. `GET /home/recent` and `GET /home/upcoming` on the Titration service, with the `X-Organization-Id` header, answer 404.
4. `GET /home/attention` answers 200 with `items`; `GET /home/sources` answers 200, or the documented 503 when no data was received or the engine is not reachable; `GET /organization/clock` answers 200.
5. The OpenAPI document the service serves lists `/home/attention` and `/home/sources` and neither `/home/recent` nor `/home/upcoming`.
6. When `GET /home/sources` answers 200, the composer of Start shows the note that begins "Data as of".
7. The pages that used Home's helpers still open: `/tasks` lists a task and opens its detail, `/data/sources` and `/cds-hooks` open.

## Constraints

- AGENTS.md rules 2, 9, 13 and 20: grep every name across `apps/`, `packages/` and `services/` before deleting it; delete the tests of what is removed in this change; no compatibility path (no route that answers 410 or redirects, no kept alias), no flag, no commented-out code. The report lists every file deleted, grouped by web and service.
- AGENTS.md rules 11 and 12 for the service: handlers, readers and registrations go together; no log line, metric or OpenAPI name of a removed use case stays.
- `GET /home/sources`, `GET /home/attention`, `GET /organization/clock` keep their routes, names, fields and status codes. The MCP tools are not changed.
- Nothing is migrated or seeded: stored data is wiped on deploy.
- The web's Titration types are generated, never written by hand (ADR 0015).
- The pages of the earlier design keep opening by address.
- Follow the existing structure of the workspaces; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- `AttentionRow`, `UpcomingEntry` and the other parts of `@helios/ui` that only Home drew: `05-retire-dock-ask-palette-home/04-remove-dock-parts-from-ui`.
- `apps/web/README.md` (the `pages/home/` row, the Home store) and `ROADMAP.md`: `05-retire-dock-ask-palette-home/05-roadmap-and-design-system`.
- The page guide and the commands of the conversation in `services/assistant` (done by `02-assistant-in-a-conversation/01-conversation-page-kind`).
- Removing `GET /home/attention` or renaming the `/home` group: the Assistant reads the attention list through MCP.

## Definition of done

- The tests of what stays pass; the tests of what was removed are gone.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green; `pnpm --filter @titration/titration build` wrote the document without the two routes.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green; `pnpm --filter @titration/mcp test` stays green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched and the files deleted.
