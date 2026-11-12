# Ticket 01 · The code tools environment and its runner

Feature: `code-editor-assist` · Epic: `02-code-service-format` · Size: L · Depends on: `01-design-fold/01-code-service-adr`

## Read first

- `AGENTS.md` (rules 1, 2, 3, 4, 8, 9, 10, 11, 12, 13, 15, 19)
- `.agents/skills/backend/SKILL.md` ("Before changing anything", "Shape of a service", ".NET")
- `.agents/skills/aspire-apphost/SKILL.md`
- `docs/decisions/` the ADR "Code service" written by ticket `01-design-fold/01-code-service-adr`
- `/home/andres/Helios/titration/.claude/workflow/features/code-editor-assist/brief.md` (decisions 1-20)
- `services/titration/Titration.Infrastructure/Analyses/Runtime/` (`pyproject.toml`, `uv.lock`, `AnalysisRuntimeOptions.cs`, `AnalysisRuntimeProbe.cs`) and `services/titration/Titration.Infrastructure/Analyses/README.md`: the pattern to mirror, never to share
- `services/titration/Dockerfile` (the `analysis` stage), `apphost/apphost.cs` (the `analysis-environment` resource), `services/titration/prepare_runtime_tests.py` and the `test` script of `services/titration/package.json`
- `.github/workflows/ci.yml` (`changes` filters) and `.github/actions/setup/action.yml` (uv cache key)
- `services/titration/Titration.Infrastructure/InfrastructureServiceCollectionExtensions.cs`

## Requirement

Give the titration service a code tools environment of its own and a way to run its tools. A folder `services/titration/Titration.Infrastructure/CodeTools/` holds a `pyproject.toml` and a `uv.lock` that pin, with `==` and hashes, exactly two packages and their dependencies: `ruff` and `sqlparse` (latest releases at the time of writing). It becomes a second environment, never the analysis one: its own stage in the Dockerfile copied to `/opt/code-tools` in the final image, its own Aspire resource `code-tools-environment` that titration waits for, its own preparation for the tests, its own entries in the CI path filter and the uv cache key. A typed options section `CodeTools` (`Python`, `Ruff`, `TimeoutSeconds` default 10, `Slots` default 4, `MaxCodeKiB` default 128, `CatalogCacheSeconds` default 30) is bound and validated at start. An application port `ICodeTools` (in `Titration.Application/Code/`) offers `RunRuff(arguments, stdin)` and `RunPython(module or script, stdin)` returning exit code, stdout and stderr; its infrastructure adapter starts a child process, feeds stdin, enforces the timeout by killing the process tree, and bounds concurrency with its own slots. A start-up probe logs one warning when a tool is missing; a missing tool makes a call answer `Unavailable`, never an exception. Document the environment in a `README.md` in that folder.

## Acceptance

1. `uv sync --frozen` in `services/titration/Titration.Infrastructure/CodeTools/` succeeds and its lock lists `ruff` and `sqlparse` and neither `pandas` nor `numpy`.
2. The analysis environment files (`Analyses/Runtime/pyproject.toml`, `uv.lock`) are unchanged.
3. The image builds and contains `/opt/code-tools/venv/bin/ruff` and `/opt/code-tools/venv/bin/python`; `ruff --version` runs in it.
4. With the stack up, the titration log shows no warning about missing code tools.
5. Unit tests cover: a tool that answers, a tool that exceeds the timeout (the call ends within the timeout plus the cleanup and reports a timeout), a missing tool (Unavailable), and that more concurrent calls than `Slots` wait instead of failing.
6. A change to `CodeTools/uv.lock` selects the titration area in CI (the path is in the `changes` filter).

## Constraints

- Independent of the analysis runtime: no shared lock, venv, options section, slots or `LimitedProcess` use (ADR "Code service").
- The code text passes through stdin, never through a command line argument or a file that outlives the call, and is never logged.
- Tests are deterministic: no wall-clock assertions beyond the configured timeout; platform-specific tests skip with a reason (issue #65).
- Linux is the target; Windows is only a dev box.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency beyond the ones this spec names without stating it in the report.

## Out of scope

- Any formatting or problem logic (ticket 02 and epic 06).
- A health field for the code tools.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass (`pnpm --filter @titration/titration test`, or the workspace's own test script as its `package.json` names it).
- The service builds and its OpenAPI document regenerates; `pnpm --filter @titration/web check` is green when the contract changed.
- Structured logs with ids, no protected health information, no secrets; the code text is never logged.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
