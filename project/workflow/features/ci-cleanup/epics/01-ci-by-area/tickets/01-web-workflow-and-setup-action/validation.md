# Validation 01 · Web workflow and the setup action

Feature: `ci-cleanup` · Epic: `01-ci-by-area` · Ticket: `01-web-workflow-and-setup-action`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Work in `/home/andres/Helios/titration/.claude/worktrees/ci-cleanup`. The ticket is committed on `feat/ci-cleanup`.

```sh
git branch --show-current
git status --short
git push -u origin feat/ci-cleanup
gh pr list --head feat/ci-cleanup --json number --jq '.[0].number'
```

If the last command prints nothing, open the draft pull request once:

```sh
gh pr create --draft --base main --head feat/ci-cleanup --title "chore(infra): organize CI by area and cut the first release" --body "Draft while /execute runs; the final description comes with the committer."
```

Ready when: `git branch --show-current` printed `feat/ci-cleanup`, `git status --short` printed nothing, the push succeeded and `gh pr list` prints a number.

## Preconditions

- `HEAD=$(git rev-parse HEAD)` is the commit of this ticket or a later one of the same branch.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `ls .github/workflows/` | contains `web.yml` and `release.yml`; does not contain `ci.yml` |
| 2 | `ls .github/actions/setup/` | contains `action.yml` |
| 3 | `grep -c "uses: ./.github/actions/setup" .github/workflows/web.yml` | `1` or more |
| 4 | `grep -cE "pnpm/action-setup|actions/setup-node|actions/setup-dotnet|actions/cache@" .github/workflows/web.yml` | `0` |
| 5 | `grep -E "uses: [^./]" .github/workflows/web.yml .github/actions/setup/action.yml \| grep -vcE "@[0-9a-f]{40} # v"` | `0` (every third-party action is SHA-pinned with a version comment) |
| 6 | `sleep 60; gh run list --branch feat/ci-cleanup --event pull_request --json name,status,conclusion,headSha,databaseId --jq ".[] \| select(.headSha==\"$(git rev-parse HEAD)\") \| \"\(.name) \(.databaseId) \(.status) \(.conclusion)\""` | at least one line starting with `Web `; no line starting with `ci ` |
| 7 | `gh run watch <databaseId of the Web line> --exit-status; echo "exit $?"` (allow up to 20 minutes) | `exit 0` |
| 8 | `gh run view <databaseId> --json jobs --jq '.jobs[] \| "\(.name) \(.conclusion)"'` | four lines: `check success`, `test success`, `mvp success`, `ci success` |
| 9 | `gh run view <databaseId> --json jobs --jq '[.jobs[] \| {n:.name, s:.startedAt}] \| sort_by(.s) \| .[0].n, .[-1].n'` | `check` then `ci` (check started first, ci started last) |
| 10 | `gh pr checks $(gh pr list --head feat/ci-cleanup --json number --jq '.[0].number') 2>/dev/null \| grep -c "^Web / ci"` or, if `gh pr checks` prints nothing yet, `gh api repos/HeliosSoftware/titration/commits/$(git rev-parse HEAD)/check-runs --jq '.check_runs[].name' \| grep -c '^ci$'` | `1` or more |

Step 3 of the spec's acceptance (a red `check` skips the tests) is observed in ticket 02's validation on a deliberate breakage; it is not repeated here.

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Nothing. The branch, the pull request and the runs stay.

Note (orchestrator, 2026-10-29): `gh run list --workflow <file>` answers 404 until the file exists on `main`; the steps select runs by branch, event and workflow `name` instead.
