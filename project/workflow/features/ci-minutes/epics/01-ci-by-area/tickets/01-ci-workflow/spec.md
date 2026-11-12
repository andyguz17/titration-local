# Ticket 01 · One CI workflow by area

Feature: `ci-minutes` · Epic: `01-ci-by-area` · Size: M · Depends on: none

## Read first

- `/home/andres/Helios/titration/.claude/workflow/requests/ci-minutes.md` (the request: problem, decisions 1 to 6)
- `/home/andres/Helios/titration/.claude/workflow/requests/ci-minutes-reference.patch`, section `.github/workflows/ci.yml` (the reference implementation; its `ci.yml` is the specification of this ticket except where this spec says otherwise; do not `git apply` it, write the file)
- `AGENTS.md` (rules 2, 3, 13, 15, 16)
- `.agents/skills/pre-push/SKILL.md` (the commands CI must repeat per area)
- `.github/workflows/web.yml`, `services.yml`, `packages.yml`, `images.yml` (what each area runs today: steps, env, actions, `runs-on`)
- `.github/actions/setup/action.yml`, `.github/actions/build-image/action.yml`
- `services/ingest/Ingest.Tests/Host/python_runtime_test.py`, lines 49 to 101 and 245 (how the test slices a job and its `env:` out of a workflow file)
- `docs/decisions/0023-ci-release-and-compose-stack.md`, sections Decision and Amendment (2026-10-29)

## Requirement

`.github/workflows/ci.yml` exists, named `CI`, and is the only workflow that runs on a pull request. `web.yml`, `services.yml`, `packages.yml` and `images.yml` are deleted. `release.yml` is not touched by this ticket.

Triggers: `pull_request`; `workflow_call` with a boolean input `images` (default `false`); `workflow_dispatch` with the same boolean input `images`, default `false` (briefing 2; the reference has `true` there, this spec overrides it). No `push:` trigger. No `paths:` filter at the trigger level.

Job `changes`: `permissions: pull-requests: read` plus `contents: read`; on a pull request it runs `dorny/paths-filter@ceb8a2b8f2d89434be7ff52d3de7ec3738c5cc9d # v4.0.3` with the filters of the reference (a `shared: &shared` YAML anchor holding `package.json`, `pnpm-lock.yaml`, `pnpm-workspace.yaml`, `turbo.json`, `.nvmrc`, `.github/workflows/ci.yml`, `.github/actions/setup/**`; then `web`, `titration`, `ingest`, `mcp-assistant`, `packages`, `compose`, `images`, each with the paths listed in the reference). On any other event every output is `true` and `images` follows `inputs.images`. Outputs: one per area plus `images`.

Area jobs, each `needs: changes`, each `if: needs.changes.outputs.<area> == 'true'`, each one job that runs the setup action once and then the check, build and test commands the current workflows run for that area, in this order, on `ubuntu-24.04`:

- `web`: what `web.yml` does in `check`, `test` and `mvp` today, in one job.
- `titration`: what `services.yml` does in `check` (for titration) and `titration`, in one job. Build the two runtime images once, not twice: if `prepare_runtime_tests.py` builds them, the workflow must not also build them in its own step (request, problem list).
- `ingest`: what `services.yml` does in `check` and `ingest`.
- `mcp-assistant`: what `services.yml` does in `mcp` and `assistant`, in one job.
- `packages`: what `packages.yml` does in `check`, `fhir-load` and `transforms`.
- `compose`: what the `compose` job of `images.yml` does, with its `env:` block kept verbatim (same keys, same values, `env:` at 4 spaces and keys at 6 spaces, placed before `    steps:`) because `python_runtime_test.py` parses it.
- `image`: `name: image (${{ matrix.name }})`, `if: needs.changes.outputs.images == 'true'`, the same matrix (`titration`, `ingest`, `web`, `assistant`, `mcp`) and `build-image` action call that `images.yml` uses today.

No job named `check`, no job named `ci`, no `if: always()` summary. No `dotnet test ... --logger trx` and no `actions/upload-artifact` for test results (briefing 1): the three `.trx` uploads of `services.yml` are not carried over.

`services/ingest/Ingest.Tests/Host/python_runtime_test.py`: the three `"images.yml"` strings (lines 69, 101, 245) become `"ci.yml"`; nothing else in the file changes. The test passes when run with the repository root as argument.

## Acceptance

1. Given the worktree, when `ls .github/workflows` runs, then it lists exactly `ci.yml` and `release.yml`.
2. Given `ci.yml`, when actionlint 1.7.7 runs on it, then it reports nothing and exits 0.
3. Given `ci.yml`, when its top-level jobs are listed, then they are exactly `changes`, `web`, `titration`, `ingest`, `mcp-assistant`, `packages`, `compose`, `image`, and no job is named `check`, `ci`, `test`, `mvp`, `mcp`, `assistant`, `fhir-load` or `transforms`.
4. Given `ci.yml`, when its triggers are read, then `pull_request`, `workflow_call` and `workflow_dispatch` are present, `push` is absent, and both `images` inputs default to `false`.
5. Given `ci.yml`, when the `changes` job is read, then it uses `dorny/paths-filter@ceb8a2b8f2d89434be7ff52d3de7ec3738c5cc9d`, declares `pull-requests: read`, and its `images` filter lists `**/Dockerfile`, `**/.dockerignore`, `apps/web/Caddyfile` and `.github/actions/build-image/**`.
6. Given `ci.yml`, when searched for `trx` and `upload-artifact`, then there is no match.
7. Given `ci.yml`, when the `compose` job is read, then its `env:` block has the same fifteen keys and values as the `compose` job of `images.yml` had on `origin/main`.
8. Given the repository root as argument, when `python -I services/ingest/Ingest.Tests/Host/python_runtime_test.py .` runs, then it prints `PASS` lines and exits 0, and the file contains `"ci.yml"` three times and `"images.yml"` zero times.
9. Given the pull request of this chore on GitHub (checked by `/manual-validation`, S1 of the epic), when its checks run, then one `CI` run shows every area and the five image jobs green.

## Constraints

- Every action pinned by full commit SHA with a version comment, as the current workflows do; `runs-on: ubuntu-24.04`.
- Keep the per-area commands and environment of the current workflows (they encode hard-won fixes: Python pin, retries, the OpenAPI SDK generation before web tests). Merge jobs; do not rewrite steps.
- Comments in `ci.yml` explain why an area depends on a path (as the reference does), never what YAML does.
- English only. Commit format `type(scope): subject` is the job of the committer; nothing is committed by the implementer.
- The `compose` job indentation contract: job key at 2 spaces, `env:` at 4, keys at 6, `steps:` at 4, step `- name:` at 6, `run: |` body at 10.

## Out of scope

- `release.yml` (ticket `02-release-verify`).
- Any `.md` file (ticket `02-docs-tell-the-truth/01-repo-texts`).
- Changing what any area checks, builds or tests; changing the image recipes; a self-hosted runner.
- Branch protection settings on GitHub.

## Definition of done

- `go run github.com/rhysd/actionlint/cmd/actionlint@v1.7.7 -color never .github/workflows/ci.yml` prints nothing and exits 0.
- `python -I services/ingest/Ingest.Tests/Host/python_runtime_test.py .` exits 0.
- `pnpm check` is green (root; needs Python with PyYAML, CONTRIBUTING.md).
- No dead code, no commented-out YAML, no TODOs, no comment that repeats the YAML.
- Nothing committed; the report lists the files touched.
