# Validation 03 · Decisions and release documents say what the deploy does now

Feature: `loads-through-hie` · Epic: `03-deploy-seed` · Ticket: `03-docs`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/loads-through-hie.
```

Ready when: the folder exists.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `grep -n 'resource counts match the manifest' /home/andres/Helios/titration/.claude/worktrees/loads-through-hie/RELEASING.md \| wc -l; grep -n -E 'views published\|34 of 34' /home/andres/Helios/titration/.claude/worktrees/loads-through-hie/RELEASING.md \| wc -l` | A number above 0, then `0` |
| 2 | `for f in 0025 0027 0032 0037; do grep -l '2026-11-25' /home/andres/Helios/titration/.claude/worktrees/loads-through-hie/docs/decisions/$f-*.md; done \| wc -l` | `4` |
| 3 | `for f in 0025 0027 0032 0037; do grep -c '#439' /home/andres/Helios/titration/.claude/worktrees/loads-through-hie/docs/decisions/$f-*.md; done` | Four numbers, each above 0 |
| 4 | `grep -n -i 'bulk-submit' /home/andres/Helios/titration/.claude/worktrees/loads-through-hie/infra/compose/README.md \| grep -v -i 'hie' \| wc -l` | `0` (the seed no longer submits to HFS itself) |
| 5 | `grep -n -E '^\\| 15[23] ' /home/andres/Helios/titration/.claude/worktrees/loads-through-hie/docs/design/05-pending.md \| grep -c '2026-11-25'` | `2` |
| 6 | `head -12 /home/andres/Helios/titration/.claude/worktrees/loads-through-hie/docs/testing/TPAD_V5_CHARTS_AND_PROMPTS.md \| grep -c '2026-11-25'; head -12 /home/andres/Helios/titration/.claude/worktrees/loads-through-hie/docs/testing/TPAD_V6_CHARTS_AND_PROMPTS.md \| grep -c '2026-11-25'` | Both above 0 |
| 7 | `git -C /home/andres/Helios/titration/.claude/worktrees/loads-through-hie diff --name-only origin/main...HEAD -- docs RELEASING.md .agents \| grep -v '\.md$' \| wc -l` | `0` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
