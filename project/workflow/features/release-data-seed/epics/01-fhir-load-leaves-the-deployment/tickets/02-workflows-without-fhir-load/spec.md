# Ticket 02 · Workflows without fhir-load

Feature: `release-data-seed` · Epic: `01-fhir-load-leaves-the-deployment` · Size: S · Depends on: `01-fhir-load-leaves-the-deployment/01-compose-without-sample`

## Read first

- `AGENTS.md` (rules 2, 3, 13, 16)
- `.claude/workflow/features/release-data-seed/brief.md` (decisions 1, 2, 4)
- `.github/workflows/images.yml` (the `image` matrix; the `compose` job's "No image is latest" step, which passes `--profile sample`)
- `.github/workflows/release.yml` (the `images` matrix; the `release` job's notes text; the `deploy` job: `SEED_SAMPLES` env, the `.env` block, the `down -v` line, `PROFILES`)
- `.github/actions/build-image/action.yml` (the `port` input and the `--help` branch of the smoke test)
- `docs/decisions/0023-ci-release-and-compose-stack.md`, `docs/decisions/0025-release-deploys-to-titration-heliossoftware.md`

## Requirement

CI and the release build and ship five service images: `titration`, `ingest`, `web`, `assistant`, `mcp`. `fhir-load` leaves both matrices. The `compose` job of `images.yml` checks the stack with `--profile assistant` only. The release's `deploy` job no longer knows a sample: the `SEED_SAMPLES` environment variable, its comment, its `.env` line and the `--profile sample` additions to `down -v` and to `PROFILES` disappear, and `PROFILES` is the constant `--profile assistant`. The `FRESH_DEPLOY` variable and its `down -v` behaviour stay exactly as they are (ADR 0025 amendment of 2026-10-30). The `build-image` action's smoke test always calls `/health`: the `port` input is required and the `--help` branch for a command-line image is removed, because no such image exists any more. The release notes text written by the `release` job, if it counts images or assets, says five images and fourteen files.

## Acceptance

1. `grep -n "fhir-load" .github/workflows/images.yml .github/workflows/release.yml .github/actions/*/action.yml` prints nothing. `packages.yml` keeps its `fhir-load` check and test jobs: the package stays for development and CI (brief decision 1).
2. In `images.yml` and in `release.yml`, the `include:` list of the image matrix has exactly five entries, named `titration`, `ingest`, `web`, `assistant`, `mcp`, and every entry has a non-empty `port`.
3. `grep -n "sample\|SEED_SAMPLES" .github/workflows/*.yml` prints nothing.
4. In `release.yml`, the `deploy` job still has `FRESH_DEPLOY` with default `'true'` and the `down -v --remove-orphans` line under `if [ "$FRESH_DEPLOY" = "true" ]`, now with `--profile assistant` only.
5. `.github/actions/build-image/action.yml` has no `--help` and its `port` input is `required: true`.
6. Every workflow file is still valid YAML: `node -e "require('node:fs').readdirSync('.github/workflows').forEach(f=>JSON.stringify(require('yaml').parse(require('node:fs').readFileSync('.github/workflows/'+f,'utf8'))))"` exits 0 (`yaml` is already in the root `node_modules`; if it is not, say so in the report and use `python -c "import yaml,sys; ..."` with PyYAML, which the repo requires).

## Constraints

- Do not change the `runtimes`, `bundle` or `release` jobs beyond the counted words; do not change the deploy's order of steps: that is epic 03.
- Keep the header comment of each workflow truthful (they name the required checks and what they build).
- English only; keep the workflows' existing style (pinned action SHAs with version comments).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Starting `postgres` and `hfs` before the seed, the seed call, `timeout-minutes`: epic 03.
- RELEASING.md, infra READMEs, the release skill, ADRs: ticket 03 and epic 03.

## Definition of done

- Acceptance 1 to 6 hold; the report quotes the five matrix names from each workflow.
- No dead code, no commented-out code, no TODOs, no comment that describes removed behaviour.
- Nothing committed; the report lists the files touched.
