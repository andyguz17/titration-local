# Validation 04 · Images workflow and the build-image action

Feature: `ci-cleanup` · Epic: `01-ci-by-area` · Ticket: `04-images-workflow-and-build-image-action`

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
| 1 | `ls .github/actions/build-image/` | contains `action.yml` |
| 2 | `grep -c "name: Images" .github/workflows/images.yml` | `1` |
| 3 | `grep -cE "^  (image|compose|ci):" .github/workflows/images.yml` | `3` |
| 4 | `grep -c "uses: ./.github/actions/build-image" .github/workflows/images.yml .github/workflows/release.yml` | `.github/workflows/images.yml:1` and `.github/workflows/release.yml:1` |
| 5 | `grep -c "docker/build-push-action" .github/workflows/images.yml .github/workflows/release.yml .github/actions/build-image/action.yml` | `0`, `0` and `1` |
| 6 | `grep -c "/health" .github/workflows/images.yml .github/workflows/release.yml .github/actions/build-image/action.yml` | `0`, `0` and `1` or more |
| 7 | `grep -E "uses: [^./]" .github/workflows/images.yml .github/workflows/release.yml .github/actions/build-image/action.yml \| grep -vcE "@[0-9a-f]{40} # v"` | `0` |
| 8 | `grep -c "contents: write" .github/workflows/release.yml` | `1` |
| 9 | `sleep 60; gh run list --branch feat/ci-cleanup --event pull_request --json name,status,conclusion,headSha,databaseId --jq ".[] \| select(.headSha==\"$(git rev-parse HEAD)\") \| \"\(.name) \(.databaseId) \(.status) \(.conclusion)\""` | an `Images` line |
| 10 | `gh run watch <databaseId of the Images line> --exit-status; echo "exit $?"` (allow up to 40 minutes) | `exit 0` |
| 11 | `gh run view <databaseId> --json jobs --jq '.jobs[] \| "\(.name) \(.conclusion)"' \| sort` | eight lines, all ending in `success`: `ci`, `compose`, and `image (assistant)`, `image (fhir-load)`, `image (ingest)`, `image (mcp)`, `image (titration)`, `image (web)` |
| 12 | `gh run view <databaseId> --log 2>/dev/null \| grep "image (fhir-load)" \| grep -c -- "--help"` | `1` or more (the smoke of the command-line image is `--help`) |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Nothing.

Note (orchestrator, 2026-10-29): `gh run list --workflow <file>` answers 404 until the file exists on `main`; the steps select runs by branch, event and workflow `name` instead.
