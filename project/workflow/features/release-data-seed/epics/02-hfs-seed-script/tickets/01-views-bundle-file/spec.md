# Ticket 01 · The committed views Bundle

Feature: `release-data-seed` · Epic: `02-hfs-seed-script` · Size: M · Depends on: `01-fhir-load-leaves-the-deployment/01-compose-without-sample`

## Read first

- `AGENTS.md` (rules 2, 3, 5, 7, 13, 15)
- `.agents/skills/repo-hygiene/SKILL.md`
- `.claude/workflow/features/release-data-seed/brief.md` (decision 7, pending row 152)
- `packages/fhir-load/README.md`, `packages/fhir-load/package.json`
- `packages/fhir-load/src/cli.ts`, `packages/fhir-load/src/generate.ts` (`VIEWS_FILE`, how `generate` writes `01-views.json`)
- `packages/fhir-load/src/views.ts` (`viewsBundle()`), `packages/fhir-load/src/views.test.ts`
- `docs/decisions/0024-synthea-fixtures-committed-modules.md` (decision 3: a committed generated file is checked against its source on every `check`/`test`)
- `docs/design/modules/10-explore/brief.md`, the paragraph "How the three fit together" (Titration's own definitions ship with each release, read-only)

## Requirement

The seed step needs the views Bundle as a plain file next to it, because the seed runs in a curl image with no Node. `infra/compose/seed/views.json` holds exactly the transaction Bundle `viewsBundle()` produces (six ViewDefinitions and the `sql-view` Library `pending_at_discharge`, every entry a `PUT` with a fixed id), pretty-printed with two spaces and a final newline so reviews can read it. `@titration/fhir-load` gains a `views <file>` command (and the package script `views`) that writes that file, and a test that reads the committed file and fails with a message naming the file and the command when it differs from `viewsBundle()`. `packages.yml` already runs the package's tests on every pull request, so the file cannot drift (same approach as ADR 0024). `generate` keeps writing `01-views.json` for Aspire and manual loads; the two outputs are the same Bundle.

## Acceptance

1. Given the worktree, when `pnpm --filter @titration/fhir-load test` runs, then it is green and its output names a test about the committed seed views file.
2. Given `infra/compose/seed/views.json`, then it parses as JSON, has `"resourceType": "Bundle"` and `"type": "transaction"`, exactly 7 entries, of which 6 have `"resourceType": "ViewDefinition"` and 1 has `"resourceType": "Library"`, and every entry's `request.method` is `PUT`.
3. Given one character changed inside a `"name"` value of the committed file, when the tests run, then exactly one test fails and its message contains `infra/compose/seed/views.json` and `pnpm --filter @titration/fhir-load views`.
4. Given the changed file, when `pnpm --filter @titration/fhir-load views ../../infra/compose/seed/views.json` runs, then `git diff --stat infra/compose/seed/views.json` prints nothing and the tests are green again.
5. `pnpm --filter @titration/fhir-load check` is green; `pnpm --filter @titration/fhir-load generate --out <tmp>` still writes `01-views.json` and `02-northgate-tpad.json`, and `01-views.json` parsed equals the committed file parsed.
6. `packages/fhir-load/README.md` documents the `views` command in one sentence and says where the file is used (the Compose seed, epic 02 ticket 02).

## Constraints

- The committed file is generated output and is the one exception to rule 5 that ADR 0024 already allows for checked generated files; the test is what makes it allowed. Say so in one sentence in the README.
- The test resolves the file relative to the package (`../../infra/compose/seed/views.json`), never from the current working directory, so it passes from the root and from the package.
- No new dependency; TypeScript run directly on Node as the package already does; vitest for the test.
- English only; no file in the repo root; the seed folder is `infra/compose/seed/` (rule 7, repo-hygiene skill).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The load script and the Compose service: tickets 02 and 03.
- Changing the views themselves or their ids: they are what Analysis reads (`HfsViewCatalog`); any change there is a design question.
- Deleting `generate`'s `01-views.json`: Aspire and manual loads still use it.

## Definition of done

- Acceptance 1 to 6 hold; the report quotes the failing message of acceptance 3.
- `pnpm --filter @titration/fhir-load check` and `pnpm --filter @titration/fhir-load test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched and the file added.
