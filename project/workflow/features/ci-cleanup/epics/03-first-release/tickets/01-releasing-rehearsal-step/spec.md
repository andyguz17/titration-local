# Ticket 01 · RELEASING.md rehearsal step

Feature: `ci-cleanup` · Epic: `03-first-release` · Size: S · Depends on: `01-ci-by-area/05-infra-workflow-and-docs`

## Read first

- `AGENTS.md` (rules 3, 4, 8, 13, 19)
- `RELEASING.md` (the procedure as merged in PR #63; this ticket edits it in place)
- `.agents/skills/release/SKILL.md` (agent rules on top of RELEASING.md; its "Stop on red" line names `ci.yml`)
- `docs/decisions/0023-ci-release-and-compose-stack.md` (amended by ticket 01/05: five workflows, `ci` summary jobs)
- `infra/compose/README.md`, section "Install from a GitHub Release"
- `/home/andres/Helios/titration/.claude/workflow/features/ci-cleanup/brief.md`, decisions 8 and 9

## Requirement

`RELEASING.md` describes the procedure the team will run after this feature is merged, and the release skill stays consistent with it:

1. Step 1 ("Prepare for Release"): the GitHub precondition becomes "every workflow run for the `main` head commit is green", with a command that shows it, for example `gh run list --branch main --json name,conclusion,headSha --jq '.[] | select(.headSha=="<sha>") | "\(.name) \(.conclusion)"'` with `<sha>` from `git rev-parse origin/main`, expecting `Web`, `Services`, `Packages`, `Images` and `Infra` all `success`. The old `--workflow ci.yml` command goes away.
2. A new step between "Prepare" and "Create a Release", titled "Rehearse": push a throwaway pre-release tag `v0.0.0-rehearsal.<YYYYMMDDHHMM>` from the same `main` commit, watch the run, verify the Release as step 3 does (fourteen assets, pre-release flag), do the install smoke from `infra/compose/README.md`, then delete the rehearsal Release with its tag (`gh release delete <tag> --cleanup-tag --yes`). Only when the rehearsal passed, continue to "Create a Release" with the real version. If it failed, fix through a pull request and rehearse again. The step says why: the rehearsal is the candidate, so fixed versions need no `-rc` suffix unless the team wants a public pre-release.
3. The release skill's "Stop on red" line refers to the five workflow runs of the `main` commit instead of `ci.yml`, and its "Report" line also reports whether the rehearsal was done.
4. Numbering, headings and links in `RELEASING.md` stay valid after the insertion.

## Acceptance

1. Given `RELEASING.md`, when searched for `--workflow ci.yml`, then nothing is found; when searched for `Rehearse`, then a step heading is found between "Prepare" and "Create a Release".
2. Given the rehearsal step, when read, then it names the tag pattern `v0.0.0-rehearsal.`, the fourteen assets, the install smoke link to `infra/compose/README.md#install-from-a-github-release`, and the delete command with `--cleanup-tag`.
3. Given the release skill, when searched for `ci.yml`, then nothing is found, and "Stop on red" names the five runs.
4. Given the documented precondition command, when run against `main` today (before the merge), then it executes without error and prints run names with conclusions (the five names appear only once this feature is on `main`).

## Constraints

- Rule 3: the install smoke is linked, never copied; the asset list is stated once (step 3) and the rehearsal refers to it.
- Rule 4: edit in place; no `RELEASING-v2.md`.
- The release remains manual, by tag, from `main` (briefing decision 6).
- English only; no attribution trailers.

## Out of scope

- Running the rehearsal or the release: after the merge, by `/manual-validation` following the document.
- Any workflow change.

## Definition of done

- `git status --short` lists only `RELEASING.md` and `.agents/skills/release/SKILL.md`.
- Links in `RELEASING.md` resolve to existing files and anchors.
- Nothing committed; the report lists the files touched.
