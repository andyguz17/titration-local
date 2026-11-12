# Ticket 05 · assistant and mcp images

Feature: `ci-release-compose` · Epic: `01-service-images` · Size: M · Depends on: `01-service-images/01-adr-and-repo-texts`

## Read first

- `AGENTS.md` (rules 2, 5, 7, 12, 13, 14)
- `.agents/skills/backend/SKILL.md`
- `docs/decisions/0016-product-first-assistant-deferral.md` and `0020-assistant-skills-agents-and-client-tools.md` (the Assistant is opt-in; its agents and skills live under `services/assistant/.agent/`)
- `docs/decisions/0023-ci-release-and-compose-stack.md`
- `services/assistant/README.md` (build `nest build` to `dist/`, start `node dist/main`, `PORT` 3000, `ANTHROPIC_API_KEY` absent only warns, `ASSISTANT_SKILLS_DIR` and `ASSISTANT_AGENTS_DIR`, `migrations/` and `.agent/` are read relative to the working directory, `/health` reports `model.configured`, `tools`, `database`), `services/assistant/nest-cli.json`, `services/assistant/package.json`
- `services/mcp/README.md` (port 5160, `/health`, `Titration__BaseUrl`, `Hfs__BaseUrl`; the NSwag client is generated from titration's OpenAPI document at build time, so titration builds first), `services/mcp/package.json`, `services/mcp/turbo.json`
- `services/titration/Dockerfile` (the .NET pattern to mirror for mcp) and `apps/web/Dockerfile` (the pnpm pattern to mirror for assistant)

## Requirement

Two Dockerfiles, built from the repository root with the same build args, labels, non-root user and ignore-file approach as the other images:

`services/assistant/Dockerfile` → `titration/assistant:<version>`. A build stage with Node from `.nvmrc` and pnpm from `packageManager` runs `pnpm install --frozen-lockfile` and `pnpm --filter @titration/assistant build`, then produces a production-only dependency tree for the assistant (`pnpm deploy --prod` or the equivalent the implementer states). The final stage is a pinned Node image holding `dist/`, the production `node_modules`, `migrations/` and `.agent/` at the paths the service reads relative to its working directory, starting `node dist/main`, listening on 3000. Without `ANTHROPIC_API_KEY` it starts and logs the documented warning; it never logs the key when present.

`services/mcp/Dockerfile` → `titration/mcp:<version>`. The .NET 10 SDK builds titration's API project first (so `services/titration/openapi/titration.json` exists for the client generation), then publishes the MCP host; the final stage is the pinned ASP.NET runtime, non-root, listening on 5160. No Docker CLI.

## Acceptance

Observable statements; the validator checks them from the outside.

1. `docker build -f services/assistant/Dockerfile --build-arg VERSION=0.0.0-test --build-arg REVISION=abc1234 -t titration/assistant:test .` exits 0; the same for `services/mcp/Dockerfile` with `-t titration/mcp:test`.
2. Given `titration/assistant:test` running with port 3000 published and no environment, when `GET http://localhost:3000/health` is sent, then within 60 seconds it answers a JSON body containing `"service"` and `"model"` (`"tools"` and `"database"` are added by the service only when a tool source or a database is configured).
3. Given that container, when `docker logs` is read, then it contains the warning about the missing Anthropic key and no string starting with `sk-ant`.
4. Given `titration/mcp:test` running with port 5160 published and no environment, when `GET http://localhost:5160/health` is sent, then within 60 seconds it answers 200.
5. Both images: `.Config.User` is non-root; labels `org.opencontainers.image.version` and `.revision` carry the build args.
6. `git status --short` shows no `openapi` file and no new root file.

## Constraints

- No change to either service's code, ports or health payloads. If the assistant's build needs a path or script change in `services/assistant/package.json`, keep `pnpm --filter @titration/assistant dev` and `start:prod` working and state the change in the report.
- The `.agent/agents` and `.agent/skills` folders are shipped as they are in the repo; they are product content, not configuration.
- Pinned base images; same .NET tags as the titration Dockerfile; same Node tag as the web Dockerfile. Both final stages install `curl` (or keep a built-in `wget`) so the Compose healthchecks of epic 02 can probe `/health` from inside the container.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The `assistant` Compose profile (epic 02, ticket 03).
- Any registry push or CI job (epics 03 and 04).

## Definition of done

- Acceptance statements 1 to 6 hold on Docker with Linux containers.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/mcp check` are green.
- No dead instructions, no TODO, no comment that repeats the instruction.
- Nothing committed; the report lists the files touched and the base image tags.
