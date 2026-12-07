# Validation 01 · The parts the Tasks page needs in the library

Feature: `tasks-page` · Epic: `02-tasks-page` · Ticket: `01-ui-parts`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/tasks-page.
```

Ready when: the folder exists.

## Preconditions

- Every command is prefixed with `env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin` (written `ENV` below).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `ENV pnpm --filter @helios/ui check 2>&1 \| tail -3; echo exit=${PIPESTATUS[0]}` | `exit=0` |
| 2 | `ENV pnpm --filter @helios/ui test 2>&1 \| grep -E 'Tests +[0-9]+ (passed\|failed)\|failed' \| tail -3` | A `Tests` line with `passed` and no `failed` |
| 3 | `ENV pnpm --filter @helios/ui build 2>&1 \| tail -2; echo exit=${PIPESTATUS[0]}` | `exit=0` |
| 4 | `ENV pnpm --filter @helios/ui exec storybook build --quiet -o /tmp/val0201-sb 2>&1 \| tail -1; python3 -c "import json;e=json.load(open('/tmp/val0201-sb/index.json'))['entries'];t=' '.join(v['title'].lower()+' '+v['name'].lower() for v in e.values());print(all(w in t for w in ['tasks','typeahead','band','disabled']))"` | `True` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only.

```sh
rm -rf /tmp/val0201-sb
```
