# Ticket 02 · titration image

Feature: `ci-release-compose` · Epic: `01-service-images` · Size: M · Depends on: `01-service-images/01-adr-and-repo-texts`

## Read first

- `AGENTS.md` (rules 2, 5, 7, 12, 13, 14)
- `.agents/skills/backend/SKILL.md`
- `docs/decisions/0023-ci-release-and-compose-stack.md` (image naming, labels, non-root)
- `services/titration/README.md` (ports, `/health`, configuration keys, the Documents path)
- `services/titration/Titration.Infrastructure/Analyses/README.md` and `services/titration/Titration.Infrastructure/Transforms/Runtime/ContainerProcess.cs` (the service launches runtime containers with the `docker` CLI; `AnalysisRuntime__Engine` and `TransformRuntime__Engine` default to `docker`)
- `services/titration/Titration.Infrastructure/Titration.Infrastructure.csproj` (embeds `packages/ui/schemas/chart-spec.v1.json` and `packages/titration-transforms/pyproject.toml`; references `services/ServiceDefaults`), which is why the build context is the repository root
- `services/titration/.dockerignore` (today's ignore file for the two runtime images; it does not apply to a root context)
- `services/titration/Titration.Api/Properties/launchSettings.json` (port 5162)

## Requirement

`services/titration/Dockerfile` builds the product service into the image `titration/titration:<version>` from the repository root: `docker build -f services/titration/Dockerfile --build-arg VERSION=<v> --build-arg REVISION=<sha> -t titration/titration:<v> .`. A multi-stage build: the .NET 10 SDK publishes `Titration.Api` in Release; the final stage is the pinned ASP.NET 10 runtime image (exact tag, not a floating major) with the Docker CLI installed (the service launches the analysis and transform runtime containers with `docker run`; it needs the client only, the daemon comes from the host's socket at run time), running as a non-root user, listening on port 5162, with `Documents__Path` defaulting to `/data/documents` on a declared volume.

The image carries the OCI labels `org.opencontainers.image.title`, `.version` (the `VERSION` build arg, default `dev`), `.revision` (the `REVISION` build arg, default `unknown`) and `.source` (the repository URL). Files that must not enter the build context (bin, obj, node_modules, dist, `.claude`, `.env*`, Terraform state) are excluded by a Dockerfile-specific ignore file beside the Dockerfile (`services/titration/Dockerfile.dockerignore`), not by a new root file.

`GET /health` answers HTTP 200 with `"service":"titration"` whether or not PostgreSQL and HFS are reachable (the service already keeps `status: "ok"` and reports each dependency as `ready` or `unavailable`).

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given the worktree root, when `docker build -f services/titration/Dockerfile --build-arg VERSION=0.0.0-test --build-arg REVISION=abc1234 -t titration/titration:test .` runs, then it exits 0.
2. Given the image, when it runs with port 5162 published and no environment, then `GET http://localhost:5162/health` answers 200 within 60 seconds with a JSON body containing `"service":"titration"` and `"database":"unavailable"`.
3. Given the image, when `docker run --rm --entrypoint docker titration/titration:test --version` runs, then it prints a line starting with `Docker version`.
4. Given the image, when `docker inspect` prints `.Config.User`, then it is neither empty nor `root` nor `0`.
5. Given the image, when `docker inspect` prints the label `org.opencontainers.image.version`, then it is `0.0.0-test`; `org.opencontainers.image.revision` is `abc1234`.
6. `git status --short` shows no new file in the repository root.

## Constraints

- Base images pinned to an exact tag (for example `mcr.microsoft.com/dotnet/aspnet:10.0.<patch>-noble-chiseled` is not usable because the Docker CLI must be installed; pick a pinned Debian-based tag and say which in the report).
- The final stage also installs `curl`: the Compose healthchecks of epic 02 probe `/health` from inside the container, and the ASP.NET runtime image ships no HTTP client.
- No secret, connection string, URL or port literal beyond the service's own listening port; configuration comes from the environment at run time (backend skill).
- The container logs to stdout/stderr; nothing is written outside `/data` and `/tmp`.
- Keep `services/titration/.dockerignore` as it is: the runtime images are built from `services/titration` and still use it.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Any Compose file, the Docker socket mount or the runtime images themselves (epic 02).
- Changing the service's code, ports, health payload or configuration keys.
- A CI job that builds the image (epic 03).

## Definition of done

- Acceptance statements 1 to 6 hold on Docker with Linux containers.
- `pnpm --filter @titration/titration check` is still green (the Dockerfile adds no code).
- No dead code, no commented-out instructions, no TODO, no comment that repeats the instruction.
- Nothing committed; the report lists the files touched and the base image tags chosen.
