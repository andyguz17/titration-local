# Ticket 04 · web image

Feature: `ci-release-compose` · Epic: `01-service-images` · Size: M · Depends on: `01-service-images/01-adr-and-repo-texts`

## Read first

- `AGENTS.md` (rules 2, 5, 7, 9, 13)
- `.agents/skills/ui/SKILL.md` (only the parts about the web workspace's build; no screen changes here)
- `docs/decisions/0013-web-app-architecture.md` (a production reverse proxy serves `index.html` as the fallback and forwards `/api/assistant`; the web never reaches HFS)
- `docs/decisions/0023-ci-release-and-compose-stack.md`
- `apps/web/README.md` and `apps/web/vite.config.ts` (build-time variables `VITE_ASSISTANT_ENABLED`, `VITE_ORGANIZATION_ID`, `VITE_ORGANIZATION_NAME`; the dev proxy strips `/api/titration` and `/api/assistant`, answers 404 for `/api/titration/internal/**` and `/development/validation-profile/**`; `__APP_VERSION__`)
- `apps/web/package.json` (the `generate` step reads `services/titration/openapi/titration.json`, written by titration's `dotnet build`; `pnpm --filter @titration/web build` therefore builds titration first through Turborepo), `turbo.json`, `.nvmrc`, root `package.json` (`packageManager`), `.pnpmfile.cjs`
- `services/titration/Dockerfile` (labels, build args, ignore-file approach to mirror)

## Requirement

`apps/web/Dockerfile` builds the web app into `titration/web:<version>` from the repository root. Stage one has the .NET 10 SDK, Node from `.nvmrc` and pnpm from `packageManager`, runs `pnpm install --frozen-lockfile` and `pnpm --filter @titration/web build` so the OpenAPI document is generated during the build (never committed, never copied in). The build args `ASSISTANT_ENABLED` (default `false`), `ORGANIZATION_ID` and `ORGANIZATION_NAME` (defaults as in the README) feed the `VITE_*` variables; `VERSION` feeds the version the app shows. Stage two is a pinned Caddy image serving `dist/` with these rules, read from the environment at run time:

- `GET /health` answers 200 `ok` (for Compose healthchecks).
- `/api/titration/internal/*` and `/development/validation-profile/*` answer 404, as the dev proxy does.
- `/api/titration/*` is forwarded, prefix stripped, to `TITRATION_URL` (default `http://titration:5162`).
- `/api/assistant/*` is forwarded, prefix stripped, to `ASSISTANT_URL` (default `http://assistant:3000`).
- Everything else is served from `dist/` with `index.html` as the fallback, so every app route answers 200 with the page.

The container listens on port 80, runs as a non-root user, writes nothing outside `/tmp` and Caddy's own data directory, and carries the same OCI labels as the other images. A Dockerfile-specific ignore file beside the Dockerfile keeps `node_modules`, `dist`, `bin`, `obj`, `.claude`, `.env*` and Terraform state out of the context; no new root file.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given the worktree root, when `docker build -f apps/web/Dockerfile --build-arg VERSION=0.0.0-test --build-arg REVISION=abc1234 -t titration/web:test .` runs, then it exits 0, and `git status --short` shows no `openapi` file and no new root file.
2. Given the image running with port 80 published on 8088 and no environment, when `GET http://localhost:8088/` is sent, then 200 with `Content-Type: text/html` and a body containing `<div id="root">` (or whatever root element `apps/web/index.html` declares; the implementer states it in the report).
3. When `GET http://localhost:8088/analyses` is sent, then 200 with the same HTML (fallback).
4. When `GET http://localhost:8088/health` is sent, then 200.
5. When `GET http://localhost:8088/api/titration/internal/anything` and `GET http://localhost:8088/development/validation-profile/anything` are sent, then 404 for both.
6. When `GET http://localhost:8088/api/titration/health` is sent with no upstream reachable, then 502 (the proxy tried `TITRATION_URL` and found nothing), not 404 and not 200.
7. `.Config.User` is non-root; the labels `org.opencontainers.image.version` and `.revision` carry the build args.

## Constraints

- No product copy changes; no change to `apps/web/src`. If the build needs a change to `vite.config.ts` or `package.json`, state it in the report and keep `pnpm dev` and the dev proxy working as before.
- Pinned base images (exact tags for the SDK image, the Node version from `.nvmrc`, and Caddy).
- The Caddyfile lives beside the Dockerfile (`apps/web/Caddyfile`), in English, with a comment per rule saying why, not what.
- The web never gets an HFS URL (ADR 0013).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Making the Assistant switch a run-time setting (recorded in `docs/design/05-pending.md`).
- HTTPS, domains and certificates (the demo's Caddy with TLS stays in `infra/terraform`; the Compose fronts HTTP on one host).
- Compose and CI wiring (epics 02 and 03).

## Definition of done

- Acceptance statements 1 to 7 hold on Docker with Linux containers.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead instructions, no TODO, no comment that repeats the instruction.
- Nothing committed; the report lists the files touched and the base image tags.
