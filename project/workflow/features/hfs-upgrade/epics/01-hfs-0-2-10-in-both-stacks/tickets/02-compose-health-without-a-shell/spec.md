# Ticket 02 · Compose: HFS 0.2.10 and a health check without a shell

Feature: `hfs-upgrade` · Epic: `01-hfs-0-2-10-in-both-stacks` · Size: M · Depends on: `01-hfs-0-2-10-in-both-stacks/01-move-the-pin`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/hfs-upgrade/brief.md` (decision 3 and the section on what changed in HFS)
- `AGENTS.md` (rules 1, 2, 4, 13)
- `infra/compose/compose.yaml`: the `hfs` service (lines 47-88, image and `healthcheck`), every `depends_on` that names `hfs`, and the `seed` service
- `infra/compose/README.md` (Install, Troubleshooting)
- `.github/workflows/release.yml` lines 255-270 (`docker compose up -d --wait postgres hfs`, then the seed) and `.github/workflows/ci.yml` lines 227-255 (the `compose` job)
- `docs/decisions/0023-ci-release-and-compose-stack.md`, `docs/decisions/0025-release-deploys-to-titration-heliossoftware.md`

## Requirement

The Compose stack runs `ghcr.io/heliossoftware/hfs:0.2.10`. That image has no shell, so the health check that runs `bash` inside the HFS container is replaced by one that asks HFS's `/health` from outside that container. Everything that waited for a healthy HFS keeps waiting for it: the services that depend on `hfs`, a plain `docker compose up -d --wait`, and the release deploy's `docker compose up -d --wait postgres hfs` followed by the seed.

## Acceptance

1. Given a filled `.env`, when `docker compose up -d --wait` runs on empty volumes, then it ends with exit code 0 and `docker compose ps` shows every service healthy.
2. Given the running stack, when titration's health is read through the web (`/api/titration/health`), then `services.hfs` is `{"status":"ready","version":"0.2.10"}`.
3. Given the running stack, when HFS is stopped, then within 60 seconds the stack's readiness for HFS reports unhealthy, and after HFS starts again it reports healthy within 60 seconds.
4. Given the release deploy's order (database and HFS first, then the seed), when its wait command returns, then HFS already answers `/health` with 200. If the command in `release.yml` must name another service for that to hold, `release.yml` changes with it.
5. Given `docker compose config --images`, then the external images are exactly `postgres:17.11-alpine`, `ghcr.io/heliossoftware/hfs:0.2.10`, `ghcr.io/heliossoftware/hie:0.3.0`, `ghcr.io/heliossoftware/cds-hooks-server:0.2.0` and `curlimages/curl:8.17.0` (with the `seed` profile), and none is `:latest`.
6. Given `infra/compose/README.md` and the comments of `compose.yaml`, then they describe the health check that exists; no text says the check uses `bash` or `/dev/tcp`.

## Constraints

- No new external image: the probe uses an image the stack already pulls.
- The `hfs` service keeps its environment, its volume and its place in the start order. The four raised limits are not touched here (epic 03).
- A service that only exists to report HFS's readiness must not make `docker compose up -d --wait` fail by exiting.
- `docker compose config -q` stays clean and the CI `compose` job's checks still hold.
- If `release.yml` changes: its deploy job runs only on a tag, so say in the report exactly which lines changed and which command was run by hand to prove them.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The Aspire apphost (it waits on HFS's HTTP endpoint already).
- Lowering limits, changing the seed's steps, or changing HIE.

## Definition of done

- `docker compose -f infra/compose/compose.yaml config -q` is clean with the CI job's environment.
- The stack was started once from empty volumes under project `titration-hfs-upgrade` with `WEB_PORT=5480`, reached healthy, and was removed with `down -v`; the report gives the time `up -d --wait` took.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
