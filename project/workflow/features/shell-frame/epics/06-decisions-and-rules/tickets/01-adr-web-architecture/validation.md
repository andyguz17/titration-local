# Validation 01 · ADR for the web app architecture

Feature: `shell-frame` · Epic: `06-decisions-and-rules` · Ticket: `01-adr-web-architecture`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```sh
# nothing to start
```

Ready when: the repository is checked out.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `test -f docs/decisions/0013-web-app-architecture.md && echo ok` | `ok` |
| 2 | `grep -c "" docs/decisions/0013-web-app-architecture.md` | A number of at least 40 |
| 3 | `for w in "pages/" "shell/" "stores/" "services/http/" "react-router" "createBrowserRouter" "entries" "href" "zustand" "fetch" "x-correlation-id" "/api/assistant" "services__assistant__http__0" "TanStack" "hash" "shortcuts.ts" "platform.ts" "Ctrl" "⌘" "Accepted" "2026-10-20"; do grep -q -- "$w" docs/decisions/0013-web-app-architecture.md \|\| echo "missing: $w"; done` | No output |
| 4 | `for p in "/analyses" "/reports" "/cds-hooks" "/tasks" "/data/sources" "/data/transforms" "/data/monitoring" "/explore/view-definitions" "/explore/sql-queries" "/explore/sql-views" "/admin"; do grep -q -- "$p" docs/decisions/0013-web-app-architecture.md \|\| echo "missing: $p"; done` | No output |
| 5 | `grep -ci "reopen" docs/decisions/0013-web-app-architecture.md` | 1 or more |
| 6 | `grep -n "0013" docs/decisions/README.md` | At least one line containing `0013-web-app-architecture.md` |
| 7 | `grep -n "0012" docs/decisions/README.md \| head -1` and compare its column count (`\|` characters) with the 0013 row | Same number of `\|` |
| 8 | `grep -niE "TODO|TBD|placeholder" docs/decisions/0013-web-app-architecture.md` | No output |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# nothing to stop
```
