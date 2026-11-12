# Validation 05 · Infra workflow and the docs

Feature: `ci-cleanup` · Epic: `01-ci-by-area` · Ticket: `05-infra-workflow-and-docs`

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
| 1 | `grep -c "name: Infra" .github/workflows/infra.yml` | `1` |
| 2 | `grep -cE "^  (terraform|ci):" .github/workflows/infra.yml` | `2` |
| 3 | `grep -rc "artboards" .github/ \| grep -v ":0"` | nothing printed |
| 4 | `grep -n "Amendment (2026-10-29)" docs/decisions/0023-ci-release-and-compose-stack.md` | one line |
| 5 | `grep -c "Accepted, amended 2026-10-29" docs/decisions/0023-ci-release-and-compose-stack.md docs/decisions/README.md` | `1` and `1` |
| 6 | `grep -cE "Web / ci|Services / ci|Packages / ci|Images / ci|Infra / ci" docs/decisions/0023-ci-release-and-compose-stack.md` | `1` or more |
| 7 | `grep -ciE "registry" docs/decisions/0023-ci-release-and-compose-stack.md` | `1` or more |
| 8 | `grep -n "\.github/" AGENTS.md \| grep -cE "web.yml.*services.yml.*packages.yml.*images.yml.*infra.yml"` | `1` |
| 9 | `grep -c "check_dc.py" .agents/skills/pre-push/SKILL.md` | `1` or more |
| 10 | `sleep 60; gh run list --branch feat/ci-cleanup --event pull_request --json name,status,conclusion,headSha,databaseId --jq ".[] \| select(.headSha==\"$(git rev-parse HEAD)\") \| \"\(.name) \(.databaseId) \(.status) \(.conclusion)\""` | an `Infra` line |
| 11 | `gh run watch <databaseId of the Infra line> --exit-status; echo "exit $?"` (allow up to 10 minutes) | `exit 0` |
| 12 | `gh run view <databaseId> --json jobs --jq '.jobs[] \| "\(.name) \(.conclusion)"'` | `terraform success` and `ci success` |
| 13 | `gh api repos/HeliosSoftware/titration/commits/$(git rev-parse HEAD)/check-runs --jq '.check_runs[] \| select(.name=="ci") \| .conclusion' \| sort \| uniq -c` | a single line whose count is `5` (five `ci` checks on this commit, all with the same conclusion); if not all are `success`, report which workflow is not, from `gh run list` of step 10 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Nothing.

Note (orchestrator, 2026-10-29): `gh run list --workflow <file>` answers 404 until the file exists on `main`; the steps select runs by branch, event and workflow `name` instead. Step 13 may show `Services / ci` as `failure` until epic 02 lands; that is reported, not a failure of this ticket, when every other `ci` is `success`.
