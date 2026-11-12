# Validation 03 · Conversation about a selection

Feature: `assistant-selection-ask` · Epic: `01-selection-bar` · Ticket: `03-conversation-about-selection`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/assistant-selection-ask`.

```sh
pnpm install --frozen-lockfile
```

Ready when: the install ends without errors.

## Preconditions

- None. The store action has no visible trigger until ticket 04; its behaviour is checked through the test suite.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/web check` | Exit code 0 |
| 2 | `pnpm --filter @titration/web test --reporter=verbose` | Exit code 0; passing tests whose titles contain `about a selection`, among them one where the composer reads the chip `Selected text` with a button `Remove Selected text from context`, one where removing it brings the page chip back, and one where the tab reads `Selected text` |
| 3 | `grep -rn "Remove .* from context\|Remove \${" apps/web/src/shell/AssistantComposer.tsx` | At least one line (the remove button carries its accessible name) |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# nothing to stop
```
