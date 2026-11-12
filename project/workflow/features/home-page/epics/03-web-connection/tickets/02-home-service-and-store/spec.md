# Ticket 02 · Home service layer and store

Feature: `home-page` · Epic: `03-web-connection` · Size: M · Depends on: `03-web-connection/01-generated-types`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/home-page/brief.md` ("Contract")
- `docs/decisions/0013-web-app-architecture.md`
- `AGENTS.md` (rules 2, 12, 13)
- `.agents/skills/ui/SKILL.md`
- `apps/web/README.md`, `apps/web/vite.config.ts`, `apps/web/src/services/http/` (client and `assistantHttp`), `apps/web/src/stores/` (existing stores and their tests), `apps/web/src/shell/boundary.test.ts`
- `apps/web/src/services/titration/` (from ticket 01)

## Requirement

The data path page → store → service → http for Home, following the assistant's pattern:

- `vite.config.ts`: `/api/titration` proxies to `process.env.services__titration__http__0`, falling back to `http://localhost:5162`, prefix stripped.
- `services/http/`: `titrationHttp = createHttpClient({ baseUrl: "/api/titration" })`.
- `services/home/`: `listAttention()`, `listRecentItems()`, `listUpcoming()`, `describeSources()`, one per query, typed with the generated types, no React.
- `stores/home.ts` (zustand, not persisted): four sections (`attention`, `recent`, `upcoming`, `sources`), each with status `idle`, `loading`, `ready` or `error`, its data and its error; `loadAll()` starts the four requests independently; `load(section)` reloads one. A failure in one section never changes another. The store re-exports the types pages need, so pages never import services.
- Tests: the store's transitions per section (loading → ready, loading → error, retry after error), independence between sections, with the service functions mocked.

## Acceptance

1. With the service and the web running, GET http://localhost:5184/api/titration/home/attention answers the same JSON as http://localhost:5162/home/attention.
2. The same for `/home/recent`, `/home/upcoming`, `/home/sources`.
3. `pnpm --filter @titration/web check` and `test` exit 0, including `shell/boundary.test.ts`.

## Constraints

- No literal service URL in `src/` (ADR 0013); only the proxy fallback in `vite.config.ts`.
- No new dependency; no server-cache library.
- Errors keep the client's single error shape and its correlation id.

## Out of scope

- Rendering anything (ticket 03, epic 04). Retries without a person choosing Retry.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
