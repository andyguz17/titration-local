# Validation 02 · Stream events are applied once per frame

Feature: `web-responsiveness` · Epic: `01-conversation-stays-responsive` · Ticket: `02-web-stream-batching`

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
| 2 | `pnpm --filter @titration/web exec vitest run src/stores/assistant.batching.test.ts --reporter=verbose` | Exit code 0. The output lists as passed: "many deltas in one frame make one store update", "the final turn equals the unbatched result", "a tool event keeps its place among the text", "Stop flushes pending text and ends at once", "the end of the stream flushes pending text", "thinking deltas are batched the same way", "a hidden page still receives the text" |
| 3 | `pnpm --filter @titration/web exec vitest run src/shell/AssistantFollow.test.tsx --reporter=verbose` | Exit code 0, no failed test |
| 4 | `pnpm --filter @titration/web check` | Exit code 0 |
| 5 | `git status --porcelain -- services` | Prints nothing |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
nothing
```
