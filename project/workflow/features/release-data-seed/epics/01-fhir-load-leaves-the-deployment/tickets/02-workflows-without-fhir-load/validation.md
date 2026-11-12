# Validation 02 · Workflows without fhir-load

Feature: `release-data-seed` · Epic: `01-fhir-load-leaves-the-deployment` · Ticket: `02-workflows-without-fhir-load`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run from the worktree `/home/andres/Helios/titration/.claude/worktrees/release-data-seed`. No server needed.

```sh
node --version
```

Ready when: a Node version prints.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `grep -n "fhir-load" .github/workflows/images.yml .github/workflows/release.yml .github/actions/*/action.yml; echo "rc=$?"` | No matching lines; prints `rc=1` (`packages.yml` still tests the development package; that is expected) |
| 2 | `grep -n "name: titration,\|name: ingest,\|name: web,\|name: assistant,\|name: mcp," .github/workflows/images.yml \| wc -l` | Prints `5` |
| 3 | `grep -n "name: titration,\|name: ingest,\|name: web,\|name: assistant,\|name: mcp," .github/workflows/release.yml \| wc -l` | Prints `5` |
| 4 | `grep -n 'port: ""' .github/workflows/images.yml .github/workflows/release.yml; echo "rc=$?"` | No matching lines; prints `rc=1` |
| 5 | `grep -n -i "sample\|SEED_SAMPLES" .github/workflows/*.yml; echo "rc=$?"` | No matching lines; prints `rc=1` |
| 6 | `grep -n "FRESH_DEPLOY" .github/workflows/release.yml \| wc -l` | Prints a number of at least `2` (the env default and the `if`) |
| 7 | `grep -n "down -v" .github/workflows/release.yml` | One line, containing `--profile assistant down -v --remove-orphans` and not `sample` |
| 8 | `grep -n -e "--help" .github/actions/build-image/action.yml; echo "rc=$?"` | No matching lines; prints `rc=1` |
| 9 | `grep -n -A3 "^  port:" .github/actions/build-image/action.yml` | The lines include `required: true` |
| 10 | `for f in .github/workflows/*.yml; do node -e "const y=require('yaml');y.parse(require('node:fs').readFileSync(process.argv[1],'utf8'))" "$f" \|\| echo "BAD $f"; done; echo done` | Prints only `done`, no `BAD` line |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Nothing to tear down.
