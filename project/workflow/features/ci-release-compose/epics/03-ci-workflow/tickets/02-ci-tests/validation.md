# Validation 02 · ci.yml: the test jobs

Feature: `ci-release-compose` · Epic: `03-ci-workflow` · Ticket: `02-ci-tests`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Work in `/home/andres/Helios/titration/.claude/worktrees/ci-release-compose`. `gh auth status` logged in. The ticket's commit is on the branch.

```sh
git push origin feat/ci-release-compose
gh pr view --json number,isDraft
```

Ready when: the push printed the new commit range (or `Everything up-to-date` if already pushed) and `gh pr view` prints the draft pull request.

## Preconditions

- A CI run exists for the current `HEAD` (triggered by the push above). If `gh run list --branch feat/ci-release-compose --event pull_request --limit 1 --json headSha -q '.[0].headSha'` differs from `git rev-parse HEAD`, wait 30 seconds and check again, up to five times.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `ID=$(gh run list --branch feat/ci-release-compose --event pull_request --limit 1 --json databaseId -q '.[0].databaseId'); echo $ID > /tmp/ci-id; gh run watch $ID --exit-status --interval 60 > /dev/null; echo "exit $?"` (allow up to 90 minutes) | `exit 0` |
| 2 | `gh run view $(cat /tmp/ci-id) --json jobs -q '.jobs[] \| "\(.name) \(.conclusion)"' \| sort` | lines `check-and-build success`, `test-ingest success`, `test-mcp success`, `test-node success`, `test-titration success`, `test-transforms success` (other lines may exist) |
| 3 | `J=$(gh run view $(cat /tmp/ci-id) --json jobs -q '.jobs[] \| select(.name=="test-titration") \| .databaseId'); gh run view $(cat /tmp/ci-id) --log --job $J > /tmp/tt.log; grep -c "titration-analysis-runtime:1" /tmp/tt.log; grep -c "titration-transform-runtime:1" /tmp/tt.log; grep -c "Failed: *0" /tmp/tt.log` | three numbers, each `1` or more |
| 4 | `J=$(gh run view $(cat /tmp/ci-id) --json jobs -q '.jobs[] \| select(.name=="test-ingest") \| .databaseId'); gh run view $(cat /tmp/ci-id) --log --job $J \| grep -c "Failed: *0"` | `1` or more |
| 5 | `grep -c "continue-on-error" .github/workflows/ci.yml; grep -c -E -- "--skip" .github/workflows/ci.yml` | `0` and `0` |
| 6 | `grep -c "upload-artifact" .github/workflows/ci.yml; grep -c "if: failure()" .github/workflows/ci.yml` | both `3` or more |
| 7 | `gh run view $(cat /tmp/ci-id) --json jobs -q '[.jobs[] \| select(.name \| startswith("test-"))] \| map((.completedAt \| fromdateiso8601) - (.startedAt \| fromdateiso8601)) \| max'` | a number of seconds under `3600`; report it |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`. For step 2, name every job whose conclusion is not `success`.

## Teardown

```sh
rm -f /tmp/ci-id /tmp/tt.log
```


Note (orchestrator, 2026-10-28): `gh run list --workflow <file>` resolves the workflow on the default branch and answers 404 until the file is merged to `main`, so the steps select the run by event and branch instead.
