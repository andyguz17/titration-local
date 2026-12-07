# Ticket 02 · The generic views leave the seed

Feature: `loads-through-hie` · Epic: `03-deploy-seed` · Size: M · Depends on: `03-deploy-seed/01-seed-through-hie`, `02-local-loads/03-tests-and-docs`

## Read first

- `AGENTS.md` (rules 2, 3, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/loads-through-hie/brief.md`
- `infra/compose/seed/load.sh`, `infra/compose/seed/views.json`, `views.tsv`, `infra/compose/compose.yaml` (service `seed`)
- `packages/fhir-load/src/cli.ts` (`views`), `views.ts`, `seedViews.test.ts`, `views.test.ts`, `packages/fhir-load/README.md` ("The views")
- `.github/workflows/ci.yml` (lines near 95-105 and 213-224), `.github/workflows/release.yml` (line near 110 copies `compose/seed` into the bundle)
- `docs/decisions/0032-generic-views-no-single-analysis.md`, `docs/decisions/0037-views-made-by-the-assistant.md` point 8

## Requirement

No stack is given views any more: the deploy seed publishes none, as the local load already does not, and the Assistant makes the views it needs everywhere (briefing decision 5, which ends ADR 0037 point 8). The seed loses its views Bundle, its index and every check of a view; the package loses the `views` command and the test that kept the committed seed files equal to the package. The 34 view definitions stay in the package as test material for titration's integration tests and are marked as such where they are defined and in the README.

## Acceptance

Observable statements; the validator checks them from the outside.

1. `infra/compose/seed/` holds `load.sh` and nothing about views; the seed's log has no line about views; after a seed HFS holds no ViewDefinition and no Library.
2. The `fhir-load` usage names no `views` command, and `pnpm --filter @titration/fhir-load views x` is refused with the usage line.
3. The package's tests and titration's integration tests still pass; the definitions' own tests (`views.test.ts`) stay.
4. CI's filters and jobs name nothing that no longer exists; the release bundle still carries `compose/seed`.
5. `packages/fhir-load/README.md` says the views are test material that no stack loads, and keeps the convention text ADR 0037 cites.

## Constraints

- Do not delete the view definitions or weaken the integration tests that use them.
- `SEED_VIEWS_FILE` and `SEED_VIEWS_INDEX` go from the script, `compose.yaml`, `.env.example` and the README's variable list.
- ADRs, RELEASING.md and the TPAD testing pages are ticket 03.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Changing what the Assistant is told about views.
- The hosted site's existing data (everything stored is wiped on deploy).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/fhir-load check`, `pnpm --filter @titration/fhir-load test`, `pnpm --filter @titration/titration test` and the compose `config -q` check` is green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
