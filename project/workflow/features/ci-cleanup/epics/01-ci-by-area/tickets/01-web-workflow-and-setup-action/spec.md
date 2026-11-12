# Ticket 01 · Web workflow and the setup action

Feature: `ci-cleanup` · Epic: `01-ci-by-area` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 3, 8, 13, 15, 16)
- `docs/decisions/0023-ci-release-and-compose-stack.md`
- `.github/workflows/ci.yml` (the file this ticket replaces; copy its action pins and its `check-and-build` and `test-node` steps)
- `.agents/skills/pre-push/SKILL.md` (CI must run what the gate runs)
- `/home/andres/Helios/titration/.claude/workflow/features/ci-cleanup/brief.md`, "Decisions from the briefing" and "Execution notes"

## Requirement

Two things exist when this ticket is done:

1. A local composite action `.github/actions/setup/action.yml` that every workflow job uses after `actions/checkout`. It installs pnpm (`pnpm/action-setup`), Node from `.nvmrc` with the pnpm cache (`actions/setup-node`), and, when the input `dotnet` is `true`, .NET `10.0.x` (`actions/setup-dotnet`) plus the NuGet package cache (`actions/cache` on `~/.nuget/packages`, key from the input `nuget-key-globs`). When the input `uv` is `true` it installs uv (`astral-sh/setup-uv`, cache enabled on `packages/titration-transforms/uv.lock`) and runs `uv python install` in `packages/titration-transforms`. It ends with `pnpm install --frozen-lockfile`. Every action keeps the commit SHA and version comment `ci.yml` uses today.
2. `.github/workflows/web.yml`, `name: Web`, on `pull_request` and on `push` to `main`, `permissions: contents: read`, concurrency group `web-${{ github.ref }}` with cancel-in-progress, every job on `ubuntu-24.04`:
   - `check`: checkout (`persist-credentials: false`), `setup` with `dotnet: true` (the web check needs no .NET, but `pnpm check` filters do; keep what the filtered commands need and nothing more), then `pnpm turbo run check build` filtered to `@titration/web`, `@helios/ui` and `titration-mvp`.
   - `test` (`needs: check`): `pnpm turbo run test` filtered to `@titration/web` and `@helios/ui`.
   - `mvp` (`needs: check`): `pnpm --filter titration-mvp check`.
   - `ci` (`needs: [check, test, mvp]`, `if: always()`): fails when any needed job's result is not `success`; otherwise prints `Web green`. This is the pattern every other workflow copies.

`.github/workflows/ci.yml` is deleted in this ticket. The Services, Packages, Images and Infra workflows come in tickets 02 to 05 of this epic; until they land the branch runs only Web. Nothing is lost on `main`, which still has `ci.yml`.

## Acceptance

1. Given the branch is pushed and a pull request exists, when the push finishes, then the pull request's checks list has a `Web / ci` check and no check from a workflow named `ci`.
2. Given the Web run, when it is opened, then `check` ran first, `test` and `mvp` ran after it in parallel, and `ci` ran last and is green.
3. Given `check` fails (for example a deliberate type error pushed to a scratch commit), when the run finishes, then `test` and `mvp` are skipped and `ci` is red.
4. Given any job of `web.yml`, when its steps are read, then setup is one `uses: ./.github/actions/setup` step after checkout, with no inline pnpm, Node, .NET or cache steps.
5. Every third-party action in `web.yml` and in the `setup` action is pinned to a commit SHA with a version comment.

## Constraints

- Root `pnpm check`, `pnpm test`, `pnpm build` are the gate; CI runs the same scripts, filtered by area. Do not add scripts to any `package.json`.
- Keep the exact filters that today's `test-node` job uses for the Web area: `@titration/web`, `@helios/ui`, and `pnpm --filter titration-mvp check`. `@titration/fhir-load` and `@titration/assistant` leave this run (Packages and Services take them).
- A composite action cannot check the repo out; checkout stays in each job before `uses: ./.github/actions/setup`.
- Workflow and job names are the fixed vocabulary of the required checks: `Web` and `ci`.
- English only; no attribution trailers anywhere.

## Out of scope

- The other four workflows and `release.yml` (tickets 02 to 05).
- Docs (ticket 05).
- Path filters, `paths-ignore`, or skipping jobs by changed files.

## Definition of done

- `web.yml` and `.github/actions/setup/action.yml` parse as YAML (`python -c "import yaml,sys; yaml.safe_load(open(sys.argv[1]))" <file>` or an equivalent that needs no download).
- `ci.yml` is deleted; `git status --short` lists only `.github/` changes.
- No dead steps, no commented-out YAML, no TODOs.
- Nothing committed; the report lists the files touched.
