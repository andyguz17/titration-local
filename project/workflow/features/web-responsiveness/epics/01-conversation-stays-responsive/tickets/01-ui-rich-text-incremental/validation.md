# Validation 01 · RichText reprocesses only what changed

Feature: `web-responsiveness` · Epic: `01-conversation-stays-responsive` · Ticket: `01-ui-rich-text-incremental`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/web-responsiveness.
```

Ready when: `node --version` prints v26 after `. /home/andres/Helios/titration/.claude/toolchain/env.sh`.

## Preconditions

- Every command below is prefixed with `. /home/andres/Helios/titration/.claude/toolchain/env.sh && `.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @helios/ui exec vitest run src/components/rich-text/rich-text.incremental.test.tsx --reporter=verbose` | Exit code 0. The output lists as passed: "renders the same output as before for every sample", "re-rendering with the same text parses nothing", "appending text leaves completed blocks untouched", "a closed code fence is highlighted once", "work per append does not grow with the length" |
| 2 | `grep -c "export.*longNumberedAnswer" packages/ui/src/components/rich-text/rich-text.samples.ts` | Prints 1 |
| 3 | `pnpm --filter @helios/ui check` | Exit code 0 |
| 4 | `pnpm --filter @helios/ui test` | Exit code 0, no failed test |
| 5 | `pnpm --filter @helios/ui fidelity -- --all` | Exit code 0 |
| 6 | `git status --porcelain -- apps` | Prints nothing besides the eight port-shift files if the stack is up; no file under `apps/web/src` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
nothing
```
