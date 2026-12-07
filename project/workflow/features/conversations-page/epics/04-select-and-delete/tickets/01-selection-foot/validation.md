# Validation 01 · The line at the foot for selected rows

Feature: `conversations-page` · Epic: `04-select-and-delete` · Ticket: `01-selection-foot`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/conversations-page.
```

Ready when: `pnpm --version` prints a version.

## Preconditions

- None. Every command runs once and ends by itself (no watch mode).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @helios/ui test -- src/components/selection-foot/selection-foot.test.tsx` | Exit code 0; the output lists `selection-foot.test.tsx` as passed, with at least 3 tests and no failed test |
| 2 | `pnpm --filter @helios/ui check` | Exit code 0 |
| 3 | `pnpm --filter @helios/ui build` | Exit code 0 |
| 4 | `grep -rl "SelectionFoot" packages/ui/dist \| head -1` | Prints one path under `packages/ui/dist` |
| 5 | `pnpm --filter @helios/ui build-storybook` | Exit code 0 |
| 6 | `python3 -c "import json; e=json.load(open('packages/ui/storybook-static/index.json'))['entries']; print(sorted(k for k in e if k.startswith('components-selection-foot--') and e[k]['type']=='story'))"` | The printed list contains `components-selection-foot--default`, `components-selection-foot--failed` and `components-selection-foot--one` |
| 7 | `pnpm --filter @helios/ui test` | Exit code 0, no failed test |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only.

```sh
nothing
```
