# Validation 01 · The offer no longer knows an option on the page

Feature: `assistant-options-non-chart` · Epic: `02-only-new-things` · Ticket: `01-offer-only-new`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/assistant-options-non-chart.
```

Ready when: `git -C /home/andres/Helios/titration/.claude/worktrees/assistant-options-non-chart status` answers.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `grep -rn 'onPage\|isOnPage\|onPageIdsOf' services/assistant/src/conversation/tools services/assistant/src/conversation/send-turn services/assistant/src/conversation/resume-turn` in /home/andres/Helios/titration/.claude/worktrees/assistant-options-non-chart | prints nothing |
| 2 | `grep -n 'stays\b.*:\|leaves\b.*:' services/assistant/src/conversation/tools/offer-options.ts \| grep -v '^\s*[0-9]*:\s*\*\|//'` | prints nothing |
| 3 | Run `pnpm --filter @titration/assistant exec vitest run src/conversation/tools/offer-options.spec.ts --reporter=verbose` | exit code 0 and the output lists at least one passed test whose name contains "not drawn" and none whose name contains "on the page" |
| 4 | Run `pnpm --filter @titration/assistant test` | exit code 0 |
| 5 | Run `pnpm --filter @titration/assistant check` | exit code 0 |
| 6 | `grep -c 'withdrawn' docs/decisions/0045-assistant-offers-options-inside-the-analysis.md` and `grep -c 'not drawn' ` on the same file | 1 or more for each |
| 7 | `grep -n 'onPage' docs/decisions/0045-assistant-offers-options-inside-the-analysis.md` | prints nothing, or only lines of the amendment that says it was withdrawn |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
