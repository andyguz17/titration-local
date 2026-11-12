# Validation 02 · The list tolerates a Conversation without an origin

Feature: `health-version-and-fixes` · Epic: `01-conversation-origin` · Ticket: `02-web-origin-guard`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/health-version-and-fixes.
```

Ready when: `pnpm --filter @titration/web check` has been run once by the orchestrator (the OpenAPI types exist).

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/web exec vitest run src/shell/AllConversations.test.tsx -t "without an origin" 2>&1 \| tail -8` | `1 passed`, 0 failed; the test name shown contains `renders a Conversation without an origin under Elsewhere with only its turns` |
| 2 | `pnpm --filter @titration/web exec vitest run src/shell/AllConversations.test.tsx 2>&1 \| tail -8` | All tests of the file pass, including `groups rows by origin page` |
| 3 | `pnpm --filter @titration/web check 2>&1 \| tail -3` | Exit 0, no type errors |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
nothing
```
