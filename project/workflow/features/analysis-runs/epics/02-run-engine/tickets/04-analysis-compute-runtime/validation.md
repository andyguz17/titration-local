# Validation 04 · The analysis compute runtime

Feature: `analysis-runs` · Epic: `02-run-engine` · Ticket: `04-analysis-compute-runtime`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-runs`.

```sh
pnpm install --frozen-lockfile
docker build -t titration-analysis-runtime:1 -f services/titration/Titration.Infrastructure/Analyses/Runtime/Dockerfile services/titration
```

Ready when: `docker image inspect titration-analysis-runtime:1` exits 0.

## Preconditions

- Docker Desktop is running with Linux containers. If `docker info` does not show `Cgroup Version: 2`, report `step 0: cgroup v2 not available` (the runtime is qualified for Linux Docker with cgroup v2 only).
- `services/titration/Titration.Infrastructure/Analyses/README.md` exists. If not, report `step 0: runtime README missing`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open `services/titration/Titration.Infrastructure/Analyses/README.md` | Documents the build command of Setup, the `AnalysisRuntime` options with their defaults (deadline 600 s, memory 1024 MiB, slots 2), and a table of the binding: `ctx.read`, `ctx.param`, `ctx.output`, `output` with the four kinds table, measures, value, chart; names pandas with a pinned version |
| 2 | `docker run --rm titration-analysis-runtime:1 python -c "import pandas; print(pandas.__version__)"` | Prints the version named in the README |
| 3 | `docker run --rm titration-analysis-runtime:1 id -u` | `65532` |
| 4 | `pnpm --filter @titration/titration test -- --filter "FullyQualifiedName~AnalysisExecutionConformance"` (or the equivalent filter the README names for the conformance suite) | Exit 0; the output lists at least 8 passed tests and 0 failed |
| 5 | `pnpm --filter @titration/titration test -- --filter "FullyQualifiedName~ContainerAnalysisCompute"` | Exit 0; includes a passing test whose name mentions timeout and one whose name mentions missing image |
| 6 | `docker ps -a --filter "ancestor=titration-analysis-runtime:1" --format "{{.ID}}"` after step 5 | Prints nothing (no container left behind) |
| 7 | Inside `services/titration`: `dotnet test -nologo --filter "FullyQualifiedName~Transforms&FullyQualifiedName!~ContainerExecutionTests&FullyQualifiedName!~WorkbenchIntegrationTests&FullyQualifiedName!~ExecutionFailureTests"` (those three classes need Linux cgroup v2 and failed on Windows before this feature) | Exit 0 (the Transforms runtime still passes) |
| 8 | `pnpm --filter @titration/titration check` and `dotnet test -nologo --filter "FullyQualifiedName!~Transforms"` run inside `services/titration` (the Transforms container tests need Linux cgroup v2 and failed on Windows before this feature; excluded here on the person's instruction) | Both exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker container prune -f --filter "label=titration.runtime"
```
