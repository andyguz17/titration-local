# Validation 01 · One CI workflow by area

Feature: `ci-minutes` · Epic: `01-ci-by-area` · Ticket: `01-ci-workflow`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run from the worktree root `/home/andres/Helios/titration/.claude/worktrees/ci-minutes` in Git Bash. No server is needed. Go 1.26 and Python 3 are installed; the first actionlint step downloads the tool once (network).

```sh
git status --short
MSYS_NO_PATHCONV=1 git show origin/main:.github/workflows/images.yml | awk '/^  compose:$/{f=1} f && /^    steps:$/{exit} f && /^      [A-Z_]+: /{print}' | sort > /tmp/compose-env-before.txt
```

Ready when: the first command prints changed files without error and `wc -l < /tmp/compose-env-before.txt` prints `15`.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `ls .github/workflows` | exactly two names: `ci.yml` and `release.yml` |
| 2 | `go run github.com/rhysd/actionlint/cmd/actionlint@v1.7.7 -no-color .github/workflows/ci.yml; echo "exit $?"` | no finding printed, last line `exit 0` |
| 3 | `grep -nE "^  [a-z-]+:$" .github/workflows/ci.yml \| sed -E 's/^[0-9]+:  //'` | exactly these eight lines in this order: `changes:`, `web:`, `titration:`, `ingest:`, `mcp-assistant:`, `packages:`, `compose:`, `image:` |
| 4 | `grep -cE "^  (check\|ci\|test\|mvp\|mcp\|assistant\|fhir-load\|transforms):$" .github/workflows/ci.yml` | prints `0` |
| 5 | `grep -nE "^  (pull_request\|workflow_call\|workflow_dispatch\|push):" .github/workflows/ci.yml \| sed -E 's/^[0-9]+:  //'` | three lines: `pull_request:`, `workflow_call:`, `workflow_dispatch:`; no `push:` |
| 6 | `grep -c "default: false" .github/workflows/ci.yml; grep -c "default: true" .github/workflows/ci.yml` | prints `2` then `0` |
| 7 | `grep -c "dorny/paths-filter@ceb8a2b8f2d89434be7ff52d3de7ec3738c5cc9d" .github/workflows/ci.yml; grep -c "pull-requests: read" .github/workflows/ci.yml` | prints `1` then `1` or more |
| 8 | `grep -c -F -e '**/Dockerfile' -e '**/.dockerignore' -e 'apps/web/Caddyfile' -e 'actions/build-image/' .github/workflows/ci.yml` | prints `4` or more (each of the four image-recipe paths appears in the `images` filter) |
| 9 | `grep -c -i "trx" .github/workflows/ci.yml; grep -c "upload-artifact" .github/workflows/ci.yml` | prints `0` then `0` |
| 10 | `grep -c -F 'name: image (${{ matrix.name }})' .github/workflows/ci.yml; grep -cE "name: (titration\|ingest\|web\|assistant\|mcp)," .github/workflows/ci.yml` | prints `1` then `5` |
| 11 | `awk '/^  compose:$/{f=1} f && /^    steps:$/{exit} f && /^      [A-Z_]+: /{print}' .github/workflows/ci.yml \| sort \| diff - /tmp/compose-env-before.txt; echo "exit $?"` | prints only `exit 0` (no diff) |
| 12 | `grep -c '"ci.yml"' services/ingest/Ingest.Tests/Host/python_runtime_test.py; grep -c '"images.yml"' services/ingest/Ingest.Tests/Host/python_runtime_test.py` | prints `3` then `0` |
| 13 | `python -I services/ingest/Ingest.Tests/Host/python_runtime_test.py . 2>&1 \| tail -5; echo "exit ${PIPESTATUS[0]}"` (allow up to 10 minutes) | lines starting with `PASS`, then `exit 0`. If it exits non-zero, run the same command from `/home/andres/Helios/titration` (main checkout): if that also fails on the same first line, record the line and count this step as passed (platform red, issue #65); if main passes, this step fails |
| 14 | `git status --short \| grep -E "^\?\? [^/]+$"; echo "exit $?"` | prints only `exit 1` (no new file in the root) |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
rm -f /tmp/compose-env-before.txt
```
