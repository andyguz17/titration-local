# Validation 01 · The block list ignores text deltas

Feature: `web-responsiveness` · Epic: `02-analysis-page-stays-responsive` · Ticket: `01-web-block-list-isolation`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/web-responsiveness.
```

Ready when: `node --version` prints v26 after `. /home/andres/Helios/titration/.claude/toolchain/env.sh`.

## Preconditions

- Every command below is prefixed with `. /home/andres/Helios/titration/.claude/toolchain/env.sh && `.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/web test` | Exit code 0, no failed test |
| 2 | `pnpm --filter @titration/web exec vitest run src/pages/analyses/BlockList.isolation.test.tsx --reporter=verbose` | Exit code 0. The output lists as passed: "a text delta does not render the block rows", "asking from another block moves the mark", "a new Conversation on a block raises its count by one" |
| 3 | `pnpm --filter @titration/web check` | Exit code 0 |
| 4 | `grep -c "issues/124" ROADMAP.md` | Prints 1 |
| 5 | `sed -n '/0 · Decided fixes/,/^\*\*1 · /p' ROADMAP.md \| grep -c "issues/124"` | Prints 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
nothing
```
