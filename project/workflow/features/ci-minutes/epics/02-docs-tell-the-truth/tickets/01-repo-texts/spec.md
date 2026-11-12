# Ticket 01 · The repo texts describe the new CI and the release flow

Feature: `ci-minutes` · Epic: `02-docs-tell-the-truth` · Size: M · Depends on: `01-ci-by-area/01-ci-workflow`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/requests/ci-minutes.md` (decisions 1 to 6 and the Docs bullet)
- `/home/andres/Helios/titration/.claude/workflow/requests/ci-minutes-reference.patch`, sections `AGENTS.md`, `RELEASING.md`, `docs/decisions/0023-ci-release-and-compose-stack.md`, `docs/decisions/README.md`, `.agents/skills/*/SKILL.md`, `infra/README.md` (the wording to reuse; the `RELEASING.md` and `docs/decisions/README.md` hunks no longer apply as-is because PR #90 of 2026-11-03 added lines there: edit the current text by hand)
- `AGENTS.md` (rules 3, 4, 13; line 30 is the `.github/` row)
- `docs/decisions/0023-ci-release-and-compose-stack.md` (status line 3, section `## Amendment (2026-10-29): CI by area`, dated line of 2026-10-30 at line 54: amendment format is a heading `## Amendment (date): topic` followed by `- **Bold claim.** explanation` bullets)
- `docs/decisions/README.md` (row of 0023 at line 40; dated lines at the end, last is 2026-11-03)
- `RELEASING.md` (Overview, Prerequisites, steps 1 to 5, dated lines at the end)
- `.agents/skills/pre-push/SKILL.md` lines 8 and 30; `.agents/skills/release/SKILL.md` line 13; `.agents/skills/repo-hygiene/SKILL.md` lines 21 and 22; `infra/README.md` lines 3 and 33
- `.github/workflows/ci.yml` and `release.yml` as written by epic 01 (the job names to quote)

## Requirement

Every text in the repository describes the CI and release of epic 01. Concretely:

- `docs/decisions/0023-ci-release-and-compose-stack.md`: a new section `## Amendment (2026-11-03): one workflow by area, nothing on main, verified releases` after the 2026-10-29 amendment, in the bullet format of the file, stating: one workflow `ci.yml` on pull requests, a `changes` job with a paths filter starting only the touched areas, one job per area (`web`, `titration`, `ingest`, `mcp-assistant`, `packages`, `compose`) plus `image (<name>)` only when an image recipe or shared file changed; no `check` or `ci` summary jobs and no `.trx` artifacts; nothing runs on `main` after a merge; the release runs `verify` (the whole CI without images) before images, bundle, Release and deploy, and a pre-release tag is the rehearsal; the required checks of `main` are the area job names and a job skipped by the filter counts as passing; never a `paths:` filter at the trigger; self-hosted runner and fewer pushes decided later. Point 1 of the Decision section and the 2026-10-29 bullets that list the `ci` required checks are left as history; a dated line `2026-11-03:` under them says they are superseded by the new amendment. The `**Status:**` line becomes `Accepted, amended 2026-10-29, 2026-11-03, superseded in part by [0025](...)` with the existing link.
- `docs/decisions/README.md`: the status cell of the 0023 row becomes `Accepted, amended 2026-10-29, 2026-11-03`; a dated line `2026-11-03: ADR 0023 amended: one workflow by area on pull requests, nothing on main, releases verify first (chore/ci-minutes).` is appended after the last dated line.
- `AGENTS.md` line 30: the `.github/` row names `ci.yml` (pull requests, by area; reusable by the release) and `release.yml` (tags `v*`: verifies, publishes and deploys); no old workflow name.
- `RELEASING.md` (briefing 5): the Overview gains the flow in plain words: a pull request runs `ci.yml` by area and builds images only when an image recipe or a shared workspace file changed; a merge to `main` runs nothing; `gh workflow run ci.yml --ref main` (add `-f images=true` to build images) is the manual way; a rehearsal and a release both start with `verify`. Step 1 drops the `gh run list --branch main` check and the sentence listing `Web`, `Services`, `Packages`, `Images` and `Infra`; it says that nothing runs on `main` and that the `verify` job of the tag is where the whole suite runs on the released commit. Step 2 says the rehearsal runs `verify` first, then images and bundle, creates a pre-release and skips `deploy`, and that the first rehearsal after 2026-11-03 is the proof of the new `release.yml`. Step 3 says `verify` precedes the build and that a red `verify` stops the release before anything is built. A short subsection or paragraph (after step 4 or in Prerequisites) lists the required status checks the owner sets on `main` in branch protection: `changes`, `web`, `titration`, `ingest`, `mcp-assistant`, `packages`, `compose`, `image (titration)`, `image (ingest)`, `image (web)`, `image (assistant)`, `image (mcp)`, with the note that a job skipped by the paths filter reports success. A dated line `2026-11-03: CI is one workflow by area; nothing runs on main; the release verifies first (ADR 0023).` is appended.
- `.agents/skills/pre-push/SKILL.md`: line 8 says CI runs the same checks on GitHub in one workflow by area (`ci.yml`, ADR 0023); line 30 says the `compose` job of `ci.yml` runs the same check.
- `.agents/skills/release/SKILL.md` line 13, "Stop on red": the own `verify` job of the release runs the whole CI on the tag; if `verify` is red, report it and stop; do not re-tag around it. No `Infra`, no list of workflow names.
- `.agents/skills/repo-hygiene/SKILL.md` lines 21 and 22: `ci.yml` (`image` matrix and `compose` job) instead of `images.yml`.
- `infra/README.md` line 33: `ci.yml` instead of `images.yml`; line 3 stays true (the CI workflow builds and tests but never deploys).

Wording follows AGENTS.md rule 13 (docs tell the truth) and rule 4 (edit in place, dated line). No new file. No `-v2` copy.

## Acceptance

1. Given the worktree, when `.md` files outside `docs/decisions/`, `node_modules`, `.git` and `.claude` are grepped for `images.yml`, `services.yml`, `web.yml` or `packages.yml`, then there is no match.
2. Given `RELEASING.md` and `.agents/skills/release/SKILL.md`, when grepped for `Infra`, then there is no match.
3. Given ADR 0023, when read, then it has one `## Amendment (2026-11-03)` heading, its status line contains `amended 2026-10-29, 2026-11-03`, and it mentions `verify`, `mcp-assistant`, `paths` and `skipped`.
4. Given `docs/decisions/README.md`, when read, then the 0023 row contains `2026-11-03` and the file ends with a dated line starting `2026-11-03: ADR 0023 amended`.
5. Given `AGENTS.md`, when its `.github/` row is read, then it names `ci.yml` and `release.yml` and no other workflow file.
6. Given `RELEASING.md`, when read, then it contains `gh workflow run ci.yml --ref main`, `-f images=true`, `verify`, `mcp-assistant`, `image (mcp)`, `skipped`, no `gh run list --branch main`, and a dated line starting `2026-11-03: CI is one workflow`.
7. Given the three skills and `infra/README.md`, when grepped, then `pre-push` names `ci.yml` at least twice, `release` has a `Stop on red` line naming `verify`, `repo-hygiene` names `ci.yml` at least twice, `infra/README.md` names `ci.yml` at least once.

## Constraints

- English. One place for each thing (rule 3): the decision lives in ADR 0023; RELEASING.md describes the procedure and links the ADR; skills describe the team procedure in two lines, not the rationale.
- Dated lines use the existing format of each file (the date, a colon, one sentence).
- Do not rewrite sections that are still true; change the sentences that are false.

## Out of scope

- Any `.yml` file.
- `docs/design/05-pending.md` (no design gap).
- `CONTRIBUTING.md`, `README.md` (they do not name workflows; verify with the grep of acceptance 1 and leave them if clean).

## Definition of done

- Acceptance greps 1 to 7 hold.
- `pnpm check` is green (root; markdown is not linted, so this only confirms nothing else broke).
- Nothing committed; the report lists the files touched.
