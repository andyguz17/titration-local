# Validation 01 · `SidebarCollapseButton` in `@helios/ui`

Feature: `shell-sidebar-collapse` · Epic: `02-control-and-shortcut` · Ticket: `01-ui-foot-control`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/shell-sidebar-collapse.
```

Ready when: `pnpm --version` prints a version.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @helios/ui check; echo exit=$?` | `exit=0` |
| 2 | `pnpm --filter @helios/ui test; echo exit=$?` | `exit=0`, no failed test |
| 3 | `pnpm --filter @helios/ui exec vitest run src/components/sidebar --reporter=verbose 2>&1 \| grep -c 'collapse button: '` | `4` or more |
| 4 | `pnpm --filter @helios/ui exec vitest run src/components/sidebar --reporter=verbose 2>&1 \| grep 'collapse button: '` | Four lines, each marked passed, with the titles: `says Collapse menu when expanded and collapses on click`, `says Expand menu in the rail and expands on click`, `shows its name and the shortcut as a tooltip only in the rail`, `reports the change to a controlled provider` |
| 5 | `pnpm --filter @helios/ui build; echo exit=$?` | `exit=0` |
| 6 | `grep -c 'SidebarCollapseButton' packages/ui/dist/index.d.ts` | `1` or more |
| 7 | `git status --short \| grep -v ' packages/ui/' \| wc -l` | `0` (only files under `packages/ui/` changed) |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
nothing
```
