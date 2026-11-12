# Ticket 01 · ci.yml: triggers, toolchains, check and build

Feature: `ci-release-compose` · Epic: `03-ci-workflow` · Size: M · Depends on: `01-service-images/01-adr-and-repo-texts`

## Read first

- `AGENTS.md` (rules 5, 8, 13, 15; the Commands section)
- `.agents/skills/pre-push/SKILL.md` (the gate CI mirrors)
- `docs/decisions/0023-ci-release-and-compose-stack.md`
- HIE's `ci.yml` for the shape to mirror (`gh api repos/HeliosSoftware/hie/contents/.github/workflows/ci.yml -q .content | base64 -d`) and python-runtime's `ci.yml` for a standard-runner example with `concurrency`, `permissions` and `timeout-minutes` (`gh api repos/HeliosSoftware/python-runtime/contents/.github/workflows/ci.yml -q .content | base64 -d`)
- Root `package.json` (`packageManager`, `engines`), `.nvmrc`, `pnpm-workspace.yaml`, `turbo.json` (`globalPassThroughEnv`), `.pnpmfile.cjs`
- `services/titration/Directory.Build.props` (net10.0), `packages/titration-transforms/README.md` and its `.python-version` (uv, Python 3.14), `apps/web/package.json` (`generate` needs titration built: the SDK is needed even for the web)
- `.github/PULL_REQUEST_TEMPLATE.md` (the checklist the workflow automates)

## Requirement

`.github/workflows/ci.yml`, named `CI`, runs on `pull_request` (no branch filter) and on `push` to `main`, with `permissions: contents: read`, a `concurrency` group per ref that cancels the in-progress run on a new push, and one job in this ticket, `check-and-build`, on `ubuntu-24.04` with `timeout-minutes: 45`:

1. checkout (`persist-credentials: false`);
2. Node from `.nvmrc` and pnpm from `packageManager` (no version repeated in the workflow), with the pnpm store cached;
3. the .NET 10 SDK, with the NuGet packages folder cached;
4. uv with the Python version `packages/titration-transforms/.python-version` names, with uv's cache;
5. `pnpm install --frozen-lockfile`, `pnpm check`, `pnpm build`.

Every third-party action is pinned at least to a major version with a comment stating the version it resolved to on the day; `CARGO`-style colour variables are not needed, `CI=true` is set by GitHub. The workflow has a header comment saying what it checks and that it mirrors the `pre-push` skill. Later tickets add jobs; this one leaves `jobs:` ready for them without placeholders.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given the branch pushed and a draft pull request open, when the latest CI run of the branch is watched with `gh run watch --exit-status`, then it completes with success and `gh run view --json jobs` lists a job named `check-and-build` with conclusion `success`.
2. The job's log (`gh run view --log`) contains the lines of `pnpm install --frozen-lockfile`, `pnpm check` and `pnpm build`, and a dotnet SDK version starting with `10.`.
3. The run was triggered by `pull_request` (`gh run view --json event` prints `pull_request`).
4. `grep -c "cancel-in-progress" .github/workflows/ci.yml` prints `1`; `grep -c "node-version-file" .github/workflows/ci.yml` prints `1` or more; the file contains no literal Node or pnpm version number.
5. No new root file (`.github/` already exists).

## Constraints

- Standard GitHub runners only; no `self-hosted`, no `DOCKER_HOST` secret, no registry login (ADR 0023).
- No secret is needed by this workflow; none is referenced.
- English comments that say why; the file must read like HIE's: short, one concern per job.
- Follow the existing structure; do not add a Makefile, a composite action or a script under `.github/` unless a step cannot be expressed inline (then state it).

## Out of scope

- Test jobs (ticket 02), image, Compose, Terraform and artboard jobs (ticket 03), the release workflow (epic 04).
- Dependabot configuration.

## Definition of done

- Acceptance statements 1 to 5 hold on GitHub.
- The workflow passes `actionlint` if the implementer has it (`docker run --rm -v "$PWD:/repo" -w /repo rhysd/actionlint:latest` is acceptable as a local check only; not added to the repo); state in the report whether it ran.
- No TODO, no commented-out step.
- Nothing committed; the report lists the files touched and the action versions pinned.

## Constraints added by /execute (2026-10-29)

- GitHub-hosted runners are blocked by the organization's billing, so the team will attach a self-hosted Linux runner. Every job of `ci.yml` and `release.yml` uses `runs-on: ${{ vars.CI_RUNNER || 'ubuntu-24.04' }}`: the repository variable `CI_RUNNER` (for example `self-hosted`) moves all jobs to that runner without editing YAML; unset, the workflows keep using `ubuntu-24.04`. The `artboards` job calls `python3`, not `python`, because a self-hosted Ubuntu may lack the `python` alias. ADR 0023 gets a "Runner" section with the runner requirements.
