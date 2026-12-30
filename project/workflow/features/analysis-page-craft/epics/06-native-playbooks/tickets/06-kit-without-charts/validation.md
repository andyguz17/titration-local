# Validation 06 · The chart parts leave the page kit

Feature: `analysis-page-craft` · Epic: `06-native-playbooks` · Ticket: `06-kit-without-charts`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/analysis-page-craft, every command with the prefix `env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.1/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin`.
```

Ready when: `pnpm install --frozen-lockfile` exits 0.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `grep -c -E '"(Chart\|LineChart\|BarList)"\|chartKinds' packages/ui/schemas/page-scope.v1.json` | `0` |
| 2 | `grep -rlE 'import[^;]*\b(Chart\|LineChart\|BarList)\b[^;]*@helios/ui/page' services/titration/playbooks .agents/skills/playbook-authoring \| wc -l` | `0` |
| 3 | `grep -c -E 'box-plot\|stacked-area\|LineChart' services/assistant/.agent/skills/product/analysis-page/SKILL.md` | `0` |
| 4 | `pnpm --filter @helios/ui check 2>&1 \| tail -3 && pnpm --filter @helios/ui test 2>&1 \| grep -E 'Tests +\|failed' \| tail -2` | The check ends without error; `Tests` line with `passed`, no `failed` |
| 5 | `pnpm --filter @titration/web test 2>&1 \| grep -E 'Tests +\|failed' \| tail -2 && pnpm --filter @titration/web test:frame 2>&1 \| tail -3` | Both runs pass with no failure |
| 6 | `pnpm --filter @titration/assistant test 2>&1 \| tail -3 && pnpm --filter @titration/titration test 2>&1 \| tail -3` | Both runs pass with no failure |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
