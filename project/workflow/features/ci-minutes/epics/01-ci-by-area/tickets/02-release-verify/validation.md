# Validation 02 · The release verifies first

Feature: `ci-minutes` · Epic: `01-ci-by-area` · Ticket: `02-release-verify`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

This validation checks the text of `release.yml`. Only a `v*` tag runs that workflow, and no tag is pushed here: whether `verify` really runs first and a pre-release really skips `deploy` is proven by the next rehearsal tag (epic `01-ci-by-area`, scenario S4, RELEASING step 2). A PASS here means the file is well-formed and wired as specified, not that it has run.

## Setup

Run from the worktree root `/home/andres/Helios/titration/.claude/worktrees/ci-minutes` in Git Bash. No server is needed.

```sh
git status --short
```

Ready when: the command prints changed files without error.

## Preconditions

- `.github/workflows/ci.yml` exists (ticket `01-ci-workflow` done): `test -f .github/workflows/ci.yml && echo ok` prints `ok`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `go run github.com/rhysd/actionlint/cmd/actionlint@v1.7.7 -no-color .github/workflows/release.yml .github/workflows/ci.yml; echo "exit $?"` | no finding printed, last line `exit 0` |
| 2 | `awk '/^jobs:$/{f=1;next} f && /^  [a-z]+:$/{sub(/^  /,""); print}' .github/workflows/release.yml` | exactly six lines in this order: `verify:`, `images:`, `runtimes:`, `bundle:`, `release:`, `deploy:` |
| 3 | `awk '/^  verify:$/{f=1;next} /^  [a-z]+:$/{f=0} f' .github/workflows/release.yml \| grep -E "uses:\|images:\|contents:\|pull-requests:" \| sed -E 's/^ +//'` | four lines: `uses: ./.github/workflows/ci.yml`, `contents: read`, `pull-requests: read`, `images: false` (any order) |
| 4 | `grep -c "needs: \[verify\]" .github/workflows/release.yml` | prints `3` |
| 5 | `for j in images runtimes bundle; do awk -v j="$j" '$0=="  "j":"{f=1;next} /^  [a-z]+:$/{f=0} f' .github/workflows/release.yml \| grep -q "needs: \[verify\]" && echo "ok $j" \|\| echo "MISSING $j"; done` | three lines `ok images`, `ok runtimes`, `ok bundle` |
| 6 | `grep -c "needs: \[images, runtimes, bundle\]" .github/workflows/release.yml; grep -c "needs: \[release\]" .github/workflows/release.yml; grep -c "contains(github.ref_name, '-')" .github/workflows/release.yml` | prints `1`, `1`, then `2` |
| 7 | `grep -c "softprops/action-gh-release" .github/workflows/release.yml; grep -c "runs-on: \[Deploy\]" .github/workflows/release.yml` | prints `1` then `1` |
| 8 | `python -I services/ingest/Ingest.Tests/Host/python_runtime_test.py . 2>&1 \| tail -3; echo "exit ${PIPESTATUS[0]}"` (allow up to 10 minutes) | last line `exit 0`. If non-zero, run the same command from `/home/andres/Helios/titration`: if main fails on the same first line, count this step as passed (platform red, issue #65); if main passes, this step fails |
| 9 | `git status --short \| grep -E "^\?\? [^/]+$"; echo "exit $?"` | prints only `exit 1` |

## Pass

Every step's "Expect" matched. Report additionally, in one line: "runtime behaviour not exercised; proven by the next rehearsal tag (epic S4)".

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

None.
