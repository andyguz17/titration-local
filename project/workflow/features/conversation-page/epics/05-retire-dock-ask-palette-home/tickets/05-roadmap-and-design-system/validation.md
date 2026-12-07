# Validation 05 · The roadmap, the web README and the design system say so

Feature: `conversation-page` · Epic: `05-retire-dock-ask-palette-home` · Ticket: `05-roadmap-and-design-system`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/conversation-page.
```

Ready when: `git -C /home/andres/Helios/titration/.claude/worktrees/conversation-page rev-parse --abbrev-ref HEAD` prints `feat/conversation-page`.

## Preconditions

- Every command runs from the worktree folder of Setup and reads documentation files only (`ROADMAP.md`, `apps/web/README.md` and files under `docs/`).
- The pull request number of the roadmap line may still be the literal `#NN` (the committer fills it) or already a number; both are accepted.
- `HEADING` is this command; it prints the heading above the feature's roadmap line:

```sh
awk '/^## /{h=$0} /^- The conversation as a page/{print h}' ROADMAP.md
```

- `LINE` is this command; it counts the feature's roadmap line with its date and its pull request:

```sh
grep -cE '^- The conversation as a page.* · 2026-1[12]-[0-9]{2} · \[#(NN|[0-9]+)\]\(https://github\.com/HeliosSoftware/titration/pull/(NN|[0-9]+)\)' ROADMAP.md
```

- `RETIRED` is this command; it prints one line per retired feature:

```sh
for n in 6 13 18 222; do echo "$n $(grep -E "pull/$n\)" ROADMAP.md | grep -ci 'retired')"; done
```

- `UPDATED` is this command:

```sh
grep -c '^\*\*Last updated:\*\* 2026-11-22' ROADMAP.md; grep '^\*\*Last updated' ROADMAP.md | grep -ci 'conversation as a page'
```

- `GLYPH` is this command:

```sh
grep -c 'It never animates' docs/design/01-design-system.md; grep -ci 'breathes' docs/design/01-design-system.md; grep -ciE 'reduced motion|prefers-reduced-motion' docs/design/01-design-system.md
```

- `WEB_GONE` is this command:

```sh
grep -ciw 'dock' apps/web/README.md; grep -ci 'palette' apps/web/README.md; grep -c 'AssistantDock' apps/web/README.md; grep -c 'start=describe' apps/web/README.md; grep -c 'pages/home' apps/web/README.md
```

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Run `HEADING` | Exactly one line, and it contains `Shipped` |
| 2 | Run `LINE` | `1` |
| 3 | Run `RETIRED` | Four lines: `6`, `13`, `18` and `222`, each followed by a number that is 1 or more |
| 4 | Run `UPDATED` | Two lines: `0`, then `1` |
| 5 | Run `GLYPH` | Three lines: `0`, then two numbers that are each 1 or more |
| 6 | Run `WEB_GONE` | Five lines, each `0` |
| 7 | `grep -ci 'conversation/' apps/web/README.md; grep -c 'VITE_ASSISTANT_ENABLED' apps/web/README.md` | Two numbers, each 1 or more |
| 8 | `grep -c 'this holds for New conversation' docs/design/modules/00-shell/brief.md; grep -c 'New conversation' docs/design/modules/00-shell/brief.md` | Two lines: `0`, then a number that is 1 or more |
| 9 | `grep -c 'conversation-page' docs/modules/01-conversation/README.md` | A number that is 1 or more |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
