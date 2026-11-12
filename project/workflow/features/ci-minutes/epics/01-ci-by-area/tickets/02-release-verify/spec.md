# Ticket 02 · The release verifies first

Feature: `ci-minutes` · Epic: `01-ci-by-area` · Size: S · Depends on: `01-ci-by-area/01-ci-workflow`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/requests/ci-minutes.md` (decision 3)
- `/home/andres/Helios/titration/.claude/workflow/requests/ci-minutes-reference.patch`, section `.github/workflows/release.yml` (the reference hunk: header comment, `verify` job, `needs`)
- `.github/workflows/release.yml` (current: jobs `images`, `runtimes`, `bundle`, `release`, `deploy`)
- `.github/workflows/ci.yml` (ticket 01: the `workflow_call` input `images`)
- `services/ingest/Ingest.Tests/Host/python_runtime_test.py`, lines 82 to 101 and 226 (the test parses the `runtimes` env, the `bundle` `Package` step and the `deploy` step of `release.yml`)
- `docs/decisions/0025-release-deploys-to-titration-heliossoftware.md` (the deploy job stays as it is)

## Requirement

`release.yml` gets a first job `verify` (`name: verify`) that reuses CI: `uses: ./.github/workflows/ci.yml`, `with: images: false`, `permissions: contents: read` and `pull-requests: read`. The jobs `images`, `runtimes` and `bundle` get `needs: [verify]`; `release` keeps `needs: [images, runtimes, bundle]`; `deploy` keeps `needs: [release]` and its condition `if: ${{ !contains(github.ref_name, '-') }}`. The header comment says that the whole CI runs first on the tagged commit because nothing runs on `main` after a merge, and that a tag with a hyphen is verified and published, never deployed, which makes it the rehearsal of a release. The `runtimes` job's `env:` block, the `bundle` job's `Package` step and the `deploy` job's `Deploy the Compose stack` step keep their indentation and content: `python_runtime_test.py` parses them.

Runtime proof: a pull request never runs `release.yml`. The validation of this ticket checks the file with actionlint and by reading it; the behaviour (verify runs first, image jobs wait, pre-release skips deploy) is proven by the next rehearsal tag of RELEASING step 2, recorded as scenario S4 of the epic. The validation must say so and must not claim the workflow ran.

## Acceptance

1. Given `release.yml`, when actionlint 1.7.7 runs on it, then it reports nothing and exits 0 (a `uses:` of a local reusable workflow with a `with:` input that `ci.yml` declares).
2. Given `release.yml`, when its top-level jobs are listed in file order, then the first is `verify` and the rest are `images`, `runtimes`, `bundle`, `release`, `deploy`.
3. Given the `verify` job, when it is read, then it has `uses: ./.github/workflows/ci.yml`, `images: false` under `with:`, and the permissions `contents: read` and `pull-requests: read`.
4. Given `images`, `runtimes` and `bundle`, when their `needs:` are read, then each is `[verify]`; `release` needs `[images, runtimes, bundle]`; `deploy` needs `[release]` and keeps `!contains(github.ref_name, '-')`.
5. Given the repository root, when `python -I services/ingest/Ingest.Tests/Host/python_runtime_test.py .` runs, then it exits 0.
6. Given the next rehearsal tag (epic S4, outside this ticket's validation), when its run is opened, then `verify` runs first and `deploy` is skipped.

## Constraints

- Nothing else in `release.yml` changes: matrix, smoke, assets, `softprops/action-gh-release` pin, deploy runner and secrets stay.
- `workflow_call` permissions: the caller's `permissions:` on the `verify` job must grant at least what `ci.yml` asks (`contents: read`, `pull-requests: read`).
- actionlint 1.7.7 reports `label "Deploy" is unknown` on the untouched deploy job (`runs-on: [Deploy]`, a self-hosted runner). Fix it by adding `.github/actionlint.yaml` with `self-hosted-runner:` / `labels:` / `- Deploy` (orchestrator decision 2026-11-03, the standard actionlint way to declare a self-hosted label). Do not touch the deploy job. Include that file in the ticket.
- English only; nothing committed by the implementer.

## Out of scope

- Pushing any tag; running the release.
- `ci.yml` (ticket 01) and any `.md` file (epic 02).

## Definition of done

- `go run github.com/rhysd/actionlint/cmd/actionlint@v1.7.7 -no-color .github/workflows/release.yml .github/workflows/ci.yml` prints nothing and exits 0.
- `python -I services/ingest/Ingest.Tests/Host/python_runtime_test.py .` exits 0.
- No commented-out YAML, no TODOs.
- Nothing committed; the report lists the files touched and states that the runtime proof is the next rehearsal tag.
