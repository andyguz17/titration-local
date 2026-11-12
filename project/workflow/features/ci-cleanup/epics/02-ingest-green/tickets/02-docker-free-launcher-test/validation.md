# Validation 02 · Docker-free launcher test

Feature: `ci-cleanup` · Epic: `02-ingest-green` · Ticket: `02-docker-free-launcher-test`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Work in `/home/andres/Helios/titration/.claude/worktrees/ci-cleanup`. The ticket is committed on `feat/ci-cleanup`.

```sh
git branch --show-current
git status --short
git push
docker info >/dev/null 2>&1; echo "docker $?"
```

Ready when: the branch is `feat/ci-cleanup`, the tree is clean, the push succeeded (or printed "Everything up-to-date"). Note what `docker <n>` printed: a non-zero number means Docker is stopped, which is the preferred state for step 1; if it is `0`, run step 1 anyway and report that Docker was running.

## Preconditions

- Python 3.12 on PATH as `python` (`python --version`).
- The draft pull request exists (`gh pr list --head feat/ci-cleanup` prints a number).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `python -I services/ingest/Ingest.Tests/Profiles/hfs_network_test.py 2>&1 \| tail -3` | the last line is `OK`, and a line `Ran 3 tests` appears |
| 2 | `grep -c '"docker"' services/ingest/Ingest.Tests/Profiles/hfs_network_test.py` | `0` |
| 3 | `grep -c "Networks" services/ingest/Profiles/launch_hfs.py` | `1` or more |
| 4 | `grep -c "Actual_Docker_construction" services/ingest/Ingest.Tests/Profiles/ProfileModelTests.cs` | `0` |
| 5 | `grep -c "hfs_network_test.py" services/ingest/Ingest.Tests/Profiles/ProfileModelTests.cs` | `1` |
| 6 | `grep -c "^2026-10-29:" docs/decisions/0023-ci-release-and-compose-stack.md` | `3` or more (the two runner lines already there plus this ticket's) |
| 7 | `grep -c "2026-10-29" services/ingest/Profiles/runtime.md` | `1` or more |
| 8 | `grep -c "e0bd5cb35f99" services/ingest/Profiles/setup.py` | `4`, the same count as `git show origin/main:services/ingest/Profiles/setup.py | grep -c "e0bd5cb35f99"` (the pin is untouched) |
| 9 | `sleep 60; gh run list --branch feat/ci-cleanup --event pull_request --json name,status,conclusion,headSha,databaseId --jq ".[] \| select(.headSha==\"$(git rev-parse HEAD)\") \| \"\(.name) \(.databaseId) \(.status) \(.conclusion)\""` | a `Services` line |
| 10 | `gh run watch <databaseId of the Services line> --exit-status; echo "exit $?"` (allow up to 30 minutes) | `exit 0` |
| 11 | `gh run view <databaseId> --json jobs --jq '.jobs[] \| "\(.name) \(.conclusion)"'` | six lines, all `success`, including `ingest success` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Nothing.

Note (orchestrator, 2026-10-29): `gh run list --workflow <file>` answers 404 until the file exists on `main`; the steps select runs by branch, event and workflow `name` instead.
