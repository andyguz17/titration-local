# Validation 05 · Decision records

Feature: `analysis-assistant` · Epic: `03-client-tools-and-confirmations` · Ticket: `05-decision-records`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-assistant`. No server.

```sh
pnpm install --frozen-lockfile
```

Ready when: the command exits 0.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `ls docs/decisions/0020-assistant-skills-agents-and-client-tools.md` | The file exists |
| 2 | `grep -c "0020" docs/decisions/README.md` | 1 or more |
| 3 | `grep -n -i "superseded in part" docs/decisions/README.md docs/decisions/0016-product-first-assistant-deferral.md` | A line in each file |
| 4 | `grep -n -i "amended" docs/decisions/README.md docs/decisions/0018-assistant-contract.md` | A line in each file |
| 5 | `grep -c "clientTools\|tool.client\|confirm\|paused\|waiting\|abandoned\|resume\|409" docs/decisions/0018-assistant-contract.md` | 8 or more |
| 6 | `grep -c "confirm_plan\|search_tools\|delegate_\|.agent/agents\|.agent/skills\|tool.client\|paused\|titration_\|hfs_" docs/decisions/0020-assistant-skills-agents-and-client-tools.md` | 9 or more |
| 7 | `grep -c -i "chat" docs/decisions/0020-assistant-skills-agents-and-client-tools.md` | 0 |
| 8 | `grep -c "^## Consequences" docs/decisions/0020-assistant-skills-agents-and-client-tools.md` | 1 |
| 9 | `wc -l docs/decisions/0020-assistant-skills-agents-and-client-tools.md` | Under 200 |
| 10 | `grep -c "TODO" docs/decisions/0020-assistant-skills-agents-and-client-tools.md docs/decisions/0018-assistant-contract.md docs/decisions/0016-product-first-assistant-deferral.md` | 0 for each file |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# nothing to stop
```
