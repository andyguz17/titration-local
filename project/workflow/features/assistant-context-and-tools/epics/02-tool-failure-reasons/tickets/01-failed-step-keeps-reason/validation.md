# Validation 01 · Failed step keeps its reason

Feature: `assistant-context-and-tools` · Epic: `02-tool-failure-reasons` · Ticket: `01-failed-step-keeps-reason`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/assistant-context-and-tools.
```

Ready when: `pnpm --filter @titration/assistant exec vitest --version` prints a version.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/assistant exec vitest run src/conversation/infrastructure/strands-event-mapper.spec.ts --reporter=verbose` | Exit code 0; the output has a group "failed step reason" |
| 2 | Read the test titles of that group in the output of step 1 | Passing tests whose titles mention, between them: "is not available to the Block author", "is not available to the Assistant", a refusal keeping its own text, a service message, and "The tool reported an error" only when there is no text |
| 3 | `pnpm --filter @titration/assistant exec vitest run src/conversation/infrastructure/turn-observer.spec.ts --reporter=verbose` | Exit code 0; a passing test title mentions the reason on a failed `assistant.tool` line |
| 4 | `pnpm --filter @titration/assistant test` | Exit code 0 |
| 5 | `pnpm --filter @titration/assistant check` | Exit code 0 |
| 6 | `grep -n "is not available to" services/assistant/README.md` | At least one line |
| 7 | `grep -rn "not found in registry" services/assistant/README.md services/assistant/.agent` | No line |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only.

```sh
nothing
```
