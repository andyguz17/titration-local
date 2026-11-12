# Validation 02 · Unavailable tool guidance

Feature: `assistant-context-and-tools` · Epic: `02-tool-failure-reasons` · Ticket: `02-unavailable-tool-guidance`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200.
```

Ready when: http://localhost:5374 answers 200 and `curl -s -o /dev/null -w "%{http_code}" http://localhost:3200/health` prints 200.

## Preconditions

- http://localhost:5374/analyses lists at least one analysis. Open the first one (its Editor).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | In the Editor open the Assistant dock, start a new Conversation, send "Which SQL views can I query? List five" and wait for the answer (at most 3 minutes) | The answer lists five view names; the turn's steps include a search for tools and at least one step that ran ok |
| 2 | In the same Conversation send "List five more" and wait (at most 3 minutes) | The answer lists view names; expand the turn's steps: no step line reads "The tool reported an error" |
| 3 | In `/home/andres/Helios/titration/.claude/worktrees/assistant-context-and-tools` run `pnpm --filter @titration/assistant exec vitest run src/conversation/infrastructure/turn-toolbox.spec.ts --reporter=verbose` | Exit code 0; passing test titles mention a deferred tool loaded when called and a tool refused as not available |
| 4 | `pnpm --filter @titration/assistant test` (same folder) | Exit code 0 |
| 5 | `grep -n "is not available to you" -r /home/andres/Helios/titration/.claude/worktrees/assistant-context-and-tools/services/assistant/src --include=*.ts -l` | At least one file |
| 6 | `tail -30 /home/andres/Helios/titration/.claude/worktrees/assistant-context-and-tools/docs/decisions/0020-assistant-skills-agents-and-client-tools.md` | An amendment dated 2026-11-09 about found tools across turns and unavailable tools |
| 7 | `grep -niE "only (with |use )?the tools" /home/andres/Helios/titration/.claude/worktrees/assistant-context-and-tools/services/assistant/.agent/agents/block-author.md` | At least one line |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
