# Validation 02 · App README

Feature: `shell-frame` · Epic: `06-decisions-and-rules` · Ticket: `02-app-readme`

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
| 1 | `for d in $(ls -d apps/web/src/*/ \| xargs -n1 basename); do grep -q -- "$d/" apps/web/README.md \|\| echo "missing: $d"; done` | No output |
| 2 | `for w in "pnpm --filter @titration/web dev" "5174" "check" "test" "build" "titration.theme" "titration.shell" "/api/assistant" "services__assistant__http__0" "0013" ".agents/skills/ui/SKILL.md" "docs/design/modules/00-shell/brief.md" "services/http/"; do grep -q -- "$w" apps/web/README.md \|\| echo "missing: $w"; done` | No output |
| 3 | `grep -niE "placeholder|\bcard\b" apps/web/README.md` | No output |
| 4 | `grep -ciE "never (call|calls) the HTTP|never import(s)? React|only .*shell.* import" apps/web/README.md` | 3 or more matching lines in total (run the three patterns separately if needed; each matches at least once) |
| 5 | `grep -niE "TODO|TBD" apps/web/README.md` | No output |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# nothing to stop
```
