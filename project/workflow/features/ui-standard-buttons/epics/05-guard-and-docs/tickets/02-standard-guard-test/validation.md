# Validation 02 · A test keeps the standard

Feature: `ui-standard-buttons` · Epic: `05-guard-and-docs` · Ticket: `02-standard-guard-test`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

No server is needed. Run in `/home/andres/Helios/titration/.claude/worktrees/ui-standard-buttons`.

Ready when: `ls packages/ui/package.json` prints the path.

## Preconditions

- Dependencies are installed in the worktree (`pnpm install --frozen-lockfile` was run by `/analyze`).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @helios/ui test 2>&1 \| tail -25` | The run ends with every test file passed and no failed test |
| 2 | `pnpm --filter @helios/ui exec vitest run --reporter=verbose 2>&1 \| grep -i -E "corner\|shadow" \| head` | At least one line of a passed test that names corners or shadows |
| 3 | `pnpm --filter @helios/ui check; echo exit=$?` | The last line is `exit=0` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
