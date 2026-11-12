# Validation 02 · Services workflow

Feature: `ci-cleanup` · Epic: `01-ci-by-area` · Ticket: `02-services-workflow`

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

- The draft pull request of ticket 01 exists (`gh pr list --head feat/ci-cleanup` prints a number).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `grep -c "name: Services" .github/workflows/services.yml` | `1` |
| 2 | `grep -cE "^  (check|titration|ingest|mcp|assistant|ci):" .github/workflows/services.yml` | `6` |
| 3 | `grep -cE "pnpm/action-setup|actions/setup-node|actions/setup-dotnet|actions/cache@" .github/workflows/services.yml` | `0` |
| 4 | `grep -c "pnpm turbo run test" .github/workflows/services.yml` | `4` |
| 5 | `sleep 60; gh run list --branch feat/ci-cleanup --event pull_request --json name,status,conclusion,headSha,databaseId --jq ".[] \| select(.headSha==\"$(git rev-parse HEAD)\") \| \"\(.name) \(.databaseId) \(.status) \(.conclusion)\""` | lines for `Web` and `Services` |
| 6 | `gh run watch <databaseId of the Services line>; echo done` (allow up to 30 minutes; the exit code does not matter here) | `done` |
| 7 | `gh run view <databaseId> --json jobs --jq '.jobs[] \| "\(.name) \(.conclusion)"'` | six lines; `check success`, `titration success`, `mcp success`, `assistant success`; `ingest` is `success` or `failure` (not `skipped`, not `cancelled`); `ci` is `success` when ingest is `success` and `failure` otherwise |
| 8 | `gh run view <databaseId> --json jobs --jq '[.jobs[] \| {n:.name, s:.startedAt}] \| sort_by(.s) \| .[0].n, .[-1].n'` | `check` then `ci` |
| 9 | Deliberate breakage on a throwaway branch, never on `feat/ci-cleanup`: `git switch -c scratch/ci-validation-$(date +%s); printf '\n#error ci-cleanup validation breakage\n' >> services/mcp/Program.cs; git commit -qam "chore: scratch breakage for CI validation"; git push -u origin HEAD; gh pr create --draft --base main --head "$(git branch --show-current)" --title "scratch: CI validation breakage" --body "Throwaway, closed by the validator."; sleep 60; gh run list --branch "$(git branch --show-current)" --event pull_request --json name,databaseId --jq '.[] \| "\(.name) \(.databaseId)"'` | a `Services` line for the scratch branch |
| 10 | `gh run watch <new databaseId>; gh run view <new databaseId> --json jobs --jq '.jobs[] \| "\(.name) \(.conclusion)"'` | `check failure`; `titration`, `ingest`, `mcp`, `assistant` all `skipped`; `ci failure` |
| 11 | `B=$(git branch --show-current); gh pr close "$B" --delete-branch; git switch feat/ci-cleanup; git branch -D "$B" 2>/dev/null; git status --short; git log --oneline -1` | the scratch pull request is closed and its branch deleted on origin; the tree is clean on `feat/ci-cleanup` and its HEAD is the same as in Preconditions (no scratch commit, no revert) |

If `services/mcp/Program.cs` does not exist, use any `.cs` file under `services/mcp/` that `ls services/mcp/*/Program.cs` lists, and report which.

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

The scratch commit and its revert stay in history (two commits, net zero diff). The runs stay.

Note (orchestrator, 2026-10-29): `gh run list --workflow <file>` answers 404 until the file exists on `main`; the steps select runs by branch, event and workflow `name` instead.
