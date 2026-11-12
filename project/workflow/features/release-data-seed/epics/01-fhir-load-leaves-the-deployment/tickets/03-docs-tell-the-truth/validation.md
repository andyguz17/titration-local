# Validation 03 · The documents tell the truth

Feature: `release-data-seed` · Epic: `01-fhir-load-leaves-the-deployment` · Ticket: `03-docs-tell-the-truth`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run from the worktree `/home/andres/Helios/titration/.claude/worktrees/release-data-seed`. No server needed.

```sh
pwd
```

Ready when: the path printed ends in `release-data-seed`.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `grep -rn -i "six deployables\|sixteen\|six images\|six service images\|--profile sample\|SEED_SAMPLES\|fhir-load --help" RELEASING.md infra/README.md infra/compose/README.md .agents/skills/release/SKILL.md README.md CONTRIBUTING.md packages/README.md packages/fhir-load/README.md docs/decisions/0023-ci-release-and-compose-stack.md; echo "rc=$?"` | No matching lines; prints `rc=1` |
| 2 | `grep -n -i "five deployables" RELEASING.md \| wc -l` | At least `1` |
| 3 | `grep -n -i "fourteen" RELEASING.md \| wc -l` | At least `1` |
| 4 | `grep -n -e "--profile" infra/compose/README.md` | Every printed line contains `--profile assistant`; none contains `sample` |
| 5 | `grep -n "titration_postgres-data\|titration_titration-documents\|titration_hie-data" infra/compose/README.md \| wc -l` | At least `1` |
| 6 | `grep -n "TITRATION_SEED_SAMPLES" infra/README.md; echo "rc=$?"` then `grep -c "TITRATION_FRESH_DEPLOY" infra/README.md` | First prints `rc=1`; second prints a number of at least `1` |
| 7 | `grep -n -i "aspire\|by hand" packages/fhir-load/README.md \| wc -l` | At least `1` |
| 8 | `tail -3 docs/decisions/README.md` | A line starting with `2026-10-30` that contains `fhir-load` and `release-data-seed` |
| 9 | `grep -n "release-data-seed\|TPAD" docs/decisions/0025-release-deploys-to-titration-heliossoftware.md \| wc -l` | At least `1` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Nothing to tear down.
