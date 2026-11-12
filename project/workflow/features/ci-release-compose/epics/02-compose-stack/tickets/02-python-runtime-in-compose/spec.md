# Ticket 02 · The Python runtime in Compose

Feature: `ci-release-compose` · Epic: `02-compose-stack` · Size: M · Depends on: `02-compose-stack/01-core-stack`

## Read first

- `AGENTS.md` (rules 2, 5, 12, 13)
- `docs/decisions/0019-analysis-runs-execution.md` and `0017-transform-python-execution.md` (the in-repo container runner), `0022-transform-execution-in-python-runtime.md` (the external service comes later), `0023-ci-release-and-compose-stack.md`
- `services/titration/Titration.Infrastructure/Analyses/README.md` (the image `titration-analysis-runtime:1`, its build command from `services/titration`, Linux cgroup v2, `AnalysisRuntime__*` options) and `services/titration/Titration.Infrastructure/Transforms/Runtime/` README or Dockerfile header (the image `titration-transform-runtime:1`, built with the named build context `package=../../packages/titration-transforms`, `TransformRuntime__*` options)
- `services/titration/Titration.Infrastructure/Transforms/Runtime/ContainerProcess.cs` (how the service calls `docker`: stdin/stdout, `--tmpfs`, no bind mounts, so a mounted socket works)
- `infra/compose/compose.yaml` and `.env.example` from ticket 01
- python-runtime's `compose.yaml` (`group_add: ["${DOCKER_GID:?...}"]`, the socket mount) via `gh api repos/HeliosSoftware/python-runtime/contents/compose.yaml -q .content | base64 -d`

## Requirement

The `titration` service can launch the analysis and transform runtime containers through the host's Docker, and `docker compose build` produces the two runtime images without anyone running a separate `docker build`.

- `titration` mounts `/var/run/docker.sock` read-write and joins the socket's group through `group_add: ["${DOCKER_GID:?set DOCKER_GID in .env (see README)}"]`; `.env.example` documents how to find the id (`docker run --rm -v /var/run/docker.sock:/var/run/docker.sock alpine:3.22 stat -c %g /var/run/docker.sock`, with the Alpine tag pinned). The container keeps its non-root user.
- Two build-only services, `analysis-runtime` and `transform-runtime`, carry `build:` sections with the existing Dockerfiles and contexts (`services/titration` as context, and for the transform image the additional context `package: ../../packages/titration-transforms`), `image: titration-analysis-runtime:1` and `image: titration-transform-runtime:1` (the names the service's defaults expect), and never start a container on `docker compose up` (the implementer picks the Compose mechanism, for example `deploy.replicas: 0` or an `entrypoint` that exits with a profile, and states it; the requirement is: built by plain `docker compose build`, absent from `docker compose ps -a` after `up`).
- `titration` receives `AnalysisRuntime__Image` and `TransformRuntime__Image` explicitly set to those two names, so the coupling is visible in one file.
- `.env.example` gains `DOCKER_GID` with its comment; `compose.yaml` gains a comment saying why the socket is there (ADR 0019: the service runs analyses in isolated containers it starts itself) and that this is root-equivalent on the host, as python-runtime's file says of its own socket.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given `.env` filled including `DOCKER_GID`, when `docker compose build` runs, then `docker image ls` lists `titration-analysis-runtime:1` and `titration-transform-runtime:1`.
2. When `docker compose up -d --wait` runs, then `docker compose ps -a` lists no `analysis-runtime` or `transform-runtime` container, and the five core services are healthy.
3. `docker compose exec -T titration docker run --rm titration-analysis-runtime:1 python3 --version` prints `Python 3.14.`.
4. `docker compose exec -T titration id -u` prints a non-zero id (the service did not become root to reach the socket).
5. `GET /api/titration/health` through the web still answers 200 with `"database":"ready"`.
6. Given an `.env` without `DOCKER_GID`, `docker compose config -q` fails naming `DOCKER_GID`.

## Constraints

- No change to the two runtime Dockerfiles or to `services/titration/.dockerignore`; they are built exactly as their READMEs say.
- No change to the service's code or defaults.
- The socket is mounted only into `titration`; no other service gets it.
- Follow the existing structure of `compose.yaml`; do not introduce a new tool.

## Out of scope

- Running a full analysis (ticket 03 provides the data; the epic's scenario S5 covers it).
- The external python-runtime service (ADR 0022).

## Definition of done

- Acceptance statements 1 to 6 hold on Docker with Linux containers.
- `docker compose config -q` passes with a filled `.env`.
- No TODO; every comment says why.
- Nothing committed; the report lists the files touched and the build-only mechanism chosen.
