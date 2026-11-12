# Ticket 03 · Titration's `/health` aggregates every service

Feature: `health-version-and-fixes` · Epic: `03-service-health` · Size: L · Depends on: `03-service-health/01-dotnet-health-version`, `03-service-health/02-assistant-health-version`

## Read first

- `AGENTS.md` (rules 1, 2, 11, 12, 13, 14, 15)
- `.agents/skills/backend/SKILL.md`, `.agents/skills/aspire-apphost/SKILL.md` (references and environment between resources)
- `services/titration/Titration.Application/Health/` (query, DTO, handler; `IDatabaseHealth`, `IHfsHealth`, `IRunsHealth`), `services/titration/Titration.Infrastructure/` (the HFS health probe: 2-second limit, 3-second cache, one log line on change; copy this pattern), `services/titration/Titration.Tests/Health/`, `services/titration/Titration.Tests/Database/DatabaseHealthEndpointTests.cs`
- `services/titration/README.md` (Endpoints line 26, HFS line 41, Documents line 77, Runs line 149: the health contract to rewrite)
- `apphost/apphost.cs` (titration already references ingest, hfs, hie and, when enabled, assistant; mcp and cds references to add), `apphost/README.md`
- `infra/compose/compose.yaml` (titration's environment: `Hfs__BaseUrl` pattern; the assistant and mcp services and whether they are optional there)
- `apps/web/src/services/titration/openapi.gen.ts` (the web's generated type for `/health`; `pnpm --filter @titration/web test` regenerates it) and `apps/web/src/stores/assistant.ts` (the web probes the Assistant's own `/health`, not titration's; unaffected)
- Consumers of the old shape to update: `services/titration/README.md`; `services/ingest/Ingest.Tests/DatabaseSources/IngestProcess.cs` reads ingest's own `/health` `database` field (unaffected, confirm)
- The reference shape of HFS (ticket 01)

## Requirement

`GET /health` of titration becomes the health of the whole stack. Its body is, in this order:

```json
{
  "status": "ok" | "degraded",
  "service": "titration",
  "version": "dev",
  "uptime_seconds": 12.3,
  "started_at": "2026-11-09T19:00:00Z",
  "timestamp": "2026-11-09T19:00:12Z",
  "services": {
    "database":  { "status": "ready" | "unavailable" },
    "hfs":       { "status": "ready" | "unavailable", "version": "0.2.5" },
    "hie":       { "status": "ready" | "unavailable", "version": "…" },
    "cds":       { "status": "ready" | "unavailable" | "not configured", "version": "…" },
    "documents": { "status": "ready" | "unavailable" },
    "ingest":    { "status": "ready" | "unavailable", "version": "dev" },
    "assistant": { "status": "ready" | "unavailable" | "not configured", "version": "dev" },
    "mcp":       { "status": "ready" | "unavailable" | "not configured", "version": "dev" }
  },
  "runs": { "workerLastTickAt": …, "oldestQueuedAgeSeconds": … }
}
```

The former top-level `database`, `hfs` and `documents` fields move into `services`. Each HTTP-reachable service is probed with `GET {base}/health` in parallel with the others, with the same 2-second limit and 3-second cache as the HFS probe today; `version` is copied from the probed body when it has a `version` field, otherwise omitted. `not configured` is reported when titration has no URL for an optional service (assistant, mcp, cds in a stack without them). `status` is `ok` when every configured entry is `ready`, `degraded` otherwise; the HTTP status is always 200 (a probe reads the detail). One log line is written each time an entry changes between ready and unavailable, with the service name only (rule 12). The apphost gives titration the endpoint of every service it probes (it already references ingest, hfs, hie and the Assistant; add mcp and cds), and compose does the same with the existing `…__BaseUrl` convention. The README's health paragraphs describe the new contract in one place.

## Acceptance

1. Given the full stack with the Assistant enabled, when `GET /health` is called, then `status` is `ok`, `services` has exactly the eight keys above, each with `status: "ready"`, `services.hfs.version` is the HFS release, `services.ingest.version`, `services.assistant.version` and `services.mcp.version` are `dev`, `services.database` and `services.documents` have no `version`, and `runs` is present; the top level has no `database`, `hfs` or `documents` keys.
2. Given a stack without the Assistant, when `GET /health` is called, then `services.assistant.status` and `services.mcp.status` are `not configured` and `status` is `ok`.
3. Given one probed service that does not answer within 2 seconds (unit test with a fake), when `GET /health` is called, then the answer arrives in under 3 seconds, that entry is `unavailable`, every other entry is reported, `status` is `degraded` and the HTTP status is 200.
4. Given a probed service whose body has no `version`, when aggregated, then its entry has no `version` key (not null, not empty).
5. Given two calls within 3 seconds, when a probed service is down, then it is probed once (cache), as the HFS probe does today.
6. Tests named so a person can find them: `aggregates every service as ready`, `reports an unreachable service as unavailable and the stack as degraded`, `reports an optional service without a URL as not configured`, `omits version when the probed service has none`.
7. The web's generated OpenAPI type reflects the new shape (`pnpm --filter @titration/web test` regenerates it and stays green).

## Constraints

- One probe abstraction for every HTTP service (replace the HFS-only `IHfsHealth` with a general one, or build the general one on it); no eight copies.
- Probes run in parallel; the slowest bounds the answer, never the sum.
- The endpoint stays anonymous (no Organization header), as today.
- snake_case only for the HFS-style fields; `runs` keeps its camelCase keys.
- Apphost: references only, no `WaitFor` added (an optional service never gates the product's start-up; see the comments in `apphost.cs`).
- Compose: titration must start and answer `degraded` when assistant or mcp are not part of the stack; use `not configured` when the URL variable is absent.
- The `.claude/workflow/stack.py` readiness check is the analyst's to adapt (brief, notes); do not look for it.

## Out of scope

- Changing any other service's `/health` body (tickets 01 and 02 did).
- The Caddy and dev-proxy routes (ticket 04).
- A UI that shows the aggregate.
- Deep checks (query the database, call HFS metadata): availability is the service's own `/health`.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration test` is green (Docker needed); `pnpm --filter @titration/web test` is green after regenerating the OpenAPI types; the apphost builds (`dotnet build apphost`).
- `services/titration/README.md` and `apphost/README.md` describe the contract and the new references.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched (including the eight port-shift files only if the implementer changed them on purpose, which this ticket must not).
