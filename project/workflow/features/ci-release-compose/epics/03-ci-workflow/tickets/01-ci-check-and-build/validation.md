# Validation 01 · ci.yml: triggers, toolchains, check and build

Feature: `ci-release-compose` · Epic: `03-ci-workflow` · Ticket: `01-ci-check-and-build`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Work in `/home/andres/Helios/titration/.claude/worktrees/ci-release-compose`. `gh auth status` must report a logged-in account with access to `HeliosSoftware/titration`. The ticket's commit must be on the branch (`git log --oneline -1` shows a commit touching `.github/workflows/ci.yml`: `git log --oneline -1 -- .github/workflows/ci.yml` prints one line).

```sh
git push -u origin feat/ci-release-compose
gh pr view --json number,isDraft 2>/dev/null || gh pr create --draft --base main --title "feat: CI, release and the Compose stack" --body "Draft opened to run CI during validation; the final description follows the template."
```

Ready when: `gh pr view --json number,isDraft` prints a number and `"isDraft":true`.

## Preconditions

- The push above happened in this validation (so a `pull_request` run exists for the latest commit).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `sleep 20; gh run list --branch feat/ci-release-compose --event pull_request --limit 1 --json databaseId,event,headSha -q '.[0]' \| tee /tmp/ci-run.json` | a JSON object with a `databaseId`, `"event":"pull_request"`, and `headSha` equal to `git rev-parse HEAD` |
| 2 | `ID=$(grep -o '"databaseId":[0-9]*' /tmp/ci-run.json \| cut -d: -f2); gh run watch $ID --exit-status --interval 30 > /dev/null; echo "exit $?"` (allow up to 60 minutes) | `exit 0` |
| 3 | `ID=$(grep -o '"databaseId":[0-9]*' /tmp/ci-run.json \| cut -d: -f2); gh run view $ID --json jobs -q '.jobs[] \| "\(.name) \(.conclusion)"'` | a line `check-and-build success` |
| 4 | `ID=$(grep -o '"databaseId":[0-9]*' /tmp/ci-run.json \| cut -d: -f2); gh run view $ID --log --job $(gh run view $ID --json jobs -q '.jobs[] \| select(.name=="check-and-build") \| .databaseId') > /tmp/ci-job.log; grep -c -E "pnpm install --frozen-lockfile\|pnpm check\|pnpm build" /tmp/ci-job.log; grep -c -E "10\.[0-9]+\.[0-9]+" /tmp/ci-job.log` | first number `3` or more; second number `1` or more |
| 5 | `grep -c "cancel-in-progress" .github/workflows/ci.yml; grep -c "node-version-file" .github/workflows/ci.yml; grep -c -E "node-version: *['\"]?[0-9]\|pnpm.*version: *['\"]?[0-9]" .github/workflows/ci.yml` | `1`, then `1` or more, then `0` |
| 6 | `git status --short \| grep -E "^\?\? [^/]+$"; echo "exit $?"` | prints only `exit 1` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
rm -f /tmp/ci-run.json /tmp/ci-job.log
```

The draft pull request stays open: later tickets and the `/execute` orchestrator use it.


Note (orchestrator, 2026-10-28): `gh run list --workflow <file>` resolves the workflow on the default branch and answers 404 until the file is merged to `main`, so the steps select the run by event and branch instead.
