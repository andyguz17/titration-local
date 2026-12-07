# Validation 04 · The page in its other states

Feature: `conversations-page` · Epic: `02-page` · Ticket: `04-states`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/conversations-page.
```

Ready when: `pnpm --version` prints a version.

## Preconditions

- None. Commands run once, never in watch mode.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Run `pnpm --filter @titration/web test src/pages/conversations/ConversationsStates.test.tsx --reporter=verbose` | Exit code 0; the output names `ConversationsStates.test.tsx`, at least 6 tests passed, 0 failed, 0 skipped |
| 2 | In the output of step 1, find the test whose name contains "no conversations" | It is listed as passed (acceptance 1) |
| 3 | Find the test whose name contains "loading" | It is listed as passed (acceptance 2) |
| 4 | Find the test whose name contains "the list cannot be read" | It is listed as passed (acceptance 3) |
| 5 | Find the test whose name contains "the Assistant is not available" | It is listed as passed (acceptance 4) |
| 6 | Find the test whose name contains "the head and the filters stay" | It is listed as passed (acceptance 5) |
| 7 | Find the tests whose name contains "Try again" | At least two are listed and all passed (acceptance 6) |
| 8 | Run `pnpm --filter @titration/web check` | Exit code 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only.

```sh
nothing
```
