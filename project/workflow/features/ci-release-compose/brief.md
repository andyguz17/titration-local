# CI, release and the Compose stack

Slug: `ci-release-compose` · Created: 2026-10-28 · Branch: `feat/ci-release-compose` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/ci-release-compose`

## Request

Verbatim (translated from Spanish): "We were recently asked for the following. Titration CI and release pipeline: add CI to the repository, modelled on Angela's for HIE. It must build the project, produce the Docker image and tag the release. For now use the standard GitHub runners, without publishing to any registry. And also: Docker Compose of the full stack: create a Compose file in the titration repository that integrates Postgres, HFS, the Python runtime and titration. Can you check with gh how this works? Propose a plan and assess feasibility. We want something functional and robust."

## Understanding

When this is done, every pull request and every push to `main` shows green or red checks on GitHub: the whole monorepo is checked, tested and built on standard GitHub runners, every deployable gets a container image that is built and smoke-tested, and the Terraform, artboard and Compose files are validated too. Pushing a tag `vX.Y.Z` produces a GitHub Release that is installable without a registry: the images as `tar.gz` files with checksums, plus a Compose bundle. And `infra/compose/` holds a Docker Compose file that starts the full stack on one Linux host with Docker: PostgreSQL with four isolated databases, HFS on PostgreSQL, titration (with the Python runtime images it launches through the host's Docker), ingest and the web behind Caddy, with the Assistant and sample data as opt-in profiles. Aspire remains the local development path; Compose is the deployment artifact.

## Scope

In:
- One Dockerfile per deployable (`titration`, `ingest`, `web`, `assistant`, `mcp`), each built from the repository root and answering `GET /health` (the web answers `GET /`).
- `infra/compose/compose.yaml` with `.env.example` and README: PostgreSQL 17 with the databases `hfs`, `titration`, `ingest`, `assistant`, one role each; HFS `0.2.5` on PostgreSQL; titration with the Docker socket and the two runtime images built by `docker compose build`; ingest; web (Caddy) as the only published port; profiles `assistant` (assistant + mcp) and `sample` (fhir-load plus seed).
- `.github/workflows/ci.yml` on pull requests and pushes to `main`: check and build, tests per service with Docker, the five images with a smoke test, Terraform `fmt`/`validate`, artboard `check_dc.py`, `docker compose config`.
- `.github/workflows/release.yml` on tags `v*`: images as `tar.gz` + sha256, the Compose bundle, a GitHub Release with generated notes, pre-release when the tag has a `-`.
- A new ADR recording these decisions and the repo texts that said "CI arrives later" updated; a `release` skill with the procedure.

Out:
- Publishing images to a registry (next step; one push job when the registry is decided).
- Deploying to the demo Droplet or any host (ADR 0007: deploy stays local; a deploy job comes with the registry).
- The external `HeliosSoftware/python-runtime` service: titration has no adapter for it yet (ADR 0022); it joins the Compose with the feature that consumes it.
- Dependabot or Renovate (open decision in `docs/decisions/README.md`, now decidable).
- Any product behaviour change. A red test found on Linux that is a product bug pauses its ticket for the person; it is never skipped.

## Decisions from the briefing

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | Which images does the CI build? | One per deployable: titration, ingest, web (Caddy serving the static build and routing `/api/*`), and assistant + mcp | The Compose needs all of them; "the image" alone would leave the stack unusable. ADR 0016's opt-in split carries over as a profile |
| 2 | Does the Python runtime go in the Compose? | The in-repo runtime, yes: titration mounts the host Docker socket and the two runtime images are built by `docker compose build`. The external python-runtime service, no | Analysis does not work without the in-repo images. The external service has no consumer in titration yet and publishes no image; it joins with the feature that calls it (ADR 0022) |
| 3 | Where does HFS keep its data? | PostgreSQL, its own database and role on the shared instance, isolated from titration's | HFS executes SQL Query and SQL View Libraries in an embedded SQLite per request whatever the backend, so titration's SQLite-dialect SQL is unaffected; ViewDefinitions compile to PostgreSQL natively. One storage technology, one backup. ADR 0011: one database per service |
| 4 | What does a Release deliver and who triggers it? | A person pushes an annotated tag `vX.Y.Z` on `main`; the workflow attaches each image as `tar.gz` + sha256 and a Compose bundle, and creates the Release with generated notes; `-rc` tags are pre-releases | Without a registry the image would be lost when the runner ends; `docker load` + `docker compose up` makes the Release installable from day one. The registry push is one extra job later |
| 5 | Where do the files live? | Dockerfiles inside each workspace; Compose under `infra/compose/`; workflows under `.github/workflows/` | AGENTS.md rule 7 allows no new root file; `infra/` is where environments are created; `.github/` already exists |
| 6 | How does this sit with ADR 0006 (Compose rejected)? | A new ADR: Aspire stays the local development path; Compose is the deployment artifact of the full stack | ADR 0006 rejected Compose for the inner loop, not for deployment |

Given by the repo, not asked: Assistant and MCP opt-in (ADR 0016); the web needs a reverse proxy with an `index.html` fallback and `/api/titration`, `/api/assistant` forwarding (ADR 0013); every service exposes `GET /health` on a fixed port (rule 14); no secret in the repo, `.env` ignored (rule 5); pinned image versions, never `latest`; the pre-push gate is the CI gate (rule 15).

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `docs/decisions/` | New ADR 0023 and index row | `docs/decisions/README.md`, `docs/decisions/0006-aspire-for-local-orchestration.md`, `docs/decisions/0007-terraform-local-modules-and-envs.md`, `docs/decisions/0016-product-first-assistant-deferral.md` |
| `services/titration`, `services/ingest`, `services/mcp` | Dockerfiles (.NET 10, built from the root) | `services/titration/README.md`, `services/ingest/README.md`, `services/mcp/README.md`, `services/titration/Titration.Infrastructure/Analyses/README.md`, `.agents/skills/backend/SKILL.md` |
| `services/assistant` | Dockerfile (NestJS, `node dist/main`) | `services/assistant/README.md` |
| `apps/web` | Dockerfile (build + Caddy) | `apps/web/README.md`, `apps/web/vite.config.ts`, `docs/decisions/0013-web-app-architecture.md` |
| `infra/compose/` (new) | Compose, `.env.example`, Postgres init, README | `infra/README.md`, `apphost/apphost.cs`, `apphost/PostgresHosting.cs`, `apphost/README.md`, `packages/fhir-load/README.md` |
| `.github/workflows/` (new) | `ci.yml`, `release.yml` | `.agents/skills/pre-push/SKILL.md`, `.github/PULL_REQUEST_TEMPLATE.md`, HIE's workflows (fetched with `gh api repos/HeliosSoftware/hie/contents/.github/workflows/ci.yml -q .content | base64 -d`, same for `release.yml`) |
| `.agents/skills/` | New `release` skill, `pre-push` text | `.agents/skills/README.md`, `.agents/skills/commit-and-pr/SKILL.md` |
| `AGENTS.md`, `README.md`, `infra/README.md` | Texts that say CI arrives later; map rows | the files themselves |

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-service-images` | Every deployable has a Dockerfile; `docker build` from the root and `docker run` answer `/health` | 5 |
| `02-compose-stack` | `docker compose up` in `infra/compose/` starts the full stack and an analysis runs end to end | 4 |
| `03-ci-workflow` | Every pull request and push to `main` shows the checks on GitHub | 3 |
| `04-release-workflow` | A tag `vX.Y.Z` produces an installable GitHub Release | 2 |

## Notes for /execute

- The CI tickets (epic 03) can only be validated on GitHub: their validations push `feat/ci-release-compose` and open a **draft** pull request on the first run. At the end of the feature the committer marks that draft ready (`gh pr ready`) and fills the template description instead of creating a new pull request.
- The release ticket (epic 04) pushes a scratch pre-release tag `v0.0.1-rc.<timestamp>` and deletes it with its Release in the teardown.
- Compose validations (epic 02) run on the person's Docker Desktop with Linux containers and publish only port 8089; they never touch the Aspire stack's ports or volumes.

## Design gaps recorded

- `docs/design/05-pending.md`, new last row: the web's Assistant switch (`VITE_ASSISTANT_ENABLED`) is decided at build time, so one web image cannot serve both an install with and without the Assistant; a runtime switch would let one image do both.

## Open questions

None. The briefing does not end with open questions.
