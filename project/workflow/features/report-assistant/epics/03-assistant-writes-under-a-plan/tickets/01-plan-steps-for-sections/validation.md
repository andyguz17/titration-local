# Validation 01 · A Plan step may be a section

Feature: `report-assistant` · Epic: `03-assistant-writes-under-a-plan` · Ticket: `01-plan-steps-for-sections`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented and other validators run at the same time: create and use only your own data.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/report-assistant.
```

Ready when: the folder exists and `pnpm --version` prints a version.

## Preconditions

- Nothing to create.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/assistant exec vitest run src/conversation -t "section" 2>&1 \| grep -E 'Tests +' \| tail -1` | `passed` with a count of 3 or more, no `failed` |
| 2 | `pnpm --filter @titration/assistant exec vitest run src/conversation/plan.spec.ts src/conversation/tools/plan-step.spec.ts 2>&1 \| grep -E 'Tests +' \| tail -1` | `passed` with a count of 1 or more, no `failed` |
| 3 | `pnpm --filter @titration/assistant exec vitest run test/conversation.e2e-spec.ts 2>&1 \| grep -E 'Tests +' \| tail -1` | `passed` with a count of 1 or more, no `failed` |
| 4 | `pnpm --filter @titration/web exec vitest run src/stores/assistant.plan.test.ts src/shell/AssistantConfirmation.test.tsx 2>&1 \| grep -E 'Tests +' \| tail -1` | `passed` with a count of 1 or more, no `failed` |
| 5 | `pnpm --filter @helios/ui exec vitest run src/components/plan 2>&1 \| grep -E 'Tests +' \| tail -1` | `passed` with a count of 1 or more, no `failed` |
| 6 | `grep -c '`section`' services/assistant/README.md` | `1` or more |
| 7 | `grep -c "2026-11-1" docs/decisions/0018-*.md` | `1` or more, and `grep -c '`section`' docs/decisions/0018-*.md` prints `1` or more |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
