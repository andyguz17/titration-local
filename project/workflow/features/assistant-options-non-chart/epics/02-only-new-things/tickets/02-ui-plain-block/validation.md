# Validation 02 · The block without the form for what is on the page

Feature: `assistant-options-non-chart` · Epic: `02-only-new-things` · Ticket: `02-ui-plain-block`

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
| 1 | `grep -rn 'On the page today\|Use the \|leaves the page\|leave the page\|unchanged until you choose\|NEW_PREFIX\|ON_PAGE' packages/ui/src/components/options` in /home/andres/Helios/titration/.claude/worktrees/assistant-options-non-chart | prints nothing |
| 2 | `grep -rn 'onPage' packages/ui/src/components/options` | every printed line is about the dots that change the page of options (it has `OptionsDots`, `setPage` or is inside `options-pages.tsx`); none is a prop of an option |
| 3 | `grep -c 'None of these? Say what you want instead' packages/ui/src/components/options/options-offer.tsx` and `grep -c 'not in the analysis yet' ` on the same file | 1 or more for each |
| 4 | Run `pnpm --filter @helios/ui exec vitest run src/components/options --reporter=verbose` | exit code 0; at least one passed test names a choice with nothing drawn (its name has "drawing" or "drawn") |
| 5 | Run `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` | exit code 0 for each |
| 6 | `grep -rniE "['\"\`>][^'\"\`<]*\bfilter(s)?\b[^'\"\`<]*['\"\`<]" packages/ui/src/components/options \| grep -v '\.filter('` | prints nothing |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
