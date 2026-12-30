# Validation 02 · Briefs that say the origin is not recorded

Feature: `saved-analysis-origin-and-name` · Epic: `02-origin-in-header` · Ticket: `02-stale-briefs`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/saved-analysis-origin-and-name.
```

Ready when: `git -C /home/andres/Helios/titration/.claude/worktrees/saved-analysis-origin-and-name rev-parse --abbrev-ref HEAD` prints `feat/saved-analysis-origin-and-name`.

## Preconditions

- Offline steps run in `/home/andres/Helios/titration/.claude/worktrees/saved-analysis-origin-and-name` with the prefix `env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.1/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `grep -n -i -E 'is not recorded\|not recorded yet' docs/modules/11-library/library-page/brief.md docs/modules/12-playbooks/playbook-install-and-use/brief.md \| grep -i -E 'came from\|origin\|version of the playbook' \| wc -l` | `0` |
| 2 | `grep -c '0038' docs/modules/11-library/library-page/brief.md docs/modules/12-playbooks/playbook-install-and-use/brief.md` | Both counts are `1` or more |
| 3 | `git diff --stat origin/main -- docs/modules/11-library docs/modules/12-playbooks \| tail -1` | Two files changed |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
nothing
```
