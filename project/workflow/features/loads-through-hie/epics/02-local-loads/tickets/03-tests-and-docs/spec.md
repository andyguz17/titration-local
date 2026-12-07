# Ticket 03 · Nothing else loads HFS directly

Feature: `loads-through-hie` · Epic: `02-local-loads` · Size: M · Depends on: `02-local-loads/02-load-through-hie`

## Read first

- `AGENTS.md` (rules 2, 3, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/loads-through-hie/brief.md`
- `services/titration/Titration.Tests/Hfs/HfsViewsIntegrationTests.cs` (near line 324: runs the cli's generate and load against a test HFS container), `services/titration/Titration.Tests/Analyses/RunFailureReasonsIntegrationTests.cs`, `services/titration/Titration.Tests/TestContainers.cs`
- `services/titration/README.md` (lines near 94, 100, 108 name fhir-load)
- `docs/testing/MANUAL_TESTING_MATRIX.md` (T1 near line 26; lines 145-165)
- `README.md`, `AGENTS.md` and `packages/README.md` rows for `fhir-load`
- `.github/workflows/ci.yml` (the `packages` filter and the fhir-load job)

## Requirement

Every consumer of the removed direct load follows ticket 02. titration's integration tests, which start a throwaway HFS with no engine, publish their own fixture (the package's sample and view definitions) to that HFS from the test project; that is test setup, not a load of hospital data, and it is the only place left that posts resources to an HFS. The manual testing matrix and the READMEs tell a person to load the sample with `fhir-load load` through HIE, and say that a local stack starts with no views.

## Acceptance

Observable statements; the validator checks them from the outside.

1. titration's integration tests that need a loaded HFS pass without calling the package's `load` command.
2. `docs/testing/MANUAL_TESTING_MATRIX.md` T1 loads the sample with `pnpm --filter @titration/fhir-load load` and no step posts to HFS or passes `--url $HFS`; the optional TPAD step no longer posts `$bulk-submit` to HFS by hand (it points to the deploy seed or to an HIE S3 source).
3. No README or doc outside `docs/decisions/` and the dated history lines tells anyone to run `fhir-load load` with `--url` or `--organization`.
4. CI still runs the fhir-load check and tests, and the titration tests, with the same filters or tighter ones.

## Constraints

- The tests keep their coverage: same views, same data, same assertions; only how the fixture reaches the test HFS changes. Say in the report how the fixture is published and where the view definitions are read from.
- ADRs and `docs/decisions/README.md` are amended by ticket `03-deploy-seed/03-docs`, not here; `docs/testing/TPAD_V*_CHARTS_AND_PROMPTS.md` too.
- Do not delete the 34 view definitions (briefing decision 5: they stay as test material).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The seed and its views files (epic 03).
- Rewriting tests that do not load data.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check`, `pnpm --filter @titration/titration test` and `pnpm --filter @titration/fhir-load test` is green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
