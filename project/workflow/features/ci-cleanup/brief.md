# CI by area, ingest green and the first release

Slug: `ci-cleanup` · Created: 2026-10-29 · Branch: `feat/ci-cleanup` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/ci-cleanup`

## Request

"The CI is disorganized: every job runs in parallel with no structure, there are things I do not recognize such as the artboards, each test should be its own process. I do not want to see the artboards, they are not needed. We want better structure: Web should be its own run and Services likewise. I am not optimizing cost, I am optimizing structure and readability. test-ingest fails on main. This goes in a new branch, with a new release. Follow RELEASING.md: once the branch is merged, publish a release with a throwaway tag; if it passes, publish the fixed tag and delete the throwaway one; if not, fix and repeat."

## Understanding

Today one workflow runs sixteen jobs at once with no order, and the first real run on `main` showed four ingest tests failing. When this is done, every pull request shows five named runs, one per area (Web, Services, Packages, Images, Infra), each one going check first and tests after, each ending in a single `ci` check an admin can mark as required. The ingest tests pass in CI and in a clean clone because their build prerequisites are declared, and the one test that needed an image from a developer's machine no longer needs Docker. `RELEASING.md` gains a rehearsal step, and after the merge the team runs it from `main`: a throwaway tag first, then `v0.1.0`.

## Scope

In:
- Five workflows by area replace `ci.yml`: `web.yml`, `services.yml`, `packages.yml`, `images.yml`, `infra.yml`; every job runs on every pull request and on pushes to `main`; no path filters.
- Stages inside each workflow: `check` first, then the tests or builds of the area in parallel (one job per service, one per image), then a `ci` job that depends on all of them.
- Two local composite actions: `setup` (pnpm, Node, .NET, caches) and `build-image` (build, smoke on `/health`, remove), the latter shared with `release.yml`.
- The artboards job is removed from CI; the local `check_dc.py` check stays in the pre-push skill for mockup changes.
- The three ingest tests that need built prerequisites get those prerequisites declared in the dependency graph (ingest depends on titration's build; the test project builds the identity harness).
- The HFS launcher test becomes Docker-free, as the council decided on 2026-10-29 (`.claude/workflow/council/2026-10-29-ingest-docker-tests-in-ci.md`): pure checks of `create_arguments`, `verify_container` and `verify_hfs_image`; the `Networks ⊆ {host}` check moves into the runtime guard; the Fact is renamed; a dated rule line in ADR 0023 and a dated line in `runtime.md`.
- Docs follow: ADR 0023 dated lines (areas, artboards out, required checks, promote instead of rebuild once a registry exists), the `.github/` row of AGENTS.md, the pre-push skill, the release skill's "stop on red" line, and `RELEASING.md` (precondition "every run of the `main` commit green" plus the rehearsal step).
- After the merge, from `main`: rehearsal release with a throwaway pre-release tag, install smoke on Docker Desktop, then `v0.1.0`, then delete the rehearsal.

Out:
- Path filters or skipping jobs by changed files: a required check from a workflow that did not run blocks the merge forever; cost is not the goal.
- Branch protection itself: only an admin can set it; this feature documents the five required checks and leaves the message for the admin.
- A container registry and "build once, promote": ADR 0023 defers it until a registry is chosen; the ADR gets a line saying release then promotes instead of rebuilding.
- Automatic release on merge: `RELEASING.md` keeps the manual tag.
- Moving the HFS qualification pin (commit e0bd5cb) or publishing its image: a qualification decision for the ingest owner, untouched.
- Fixing the Windows-only local failures (ingest Docker fixtures, web proxy-middleware, transforms time zones): pre-existing on `main`, out of this feature.

## Decisions from the briefing

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | One `ci.yml` with stages, or several workflows? | Several workflows, one per area, no path filters | Each area is its own run with its own name; always running keeps required checks from hanging; cost is not the goal |
| 2 | Which areas? | Web (apps/web, packages/ui, apps/mvp), Services (titration, ingest, mcp, assistant), Packages (fhir-load, titration-transforms), Images (six images + compose config), Infra (terraform) | Readable in the Actions tab and in the PR checks list; each ends in a `ci` job |
| 3 | Artboards check in CI? | Removed | The person does not want it in CI; the local check stays in the pre-push skill for mockup changes |
| 4 | Where to fix the ingest build prerequisites? | Declared in the code (dependency graph), not in CI YAML | Fixes a clean clone too; "as clean as possible, best practice" |
| 5 | Required checks? | Documented in ADR 0023 for an admin to enable later | The person is not an admin |
| 6 | Release flow? | Manual tag per `RELEASING.md`; no release on merge | Keeps ADR 0023 and the just-merged RELEASING.md; a person decides when and which version |
| 7 | Duplicate image build steps in CI and release? | One local composite action `build-image` used by both | One definition of the smoke; the Dockerfiles were never duplicated |
| 8 | How to try `release.yml` for the first time? | After the merge, from `main`: throwaway tag `v0.0.0-rehearsal.<timestamp>`, verify, install smoke, then fixed tag, delete the rehearsal; written into `RELEASING.md` as a step | Tags stay on `main` as RELEASING.md requires; the rehearsal is the candidate |
| 9 | First fixed version? | `v0.1.0`, no `-rc` suffix | The rehearsal already plays the candidate role |

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `.github/workflows`, `.github/actions` | Five workflows and two composite actions replace `ci.yml`; `release.yml` uses `build-image` | `docs/decisions/0023-ci-release-and-compose-stack.md`, `.github/workflows/ci.yml`, `.github/workflows/release.yml` |
| `services/ingest` | Declared build dependencies; Docker-free launcher test; guard check | `services/ingest/Ingest.Tests/Profiles/hfs_network_test.py`, `services/ingest/Profiles/launch_hfs.py`, `services/ingest/Profiles/setup.py`, `.claude/workflow/council/2026-10-29-ingest-docker-tests-in-ci.md` |
| `docs/decisions`, `AGENTS.md`, `.agents/skills`, `RELEASING.md` | Dated lines, the `.github/` row, the pre-push and release skills, the rehearsal step | `docs/decisions/README.md`, `.agents/skills/pre-push/SKILL.md`, `.agents/skills/release/SKILL.md`, `RELEASING.md` |

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-ci-by-area` | Five named workflows with stages and a `ci` job each; `ci.yml` gone; docs in step | 5 |
| `02-ingest-green` | The four ingest tests pass in CI and in a clean clone | 2 |
| `03-first-release` | `RELEASING.md` carries the rehearsal step; after the merge, rehearsal then `v0.1.0` from `main` | 1 |

## Execution notes

- Epics 01 and 02 are validated against real runs of the draft pull request of this branch: the first validation pushes the branch and opens the draft PR; the committer marks it ready at the end (`gh pr ready`) instead of creating a new one.
- `gh run list --workflow <file>` answers 404 until the file exists on `main`; validations select runs by branch, event and workflow `name`.
- Epic 03 is validated after the merge by `/manual-validation`, following `RELEASING.md`.
- Message for the admin (English, to send once merged): "Please protect `main` with these required status checks: `Web / ci`, `Services / ci`, `Packages / ci`, `Images / ci`, `Infra / ci`. All five run on every pull request, so none can hang. Source: ADR 0023."

## Design gaps recorded

None.

## Open questions

None. The briefing does not end with open questions.
