# Ticket 02 · Services workflow

Feature: `ci-cleanup` · Epic: `01-ci-by-area` · Size: M · Depends on: `01-ci-by-area/01-web-workflow-and-setup-action`

## Read first

- `AGENTS.md` (rules 1, 2, 3, 8, 13, 15, 16)
- `.github/workflows/web.yml` and `.github/actions/setup/action.yml` (the pattern to copy)
- `git show origin/main:.github/workflows/ci.yml` (the former `test-titration`, `test-ingest`, `test-mcp` jobs and the assistant filter of `test-node`: their commands, the two `docker build` steps of titration, the trx logger and the trx upload on failure)
- `.agents/skills/pre-push/SKILL.md`

## Requirement

`.github/workflows/services.yml`, `name: Services`, same triggers, permissions, concurrency pattern (`services-${{ github.ref }}`) and runner as `web.yml`:

- `check`: checkout, `setup` with `dotnet: true` and NuGet key globs covering `services/**/*.csproj` and `services/**/Directory.*.props`, then `pnpm turbo run check build` filtered to `@titration/titration`, `@titration/ingest`, `@titration/mcp`, `@titration/assistant`.
- Four test jobs, each `needs: check`, each its own name, each with checkout and `setup` (`dotnet: true` where the workspace is .NET):
  - `titration`: the two `docker build` steps of the runtime images exactly as `ci.yml` had them, then `pnpm turbo run test --filter=@titration/titration -- --logger trx`; timeout 60.
  - `ingest`: `pnpm turbo run test --filter=@titration/ingest -- --logger trx`; timeout 60. It is expected to be red until epic 02 lands; that is not this ticket's problem.
  - `mcp`: `pnpm turbo run test --filter=@titration/mcp -- --logger trx`; timeout 30.
  - `assistant`: `pnpm turbo run test --filter=@titration/assistant`; timeout 30.
  - The three .NET jobs upload their `**/*.trx` as an artifact named after the job when the job fails, as `ci.yml` did.
- `ci` (`needs: [check, titration, ingest, mcp, assistant]`, `if: always()`): the same summary pattern as `web.yml`.

## Acceptance

1. Given the branch is pushed, when the push finishes, then the pull request's checks list has `Services / ci`.
2. Given the Services run, when it is opened, then `check` ran first; `titration`, `ingest`, `mcp` and `assistant` ran after it in parallel; `ci` ran last.
3. Given the Services run, when it finishes, then `titration`, `mcp` and `assistant` are green; `ingest` ran to completion (green or red); `ci` is green only if all four are.
4. Given a deliberate breakage of `check` (a scratch commit with a C# warning-as-error in any service, pushed and then reverted), when the run finishes, then the four test jobs are skipped and `ci` is red.
5. Every job uses `./.github/actions/setup` and no inline toolchain steps; every third-party action is SHA-pinned with a version comment.

## Constraints

- Through turbo (`pnpm turbo run test --filter=...`) for every test job, so that declared dependencies (epic 02) build first; not plain `pnpm --filter ... test`.
- Keep the titration runtime image builds and the trx uploads: they are part of what today passes.
- Job names are fixed vocabulary: `check`, `titration`, `ingest`, `mcp`, `assistant`, `ci`.
- English only; no attribution trailers.

## Out of scope

- Fixing ingest (epic 02).
- Any change to the services' `package.json` or csproj files.

## Definition of done

- `services.yml` parses as YAML.
- `git status --short` lists only `.github/workflows/services.yml`.
- Nothing committed; the report lists the files touched.
