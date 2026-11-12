# Validation 04 · The in-place confirmation box in @helios/ui

Feature: `analysis-versions` · Epic: `02-history-segment` · Ticket: `04-confirm-box-in-ui`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-versions`.

```sh
pnpm install --frozen-lockfile
pnpm --filter @helios/ui dev
```

Ready when: Storybook answers 200 on http://localhost:6006.

## Preconditions

- Port 6006 free. Browser 1440 × 900.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | In Storybook's sidebar search type `ConfirmBox` | A ConfirmBox entry exists with at least one story |
| 2 | Open the first story | A box in the page flow (no overlay behind it) with a title ending in "?", one or two sentences, a Cancel button and a primary confirm button; nothing else on the canvas is dimmed |
| 3 | Open the danger story (or switch the `tone` control to `danger`) | The confirm button uses the danger colours |
| 4 | Switch the `busy` control on | Both buttons are disabled and the confirm shows a busy indicator |
| 5 | Set the `error` control to `Something failed` | That text appears under the body in the error style |
| 6 | Toggle Storybook's theme to dark | The box remains readable with no white box on a dark ground |
| 7 | `pnpm --filter @helios/ui check`, `pnpm --filter @helios/ui test` and `pnpm --filter @helios/ui build` | All exit 0 |
| 8 | `grep -n "confirm-box/confirm-box" packages/ui/src/index.ts` and `grep -n "ConfirmBox" .agents/skills/ui/SKILL.md` | One match in each (the index re-exports with `export * from`, as every other component) |
| 9 | `grep -rnE "#[0-9a-fA-F]{6}" packages/ui/src/components/confirm-box` | No output |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the Storybook terminal (Ctrl+C)
```
