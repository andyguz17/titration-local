# Ticket 01 · Compose, the release and the address

Feature: `external-agents-connector` · Epic: `06-running-it` · Size: M · Depends on: `01-door/01-service-and-door`

## Read first

- `AGENTS.md` (rules 2, 14) and `.agents/skills/repo-hygiene/SKILL.md`, `.agents/skills/release/SKILL.md`
- `docs/decisions/0053-one-door-for-external-agents.md`: "What it touches outside its folder", "How it is taken back"
- `infra/compose/compose.yaml` (the `assistant`, `mcp` and `page-renderer` services), `infra/compose/README.md`, `infra/compose/.env.example`
- `apps/web/Caddyfile`
- `services/assistant/Dockerfile` and `Dockerfile.dockerignore`; `.github/workflows/ci.yml` (the `images` job and the compose job) and `.github/workflows/release.yml`; `.github/actions/build-image`
- `services/connector/README.md`

## Requirement

1. **An image** `titration/connector` from `services/connector/Dockerfile`, built like the Assistant's, running as a non-root user, with `/health` as its health check.
2. **Compose**: two services in a new profile `connector`, `connector` and `connector-page-renderer` (the page renderer image again, on a network `connector-renderer` it shares only with the connector, with the limits and security options of `page-renderer`). The connector is on the stack network too, publishes no port, waits for `mcp` and `assistant`, and takes `CONNECTOR_KEYS` and `CONNECTOR_PUBLIC_URL` from `.env` (both required when the profile is on; documented in `.env.example` and the README with how a key is made).
3. **The address**: `apps/web/Caddyfile` forwards `/connect/*` to the connector with the prefix removed, unbuffered, so the door is `https://<host>/connect/mcp`. With the profile off the path answers 502 or 404 and nothing else changes; the route is placed so that the denials above it still run first.
4. **CI**: the connector's image is built in the `images` job when its files change, and the compose check covers the new profile.
5. **The release**: `release.yml` builds and publishes the connector's image with the others. The deploy starts the profile only when the repository variable `TITRATION_CONNECTOR_ENABLED` is `true`, taking `CONNECTOR_KEYS` from the secret `TITRATION_CONNECTOR_KEYS` and `CONNECTOR_PUBLIC_URL` from the variable `TITRATION_PUBLIC_URL`; with the variable unset the deploy is exactly what it is today.
6. `infra/compose/README.md` gains a short section: turning the connector on and off, making and replacing a key, and adding it to Claude as a custom connector (the address, the header `Authorization: Bearer <key>`).

## Acceptance

1. `docker compose --profile assistant --profile connector config` is valid with the two settings given, and fails with a sentence naming the setting when one is missing.
2. `docker compose config` with no profile names neither new service.
3. `actionlint` passes on both workflows.
4. `caddy validate` (or `caddy adapt`) accepts the Caddyfile.

## Constraints

- Do not build images or start containers on this machine beyond what a check needs; never start the compose stack.
- With the variable unset, the release's deploy job must behave as before: show it in the report by the diff being inside conditions.
- Nothing under `services/titration`, `services/assistant`, `services/mcp`, `apps/web/src` changes.

## Out of scope

- A public host name of its own, DNS and TLS: outside the repo.

## Definition of done

- The checks above are green; nothing committed; the report lists the files touched.
