# Validation 01 · The decision record of the contract

Feature: `conversations-page` · Epic: `01-assistant-contract` · Ticket: `01-decision-record`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/conversations-page.
```

Ready when: `ls /home/andres/Helios/titration/.claude/worktrees/conversations-page/docs/decisions/README.md` prints the path.

## Preconditions

- None. Every command runs from `/home/andres/Helios/titration/.claude/worktrees/conversations-page`. `R` stands for `docs/decisions/0033-conversations-list-rename-delete.md`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `ls docs/decisions/0033-*.md` | Exactly one line: `docs/decisions/0033-conversations-list-rename-delete.md` |
| 2 | `grep -c -E '^## (Context\|Decision\|Alternatives considered\|Consequences)$' R` (type the alternation with plain bars) | `4` |
| 3 | `grep -n -E '^\*\*(Status\|Date):\*\*' R` (plain bars) | Two lines: one reads `**Status:** Proposed`, the other `**Date:** 2026-11-23` |
| 4 | `for w in 'GET /conversations' 'PATCH /conversations' 'POST /conversations/delete' firstQuestion nextCursor total updatedFrom updatedTo cursor limit invalid_request invalid_title conversation_not_found conversation.renamed conversation.deleted; do grep -q -F -- "$w" docs/decisions/0033-conversations-list-rename-delete.md && echo "ok $w" \|\| echo "MISSING $w"; done` (plain bars) | Fifteen lines, every one starting with `ok`; none starts with `MISSING` |
| 5 | Read the Decision section of R | It says: `limit` 1 to 200 with default 50; `updatedFrom` inclusive and `updatedTo` exclusive; newest `updatedAt` first; a title is trimmed and is 1 to 120 characters; 1 to 200 ids; delete answers 204, rename 200; an unknown id answers 404 and nothing is deleted; turns in progress are stopped before the delete; the conversations, their turns and their session state go in one transaction; the cap of 200 is gone |
| 6 | Read R for the logging rule | It says the two events carry the Organization id, the user id and the conversation ids, and that a title or a question is never logged |
| 7 | `grep -c -F '0018-assistant-contract.md' R` and `grep -c -F '0016-product-first-assistant-deferral.md' R` | Both print a number of 1 or more |
| 8 | Read R for ADR 0016 | It says that ADR 0016 rejected deleting stored Conversations, that this record reopens it, and gives a reason |
| 9 | `grep -n -F '**Status:**' docs/decisions/0018-assistant-contract.md docs/decisions/0016-product-first-assistant-deferral.md` | Two lines, one per file, and both contain `0033-conversations-list-rename-delete.md` |
| 10 | `grep -n -E '^\| \[(0016\|0018\|0033)\]' docs/decisions/README.md` (plain bars) | Three lines; each contains `0033`; the 0033 line contains `Proposed` and `2026-11-23` |
| 11 | `git diff --name-only $(git merge-base HEAD main) -- docs/decisions` | Exactly four lines: `docs/decisions/0016-product-first-assistant-deferral.md`, `docs/decisions/0018-assistant-contract.md`, `docs/decisions/0033-conversations-list-rename-delete.md`, `docs/decisions/README.md` |
| 12 | `git diff $(git merge-base HEAD main) -- docs/decisions/0018-assistant-contract.md docs/decisions/0016-product-first-assistant-deferral.md \| grep -E '^[+-][^+-]'` (plain bar) | Four lines: one removed and one added `**Status:**` line per file, nothing else |
| 13 | `grep -c -i -E 'chat\|tenant\|—' R` (plain bars) | `0` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (nothing was created).

```sh
nothing
```
