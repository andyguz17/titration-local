# Validation 03 · ci.yml: images, Compose, Terraform and artboards

Feature: `ci-release-compose` · Epic: `03-ci-workflow` · Ticket: `03-ci-images-infra-artboards`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Work in `/home/andres/Helios/titration/.claude/worktrees/ci-release-compose`. `gh auth status` logged in. The ticket's commit is on the branch.

```sh
git push origin feat/ci-release-compose
gh pr view --json number,isDraft
```

Ready when: the push succeeded and `gh pr view` prints the draft pull request.

## Preconditions

- A CI run exists for the current `HEAD` (compare `gh run list --branch feat/ci-release-compose --event pull_request --limit 1 --json headSha -q '.[0].headSha'` with `git rev-parse HEAD`; wait up to five times 30 seconds).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `ID=$(gh run list --branch feat/ci-release-compose --event pull_request --limit 1 --json databaseId -q '.[0].databaseId'); echo $ID > /tmp/ci-id; gh run watch $ID --exit-status --interval 60 > /dev/null; echo "exit $?"` (allow up to 90 minutes) | `exit 0` |
| 2 | `gh run view $(cat /tmp/ci-id) --json jobs -q '.jobs[] \| "\(.name) \(.conclusion)"' \| sort` | includes `artboards success`, `compose success`, `images (assistant) success`, `images (fhir-load) success`, `images (ingest) success`, `images (mcp) success`, `images (titration) success`, `images (web) success`, `terraform success`, and every other line ends in `success` |
| 3 | `for n in titration ingest web assistant mcp; do J=$(gh run view $(cat /tmp/ci-id) --json jobs -q ".jobs[] \| select(.name==\"images ($n)\") \| .databaseId"); gh run view $(cat /tmp/ci-id) --log --job $J \| grep -c -E '"service"\|"status"\|ok'; done` | five numbers, each `1` or more |
| 4 | `J=$(gh run view $(cat /tmp/ci-id) --json jobs -q '.jobs[] \| select(.name=="compose") \| .databaseId'); gh run view $(cat /tmp/ci-id) --log --job $J > /tmp/compose.log; grep -c "config" /tmp/compose.log; grep -c ":latest" /tmp/compose.log` | `1` or more, then `0` |
| 5 | `J=$(gh run view $(cat /tmp/ci-id) --json jobs -q '.jobs[] \| select(.name=="terraform") \| .databaseId'); gh run view $(cat /tmp/ci-id) --log --job $J \| grep -c "Success! The configuration is valid."` | `1` |
| 6 | `J=$(gh run view $(cat /tmp/ci-id) --json jobs -q '.jobs[] \| select(.name=="artboards") \| .databaseId'); gh run view $(cat /tmp/ci-id) --log --job $J \| grep -c "check_dc.py"` | `1` or more |
| 7 | `grep -c "push: false" .github/workflows/ci.yml; grep -c -E "login-action\|ghcr.io" .github/workflows/ci.yml` | `1` and `0` |
| 8 | `gh run view $(cat /tmp/ci-id) --json createdAt,updatedAt -q '((.updatedAt \| fromdateiso8601) - (.createdAt \| fromdateiso8601)) / 60 \| floor'` | a number of minutes; report it |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`. For step 2, name every job whose conclusion is not `success`.

## Teardown

```sh
rm -f /tmp/ci-id /tmp/compose.log
```


Note (orchestrator, 2026-10-28): `gh run list --workflow <file>` resolves the workflow on the default branch and answers 404 until the file is merged to `main`, so the steps select the run by event and branch instead.
