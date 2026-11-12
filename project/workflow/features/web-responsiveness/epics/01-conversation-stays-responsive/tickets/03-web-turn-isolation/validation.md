# Validation 03 · Only the streaming turn re-renders

Feature: `web-responsiveness` · Epic: `01-conversation-stays-responsive` · Ticket: `03-web-turn-isolation`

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
| 2 | `pnpm --filter @titration/web exec vitest run src/shell/AssistantConversation.isolation.test.tsx --reporter=verbose` | Exit code 0. The output lists as passed: "a delta on the last turn does not render the earlier turns", "a delta on the last turn processes only its answer", "a new turn renders only itself" |
| 3 | `pnpm --filter @titration/web check` | Exit code 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
nothing
```
