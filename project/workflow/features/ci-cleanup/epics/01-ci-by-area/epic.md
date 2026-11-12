# Epic 01 · CI by area

Feature: `ci-cleanup` · Status: see `state.json`

## Goal

A pull request shows five named runs, Web, Services, Packages, Images and Infra, instead of one run with sixteen unordered jobs. Inside each run, `check` goes first; the tests or image builds of the area run in parallel after it; a final `ci` job summarizes the run so an admin can require exactly five checks on `main`. The artboards check is gone from CI. `release.yml` builds and smokes its images through the same local action as the Images run. The docs that describe CI (ADR 0023, AGENTS.md, the pre-push and release skills, RELEASING.md) say what the workflows now do.

## Why this is one testable unit

Anyone can open the pull request on GitHub and count the checks, open the Actions tab and count the runs, open a run and see the stages. No code knowledge is needed: the shape of the checks list is the deliverable.

## Start

Nothing to run locally. Open the draft pull request of `feat/ci-cleanup` on GitHub (`gh pr view --web` from `/home/andres/Helios/titration/.claude/worktrees/ci-cleanup`) and its Actions runs.

Ready when: the pull request's "Checks" tab lists `Web / ci`, `Services / ci`, `Packages / ci`, `Images / ci` and `Infra / ci`.

## Scenarios

### S1 · Five runs, five summary checks

- Given: the pull request is open and its latest push finished
- When: you open the "Checks" tab of the pull request
- Then: the checks are grouped under five workflow names (Web, Services, Packages, Images, Infra); each group ends in a job named `ci`; there is no `artboards` check and no check under a workflow named `ci`

### S2 · Stages inside a run

- Given: the Services run of the latest push
- When: you open it in the Actions tab
- Then: the graph shows `check` first, then `titration`, `ingest`, `mcp` and `assistant` side by side, then `ci` after all four; the Web run shows `check`, then `test` and `mvp`, then `ci`

### S3 · A red stage stops the run early

- Given: a deliberately broken check (ask the implementer for the one-line breakage or read the validation of ticket 01)
- When: the run executes
- Then: `check` is red, the test jobs are skipped, `ci` is red; the pull request shows that one workflow red and the other four green

### S4 · Docs say what CI does

- Given: `main` after the merge
- When: you read ADR 0023, the `.github/` row of AGENTS.md and the "How to verify" checklist in the pre-push skill
- Then: they name the five workflows, the `ci` summary jobs as the required checks, and no longer mention an artboards job in CI

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-web-workflow-and-setup-action` | M | none | `.github/actions/setup`, `web.yml` with `check`, `test`, `mvp`, `ci`; `ci.yml` deleted |
| `02-services-workflow` | M | 01 | `services.yml` with `check`, one job per service, `ci` |
| `03-packages-workflow` | S | 01 | `packages.yml` with `fhir-load`, `transforms`, `ci` |
| `04-images-workflow-and-build-image-action` | M | 01 | `.github/actions/build-image`, `images.yml` with the six-image matrix and `compose`, `release.yml` on the action |
| `05-infra-workflow-and-docs` | S | 01 | `infra.yml` with `terraform`, `ci`; ADR 0023 lines, AGENTS.md row, pre-push and release skills, RELEASING.md precondition |
