# Validation 02 · The service marks the step done

Feature: `assistant-reliability` · Epic: `02-validator-writes-ok` · Ticket: `02-service-marks-the-step-done`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run from the worktree root `/home/andres/Helios/titration/.claude/worktrees/assistant-reliability`.

```sh
pnpm --filter @titration/assistant check
```

Ready when: the command exits 0.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/assistant exec vitest run --reporter=verbose src/conversation/tools/plan-step.spec.ts 2>&1 \| grep -c -i "is not done\|not run\|changed after its last run\|give its blockId"` | At least 4 |
| 2 | `grep -c "not-run\|changed-after-run" services/assistant/README.md` | At least 1 |
| 3 | `grep -n -i "is not done" services/assistant/README.md` | At least one line |
| 4 | `pnpm --filter @titration/assistant test` | Exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

None.
