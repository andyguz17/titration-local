# Epic 03 · CI workflow

Feature: `ci-release-compose` · Status: see `state.json`

## Goal

Every pull request and every push to `main` runs `.github/workflows/ci.yml` on GitHub's standard Ubuntu runners and shows one check per concern: the monorepo is installed, checked and built; every workspace's tests run with real Docker where they need it (titration and ingest in their own jobs so they never share a database); the six container images build and answer their health endpoint; the Compose file, the Terraform modules and the artboards validate. A person sees green or red marks on the pull request without running anything.

## Why this is one testable unit

The entry point is a push to the feature branch with a draft pull request open; the output is the GitHub Actions run (`gh run watch`, the Checks tab), with job names and conclusions anyone can read. No code reading: the run either passes with the expected job list or it does not.

## Start

From the worktree, with the tickets of this epic committed on `feat/ci-release-compose`:

```sh
git push -u origin feat/ci-release-compose
gh pr create --draft --title "feat: CI, release and the Compose stack" --body "Draft opened to run CI; the final description follows the template." --base main
gh run list --branch feat/ci-release-compose --workflow ci.yml --limit 1
```

Open: the pull request's Checks tab, or `gh run watch <run id>`. Ready when: a run of "CI" appears for the branch. The `/execute` orchestrator marks this draft ready at the end of the feature instead of creating a new pull request.

## Scenarios

### S1 · One push, one run, every job green

- Given: the branch pushed and the draft pull request open
- When: `gh run watch <id> --exit-status` for the latest CI run of the branch
- Then: it ends with `completed success` and `gh run view <id> --json jobs` lists these jobs, all `success`: `check-and-build`, `test-node`, `test-transforms`, `test-titration`, `test-ingest`, `test-mcp`, `images (titration)`, `images (ingest)`, `images (web)`, `images (assistant)`, `images (mcp)`, `images (fhir-load)`, `compose`, `terraform`, `artboards`

### S2 · A red test is a red check

- Given: a commit on a scratch branch that breaks one unit test in `apps/web` (the person edits an expectation), pushed with a draft pull request
- When: the run finishes
- Then: `test-node` is `failure`, the pull request shows the red check, and the other jobs still report their own result (no job is skipped because another failed)

### S3 · A new push supersedes the previous run

- Given: a CI run in progress for the branch
- When: a second commit is pushed
- Then: the first run shows `cancelled` and the second one runs to completion

### S4 · The gate matches the skill

- Given: `.agents/skills/pre-push/SKILL.md` and `ci.yml` side by side
- When: the person compares the commands
- Then: CI runs `pnpm install --frozen-lockfile`, `pnpm check`, `pnpm test` (per workspace) and `pnpm build`, plus the Terraform, artboard and image checks the skill lists; nothing in the skill is missing from CI

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-ci-check-and-build` | M | epic 01 ticket 01 | `ci.yml` skeleton: triggers, concurrency, toolchains, caches, `check-and-build` job |
| `02-ci-tests` | L | 01 | the five test jobs, Docker and the runtime images where needed, results uploaded on failure |
| `03-ci-images-infra-artboards` | S | 02, epic 02 ticket 04 | `images` matrix with smoke tests, `compose`, `terraform`, `artboards` jobs |
