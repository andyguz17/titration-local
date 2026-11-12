# CI minutes: one workflow by area, nothing on main, verified releases

Slug: `ci-minutes` · Created: 2026-11-03 · Branch: `chore/ci-minutes` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/ci-minutes`

## Request

Verbatim: `/home/andres/Helios/titration/.claude/workflow/requests/ci-minutes.md` (owner decisions of 2026-11-03) with the reference implementation `/home/andres/Helios/titration/.claude/workflow/requests/ci-minutes-reference.patch` (PR #91, closed without merging). The owner asked `/analyze` to take the request as decided and to brief only its four open edges.

Problem measured on GitHub, 29 Oct to 3 Nov 2026: 479 runs, 2,071 jobs, 5,828 billable minutes in four working days against a monthly allowance of 3,000. Every push to a pull request ran 22.6 jobs (median 61 minutes); every merge repeated the whole CI on `main`; every push built the five images; rounding and the four `ci` summary jobs alone cost 1,246 minutes.

## Understanding

A pull request runs one workflow, `CI`, whose first job looks at the files the pull request touched and starts only the areas they affect, each as a single job that installs once and then checks, builds and tests. The five images are built on a pull request only when an image recipe or a shared workspace file changed. Nothing runs on `main` after a merge. A release runs the whole CI first on the exact commit being released, then builds images, bundles, publishes and deploys; a pre-release tag does the same without deploying and is the rehearsal of a release. Every text in the repo that describes CI and releases says this, including the end-to-end flow in RELEASING.md.

## Scope

In:
- `.github/workflows/ci.yml` replaces `web.yml`, `services.yml`, `packages.yml` and `images.yml`: a `changes` job with a pinned paths filter, the area jobs `web`, `titration`, `ingest`, `mcp-assistant`, `packages`, `compose` and the `image (<name>)` matrix; no `check` jobs, no `ci` summary jobs, no `.trx` artifact uploads.
- `ci.yml` is reusable (`workflow_call` with the boolean input `images`) and runnable by hand (`workflow_dispatch`, `images` default `false`).
- `release.yml` starts with `verify`, which calls `ci.yml` with `images: false`; `images`, `runtimes` and `bundle` wait for it. A tag with a hyphen is verified and published, never deployed.
- `python_runtime_test.py` reads the `compose` job and the release `bundle` step from the new files; the test stays green.
- ADR 0023 amended (2026-11-03) with its status and index lines; `AGENTS.md` `.github/` row; `RELEASING.md` documents the whole flow (pull request → merge → rehearsal → release) and names the required checks; skills `pre-push`, `release`, `repo-hygiene`; `infra/README.md`.

Out:
- Self-hosted runner and fewer pushes per pull request (owner decision 6, decided later).
- Enabling branch protection on `main` with the area job names as required checks: the owner does it after the merge; RELEASING.md tells where and which names.
- Clearing the Actions cache: it shrinks on its own (seven-day eviction), nothing to do (briefing 3).
- A rehearsal tag right after the merge: the next release's rehearsal (RELEASING step 2) is the runtime proof of `verify` (briefing 4).
- Any change to what the images contain, to the deploy job or to the Compose stack.

## Decisions from the briefing

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | Keep the `.trx` test-result artifact that `titration`, `ingest` and `mcp` upload on failure? | Dropped in all three jobs. | Nothing consumes it (no test reporter action, no recorded download); `dotnet test` already prints the failing test, message and stack trace in the job log. |
| 2 | Default of the `images` input when CI is run by hand (`workflow_dispatch`)? | `false`. | `main` is run by hand only in an emergency; the release builds the images itself after `verify`. Pass `-f images=true` when a manual run must build them. |
| 3 | Clear the Actions cache once after the merge? | No. | It is over the 10 GB limit only because every push built five images; with images rare, GitHub's seven-day eviction shrinks it for free. A manual wipe would cost one cold build of everything. |
| 4 | How is the new `release.yml` proven, given that only a `v*` tag runs it? | By the pre-release rehearsal tag the release procedure already requires (RELEASING step 2), the first time it runs after this merge. The ticket's validation checks the text with actionlint and states that the runtime proof is that rehearsal. | A pull request never runs `release.yml`; an extra rehearsal tag now would cost about 40 minutes and be repeated before the next release anyway. |
| 5 | Document the agreed flow? | Yes, RELEASING.md carries the whole flow: what a pull request runs, that a merge runs nothing, how a manual run works, that a rehearsal is `verify` + images + bundle + pre-release without deploy, that a release is the same plus deploy, and which job names the required checks are. | Owner request during the briefing. |

Given by the request, not asked: the paths filter is `dorny/paths-filter@ceb8a2b8f2d89434be7ff52d3de7ec3738c5cc9d` (v4.0.3) and needs `pull-requests: read`; the `shared` filter (lockfile, root `package.json`, `pnpm-workspace.yaml`, `turbo.json`, `.nvmrc`, `ci.yml` itself, the setup action) selects every area including the images, so the pull request of this chore runs everything once; never a `paths:` filter at the workflow trigger; a job skipped by the filter counts as passing for a required check.

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `.github/workflows/` | `ci.yml` new; `web.yml`, `services.yml`, `packages.yml`, `images.yml` removed; `release.yml` gets `verify` | `/home/andres/Helios/titration/.claude/workflow/requests/ci-minutes.md`, `/home/andres/Helios/titration/.claude/workflow/requests/ci-minutes-reference.patch`, `docs/decisions/0023-ci-release-and-compose-stack.md`, `.github/actions/build-image/action.yml`, `.github/actions/setup/action.yml` |
| `services/ingest/Ingest.Tests/Host/python_runtime_test.py` | Parses the `compose` job env (`images.yml` → `ci.yml`, three references, lines 69, 101, 245) and the release `bundle` `Package` step | the file's lines 49 to 101 and 245 |
| `docs/decisions/` | ADR 0023 amendment, status, index and dated line | `docs/decisions/0023-ci-release-and-compose-stack.md`, `docs/decisions/README.md` |
| Root and skills docs | `AGENTS.md` line 30, `RELEASING.md`, `.agents/skills/pre-push/SKILL.md` (lines 8, 30), `.agents/skills/release/SKILL.md` (line 13), `.agents/skills/repo-hygiene/SKILL.md` (lines 21, 22), `infra/README.md` (lines 3, 33) | `AGENTS.md` rules 3, 4, 13 |

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-ci-by-area` | A pull request runs one `CI` workflow with one job per touched area; the four old workflows are gone; `main` runs nothing; a release verifies first | 2 |
| `02-docs-tell-the-truth` | Every repo text describes the new CI and the pull request → merge → rehearsal → release flow | 1 |

## Design gaps recorded

None. This chore has no user-facing design.

## Open questions

None. The briefing does not end with open questions.
