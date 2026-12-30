# Validation 02 · The page of "Laboratory turnaround time" drawn freely

Feature: `analysis-page-craft` · Epic: `06-native-playbooks` · Ticket: `02-laboratory-turnaround-time`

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
| 1 | `grep -c -E '\b(Chart\|LineChart\|BarList)\b' services/titration/playbooks/laboratory-turnaround-time/analyses/laboratory-turnaround-time/page.jsx` | `0` |
| 2 | `grep -c '<svg' services/titration/playbooks/laboratory-turnaround-time/analyses/laboratory-turnaround-time/page.jsx` | 1 or more |
| 3 | `grep -c -E '#[0-9a-fA-F]{6}\b' services/titration/playbooks/laboratory-turnaround-time/analyses/laboratory-turnaround-time/page.jsx` | `0` |
| 4 | `grep -c -E 'keyframes\|prefers-reduced-motion' services/titration/playbooks/laboratory-turnaround-time/analyses/laboratory-turnaround-time/page.jsx` | 2 or more |
| 5 | `git diff origin/main -- services/titration/playbooks/laboratory-turnaround-time/playbook.json \| grep -c '^+.*"version"'` | `1` |
| 6 | `pnpm --filter @titration/titration test 2>&1 \| tail -5` | Every test passed, none failed |
| 7 | `pnpm --filter @titration/web test:frame 2>&1 \| grep -i 'laboratory-turnaround-time'` | A passing test names this playbook's page |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
