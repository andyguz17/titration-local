# Ticket 03 · ingest image

Feature: `ci-release-compose` · Epic: `01-service-images` · Size: S · Depends on: `01-service-images/02-titration-image`

## Read first

- `AGENTS.md` (rules 2, 5, 7, 12, 13, 14)
- `.agents/skills/backend/SKILL.md`
- `docs/decisions/0023-ci-release-and-compose-stack.md`
- `services/titration/Dockerfile` and `services/titration/Dockerfile.dockerignore` (the pattern this ticket repeats; keep the two Dockerfiles parallel)
- `services/ingest/README.md` (port 5163, `/health` with `status` `ok` or `degraded`, configuration keys)
- `services/ingest/Ingest.Api` project (or whatever the README names as the host project) and `services/ingest/Directory.Build.props`

## Requirement

`services/ingest/Dockerfile` builds the ingest service into `titration/ingest:<version>` from the repository root with the same stages, labels, build args, non-root user and ignore-file approach as the titration image, listening on port 5163. The Docker CLI is **not** installed: ingest launches no containers. Python is **not** installed: the `python3` scripts under `services/ingest/Profiles` and `Credentials` are development and validation tooling, not run-time dependencies of the service (if the implementer finds a run-time call to `python3` in the service's own code path, it stops and reports instead of adding Python).

`GET /health` answers a JSON body with `"service":"ingest"` and a `database` field while PostgreSQL is unreachable.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given the worktree root, when `docker build -f services/ingest/Dockerfile --build-arg VERSION=0.0.0-test --build-arg REVISION=abc1234 -t titration/ingest:test .` runs, then it exits 0.
2. Given the image, when it runs with port 5163 published and no environment, then `GET http://localhost:5163/health` answers within 60 seconds with a JSON body containing `"service":"ingest"` and `"database"`.
3. Given the image, when `docker run --rm --entrypoint sh titration/ingest:test -c 'command -v docker || echo none'` runs, then it prints `none`; the same for `python3` prints `none`.
4. `.Config.User` is non-root; the labels `org.opencontainers.image.version` and `.revision` carry the build args.
5. `git status --short` shows no new file in the repository root.

## Constraints

- Same base image tags as the titration Dockerfile (one place to bump); `curl` installed in the final stage for the Compose healthcheck, as in the titration image.
- No secret, connection string or URL literal; configuration from the environment.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Compose wiring (epic 02); CI (epic 03).
- Any change to the service's code or health payload.

## Definition of done

- Acceptance statements 1 to 5 hold on Docker with Linux containers.
- `pnpm --filter @titration/ingest check` is still green.
- No dead instructions, no TODO, no comment that repeats the instruction.
- Nothing committed; the report lists the files touched.
