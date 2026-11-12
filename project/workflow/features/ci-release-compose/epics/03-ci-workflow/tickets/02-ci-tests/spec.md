# Ticket 02 · ci.yml: the test jobs

Feature: `ci-release-compose` · Epic: `03-ci-workflow` · Size: L · Depends on: `03-ci-workflow/01-ci-check-and-build`

## Read first

- `AGENTS.md` (rules 5, 12, 15, 17)
- `.agents/skills/pre-push/SKILL.md` ("never skip a failing test")
- `.github/workflows/ci.yml` as left by ticket 01 (the toolchain steps to repeat or factor)
- `services/titration/README.md` (tests need Docker: `postgres:17-alpine`, `ghcr.io/heliossoftware/hfs:0.2.5`, Node for the HFS views test, and the two runtime images, which fail rather than skip when absent), `services/titration/Titration.Infrastructure/Analyses/README.md` and the Transforms runtime Dockerfile header (the exact `docker build` commands for `titration-analysis-runtime:1` and `titration-transform-runtime:1`)
- `services/ingest/README.md` (tests need Docker: PostgreSQL and SQL Server images, and `python3`; the Linux-only tests)
- `services/mcp/README.md`, `services/assistant/README.md` (unit tests only in `pnpm test`), `packages/titration-transforms/README.md` (uv), `packages/fhir-load/README.md`, `packages/ui/package.json`, `apps/web/package.json`, `apps/mvp/package.json`
- Per-workspace `turbo.json` files (dotnet tasks are `cache: false`; `test` depends on `^build`)

## Requirement

`ci.yml` gains five test jobs, each on `ubuntu-24.04` with its own `timeout-minutes` (60 for titration and ingest, 30 for the others), each installing the toolchains the way ticket 01 does and running `pnpm install --frozen-lockfile` first, all independent of `check-and-build` (they start in parallel; a failure in one never skips another):

- `test-node`: `pnpm --filter @titration/web --filter @helios/ui --filter @titration/fhir-load --filter @titration/assistant test` (Turborepo builds titration first for the web's generated client, hence the SDK) and `pnpm --filter titration-mvp check` (rule 17).
- `test-transforms`: `pnpm --filter @titration/titration-transforms test`.
- `test-titration`: builds the two runtime images with the exact commands their READMEs give, then `pnpm --filter @titration/titration test`. Docker is the runner's own; the tests pull `postgres:17-alpine` and the HFS image themselves.
- `test-ingest`: `pnpm --filter @titration/ingest test` (`python3` is on the runner; the SQL Server image is pulled by the tests).
- `test-mcp`: `pnpm --filter @titration/mcp test`.

titration and ingest run in separate jobs on purpose: their tests contend on PostgreSQL when run side by side on one machine. Each .NET job uploads its `*.trx` test results as an artifact `if: failure()` (named after the job) so a red run can be read without re-running. No `continue-on-error`, no test filter that excludes a test, no `--skip`.

**If a test is red on Linux**, the implementer reports the test name, the first assertion line and whether the cause is the CI environment (a missing tool, a path, a port) or the product. An environment cause is fixed in this ticket (install the tool, set the variable). A product cause is **not** fixed here: the implementer stops and reports; the orchestrator pauses the ticket for the person (`.claude/workflow/README.md`: three failures or a design question stop the loop; this is a person's call).

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given the branch pushed with the draft pull request open, when the latest CI run completes, then `gh run view --json jobs` lists `test-node`, `test-transforms`, `test-titration`, `test-ingest`, `test-mcp`, each with conclusion `success`, beside `check-and-build`.
2. The `test-titration` log contains `docker build` lines for both `titration-analysis-runtime:1` and `titration-transform-runtime:1` before the test step, and a `Passed!` (or the dotnet test summary line) with `Failed: 0`.
3. The `test-ingest` log ends its test step with `Failed: 0`.
4. `grep -c "continue-on-error" .github/workflows/ci.yml` prints `0`; `grep -c -E "\-\-skip|--filter.*FullyQualifiedName!" .github/workflows/ci.yml` prints `0`.
5. `grep -c "upload-artifact" .github/workflows/ci.yml` prints `3` or more (one per .NET job) and each is guarded by `if: failure()`.
6. The jobs do not declare `needs: check-and-build` (they run in parallel): `grep -c "needs:" .github/workflows/ci.yml` prints `0` for this ticket's jobs.

## Constraints

- Standard runners; Docker as the runner provides it; no `DOCKER_HOST`.
- No test is skipped, filtered or marked flaky. A retry of a whole job is a person's click, never a loop in the workflow.
- Logs: no secret. The tests use fictional data only (`packages/fhir-load`), so no protected health information can appear.
- English comments that say why (for example why titration and ingest are separate jobs).

## Out of scope

- Image, Compose, Terraform and artboard jobs (ticket 03).
- Fixing a product bug a red test reveals (reported, then the person decides).
- Code coverage, test sharding, caching of Docker images.

## Definition of done

- Acceptance statements 1 to 6 hold on GitHub.
- The run time of the slowest job is reported (so the person knows the CI budget).
- No TODO, no commented-out step.
- Nothing committed; the report lists the files touched and any environment fix made for a red test, with the test's name.
