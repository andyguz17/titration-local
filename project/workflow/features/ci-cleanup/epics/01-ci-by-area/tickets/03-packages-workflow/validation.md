# Validation 03 · Packages workflow

Feature: `ci-cleanup` · Epic: `01-ci-by-area` · Ticket: `03-packages-workflow`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Work in `/home/andres/Helios/titration/.claude/worktrees/ci-cleanup`. The ticket is committed on `feat/ci-cleanup`.

```sh
git branch --show-current
git status --short
git push
```

Ready when: the branch is `feat/ci-cleanup`, the tree is clean and the push succeeded (or printed "Everything up-to-date").

## Preconditions

- The draft pull request exists (`gh pr list --head feat/ci-cleanup` prints a number).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `grep -c "name: Packages" .github/workflows/packages.yml` | `1` |
| 2 | `grep -cE "^  (check|fhir-load|transforms|ci):" .github/workflows/packages.yml` | `4` |
| 3 | `grep -cE "pnpm/action-setup|actions/setup-node|astral-sh/setup-uv" .github/workflows/packages.yml` | `0` |
| 4 | `sleep 60; gh run list --branch feat/ci-cleanup --event pull_request --json name,status,conclusion,headSha,databaseId --jq ".[] \| select(.headSha==\"$(git rev-parse HEAD)\") \| \"\(.name) \(.databaseId) \(.status) \(.conclusion)\""` | a `Packages` line |
| 5 | `gh run watch <databaseId of the Packages line> --exit-status; echo "exit $?"` (allow up to 20 minutes) | `exit 0` |
| 6 | `gh run view <databaseId> --json jobs --jq '.jobs[] \| "\(.name) \(.conclusion)"'` | `check success`, `fhir-load success`, `transforms success`, `ci success` |
| 7 | `gh run view <databaseId> --json jobs --jq '[.jobs[] \| {n:.name, s:.startedAt}] \| sort_by(.s) \| .[0].n, .[-1].n'` | `check` then `ci` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Nothing.

Note (orchestrator, 2026-10-29): `gh run list --workflow <file>` answers 404 until the file exists on `main`; the steps select runs by branch, event and workflow `name` instead.
