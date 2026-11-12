# Ticket 03 · Packages workflow

Feature: `ci-cleanup` · Epic: `01-ci-by-area` · Size: S · Depends on: `01-ci-by-area/01-web-workflow-and-setup-action`

## Read first

- `AGENTS.md` (rules 1, 2, 3, 8, 13, 15)
- `.github/workflows/web.yml` and `.github/actions/setup/action.yml`
- `git show origin/main:.github/workflows/ci.yml` (the former `test-transforms` job: uv setup and `pnpm --filter @titration/titration-transforms test`; the `@titration/fhir-load` filter of `test-node`)
- `packages/titration-transforms/README.md` and `packages/fhir-load/README.md` (how each is tested)

## Requirement

`.github/workflows/packages.yml`, `name: Packages`, same triggers, permissions, concurrency (`packages-${{ github.ref }}`) and runner as `web.yml`:

- `check`: checkout, `setup` with `uv: true` (and `dotnet` only if the filtered check needs it; today it does not), then `pnpm turbo run check build` filtered to `@titration/fhir-load` and `@titration/titration-transforms`.
- `fhir-load` (`needs: check`): `pnpm turbo run test --filter=@titration/fhir-load`.
- `transforms` (`needs: check`): `setup` with `uv: true`, then `pnpm --filter @titration/titration-transforms test`.
- `ci` (`needs: [check, fhir-load, transforms]`, `if: always()`): the summary pattern.

## Acceptance

1. Given the branch is pushed, when the push finishes, then the pull request's checks list has `Packages / ci`.
2. Given the Packages run, when it finishes, then `check`, `fhir-load`, `transforms` and `ci` are green, with `check` first and `ci` last.
3. Every job uses `./.github/actions/setup`; every third-party action is SHA-pinned with a version comment.

## Constraints

- `@helios/ui` belongs to Web, not here.
- Job names are fixed vocabulary: `check`, `fhir-load`, `transforms`, `ci`.
- English only; no attribution trailers.

## Out of scope

- Any change under `packages/`.

## Definition of done

- `packages.yml` parses as YAML.
- `git status --short` lists only `.github/workflows/packages.yml`.
- Nothing committed; the report lists the files touched.
