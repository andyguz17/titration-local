# Ticket 03 · Sample and Assistant profiles

Feature: `ci-release-compose` · Epic: `02-compose-stack` · Size: M · Depends on: `02-compose-stack/02-python-runtime-in-compose`, `01-service-images/05-assistant-and-mcp-images`

## Read first

- `AGENTS.md` (rules 2, 5, 9, 12, 13)
- `docs/decisions/0016-product-first-assistant-deferral.md` (the Assistant is opt-in), `0020-assistant-skills-agents-and-client-tools.md`, `0023-ci-release-and-compose-stack.md`
- `apphost/apphost.cs` (the opt-in Assistant graph: what `mcp` and `assistant` receive, `ASSISTANT_MCP_URL`, `ConnectionStrings__assistant`, `ANTHROPIC_API_KEY` as a secret parameter; `Titration:SeedSamples` → `ProductDatabase__SeedSamples`; how `web` and `titration` reference the assistant)
- `services/assistant/README.md` (environment variables, `ASSISTANT_DATABASE_URL` or `ConnectionStrings__assistant`, `/health`), `services/mcp/README.md` (`Titration__BaseUrl`, `Hfs__BaseUrl`)
- `services/titration/README.md` (the Analyses routes: `GET /analyses/folders`, `GET /analyses?folder=<id>`, `POST /analyses/{id}/runs`, `GET /analyses/{id}/runs/{runId}`, headers `X-Organization-Id` and `Idempotency-Key`; `Summaries__Enabled`; the seed option and what it creates)
- `packages/fhir-load/README.md` (`generate --out <dir>`, `load <dir> --url <hfs> --organization northgate-health`, needs HFS 0.2.5 or newer; development-only tool run by Node)
- `apps/web/Dockerfile` (the `ASSISTANT_ENABLED` build arg), `infra/compose/compose.yaml` and `.env.example`

## Requirement

Two Compose profiles, both off by default, so `docker compose up` without a profile starts exactly the five core services.

**Profile `sample`.** A new `packages/fhir-load/Dockerfile` builds `titration/fhir-load:${TITRATION_VERSION:-dev}` from the repository root (Node from `.nvmrc`, pnpm, the package and its dependencies; same labels, non-root). The service `fhir-load` (profile `sample`, `restart: "no"`) waits for `hfs` healthy, runs `generate` into a temporary folder and then `load` against `http://hfs:8080` for the Organization `northgate-health`, and exits 0; running it twice is harmless (the loader's writes are idempotent, as its README says). `.env.example` gains `SEED_SAMPLES` (default `false`, comment: set to `true` before the first `up` so titration creates the sample analyses at startup) feeding `ProductDatabase__SeedSamples`, which ticket 01 already wires.

**Profile `assistant`.** Services `mcp` (`titration/mcp`, `Titration__BaseUrl=http://titration:5162`, `Hfs__BaseUrl=http://hfs:8080`, waits for titration healthy, healthcheck `/health`) and `assistant` (`titration/assistant`, `PORT=3000`, `ANTHROPIC_API_KEY=${ANTHROPIC_API_KEY:-}` (empty allowed: the service starts and warns), `ASSISTANT_MCP_URL=http://mcp:5160/mcp`, `services__titration__http__0=http://titration:5162`, `ConnectionStrings__assistant` for the `assistant` role, waits for postgres and mcp healthy, healthcheck `/health`). `.env.example` gains `ASSISTANT_ENABLED` (default `false`) and `ANTHROPIC_API_KEY` (empty). The `web` build receives `ASSISTANT_ENABLED=${ASSISTANT_ENABLED:-false}` as its build arg, so an Assistant install is `ASSISTANT_ENABLED=true` in `.env`, `docker compose --profile assistant build web`, `docker compose --profile assistant up -d`; the README of ticket 04 says so, and `compose.yaml` carries a comment pointing at the pending row about the build-time switch. `titration` receives `services__assistant__http__0=http://assistant:3000` and `Summaries__Enabled=${ASSISTANT_ENABLED:-false}` so it asks the Assistant for version summaries only when the profile is meant to be on.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given a filled `.env` with `SEED_SAMPLES=true` and `ASSISTANT_ENABLED=true`, when `docker compose --profile sample --profile assistant build` and `docker compose --profile sample --profile assistant up -d --wait --wait-timeout 420` run, then `docker compose ps -a` shows the five core services, `mcp` and `assistant` healthy and `fhir-load` exited with code 0.
2. `GET /api/titration/analyses/folders` through the web with `X-Organization-Id: northgate-health` lists at least one folder, and at least one folder's analyses list is non-empty (the seeded samples).
3. `POST /api/titration/analyses/<id>/runs` for one of those analyses, with `X-Organization-Id: northgate-health`, `Idempotency-Key: <uuid>` and `Content-Type: application/json` and an empty JSON object body, answers 200 or 201 with a `"id"` (the run id), or the analysis body naming the run; polling `GET /api/titration/analyses/<id>/runs/<runId>` reaches `"status":"ok"` within 180 seconds and the body contains `"rowCount":` with a value greater than 0 for at least one block.
4. `GET /api/assistant/health` through the web answers a JSON body naming `model`, `tools` and `database`, with `"configured":false` when no key is set.
5. Given `.env` with `SEED_SAMPLES=false`, when `docker compose up -d --wait` runs without profiles, then `docker compose ps -a` shows exactly five services and no `fhir-load`, `mcp` or `assistant`.
6. `docker compose config --profile sample --profile assistant --images` still prints no `latest`.

## Constraints

- `ANTHROPIC_API_KEY` is never written to any file in the repo and never appears in a log; the `.env.example` value is empty.
- The sample loader targets only the `northgate-health` Organization and the Compose network's HFS; it never takes a host URL.
- No change to titration, assistant or mcp code; the seed and the routes are what the READMEs describe. If a route needs a header or body the README does not state, the implementer reads `services/titration/openapi/titration.json` after a build and records it in the validation file.
- Follow the existing structure of `compose.yaml`; do not introduce a new tool.

## Out of scope

- The README (ticket 04).
- A runtime Assistant switch for the web (pending row).
- Any Assistant conversation test with a real key (manual validation may try it when a key is at hand).

## Definition of done

- Acceptance statements 1 to 6 hold on Docker with Linux containers.
- `pnpm --filter @titration/fhir-load check` is green.
- No TODO; every comment says why.
- Nothing committed; the report lists the files touched.
