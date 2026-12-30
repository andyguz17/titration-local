# Validation 01 · Draw the undrawn states and fold them into the briefs

Feature: `saved-analysis-origin-and-name` · Epic: `01-rename-boards` · Ticket: `01-draw-rename-states`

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
| 1 | `grep -l -F 'Another analysis from this playbook already has that name.' docs/design/mockups/conversation-first/project/*.dc.html \| wc -l` | `1` or more |
| 2 | `grep -l -F 'Another analysis from this playbook already has this name. Rename this one, then save it.' docs/design/mockups/conversation-first/project/*.dc.html \| wc -l` | `1` or more |
| 3 | `grep -l -F 'saved in the Library · made by the Assistant, no playbook' docs/design/mockups/conversation-first/project/*.dc.html \| wc -l` | `1` or more |
| 4 | `grep -c -F 'saved in the Library' docs/design/mockups/conversation-first/project/Artifact-Saved.dc.html`; `grep -l -F '· in the Library · from the playbook' docs/design/mockups/conversation-first/project/*.dc.html \| grep -v '/Report-' \| wc -l` | A number above 0; `0` (the boards of a report keep their words) |
| 5 | `for f in $(grep -l -F 'Another analysis from this playbook already has that name.' docs/design/mockups/conversation-first/project/*.dc.html); do grep -c -F "$(basename $f .dc.html)" docs/design/mockups/conversation-first/project/canvas.json; done` | Every line is `1` or more |
| 6 | `grep -c '2026-12-15' docs/design/modules/02-analysis/brief.md`; `grep -n -E '^\| (Renaming\|A name already taken) \|' docs/modules/02-analysis/saved-analysis-origin-and-name/brief.md` | A number above 0; two rows, neither containing `Not drawn` |
| 7 | `git status --short docs/design/mockups \| grep -v -E 'conversation-first/(gen\|project)/' \| wc -l` | `0` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
nothing
```
