# Ticket 01 · Declared build dependencies

Feature: `ci-cleanup` · Epic: `02-ingest-green` · Size: M · Depends on: `01-ci-by-area/02-services-workflow`

## Read first

- `AGENTS.md` (rules 1, 2, 3, 13, 15)
- `.agents/skills/backend/SKILL.md` (investigate first; existing tests)
- `services/ingest/Ingest.Tests/ExecutionAuthority/TitrationAuthorityContractTests.cs` (lines 19-30: reads `services/titration/openapi/titration_internal.json`, "produced by building Titration.Api")
- `services/ingest/Ingest.Tests/Identity/IdentityHarnessSmokeTests.cs` (lines 10-24: needs `Ingest.IdentityHarness/bin/<configuration>/<tfm>/Ingest.IdentityHarness.dll`)
- `services/titration/Titration.Api/Titration.Api.csproj` (lines 4-14: the OpenAPI documents are written at build time into `../openapi`, git-ignored)
- `services/ingest/package.json`, `services/ingest/turbo.json`, `services/titration/package.json`, root `turbo.json` (`test` and `check` depend on `^build`)
- `services/ingest/Ingest.Tests/Ingest.Tests.csproj` and `services/ingest/Ingest.slnx`

## Requirement

Two prerequisites that today exist only on machines that happened to build everything become declared, so that any clone and CI build them before the ingest tests run:

1. The ingest workspace declares that its tests need titration's build. After the change, `pnpm turbo run test --filter=@titration/ingest` (and `check`) builds `@titration/titration` first, which writes `services/titration/openapi/titration_internal.json`. The natural place is a workspace dependency of `services/ingest/package.json` on `@titration/titration`; use it unless the repo's turbo configuration offers something more precise, and say which in the report.
2. The ingest test project builds the identity harness it launches: `dotnet test services/ingest/Ingest.Tests` (which is what `pnpm --filter @titration/ingest test` runs) produces `Ingest.IdentityHarness.dll` under `services/ingest/Ingest.IdentityHarness/bin/<configuration>/<tfm>/`. The natural .NET way is a `ProjectReference` from `Ingest.Tests.csproj` to the harness project with `ReferenceOutputAssembly="false"`; use it unless a cleaner mechanism exists in the solution, and say which in the report.

The three tests involved (`TitrationAuthorityContractTests` ×2, `IdentityHarnessSmokeTests`) do not change.

## Acceptance

1. Given `services/titration/openapi/` deleted, when `pnpm turbo run build --filter=@titration/ingest` runs from the repo root, then `services/titration/openapi/titration_internal.json` exists afterwards.
2. Given `services/ingest/Ingest.IdentityHarness/bin/` deleted, when `dotnet build services/ingest/Ingest.Tests` runs, then `Ingest.IdentityHarness.dll` exists under `services/ingest/Ingest.IdentityHarness/bin/`.
3. Given both prerequisites rebuilt, when `dotnet test services/ingest/Ingest.Tests --filter "FullyQualifiedName~TitrationAuthorityContractTests"` runs, then both tests pass.
4. Given the Services run on the pull request (after ticket 02/02), when `ingest` finishes, then no test named `TitrationAuthorityContractTests` or `IdentityHarnessSmokeTests` fails.

## Constraints

- No build step added to any workflow YAML: the dependency lives in the code (briefing decision 4).
- No generated file committed (`services/*/openapi/` stays git-ignored, rule 5).
- Keep the titration build quiet (`-v q`), as the scripts already are.
- English only; no attribution trailers.

## Out of scope

- The HFS launcher test (ticket 02/02).
- Changing what the three tests assert.
- Windows-only failures of other ingest tests (Docker fixtures): pre-existing on `main`.

## Definition of done

- `pnpm --filter @titration/ingest check` is green.
- `dotnet test services/ingest/Ingest.Tests --filter "FullyQualifiedName~TitrationAuthorityContractTests"` passes locally after deleting `services/titration/openapi/` and rebuilding.
- `git status --short` lists only `services/ingest/package.json` (and `pnpm-lock.yaml` if the workspace dependency changes it) and `services/ingest/Ingest.Tests/Ingest.Tests.csproj`, or the alternatives the report names.
- Nothing committed; the report lists the files touched.
