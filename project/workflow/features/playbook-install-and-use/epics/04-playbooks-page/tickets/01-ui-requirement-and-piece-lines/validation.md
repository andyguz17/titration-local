# Validation 01 · Requirement line and piece line in `@helios/ui`

Feature: `playbook-install-and-use` · Epic: `04-playbooks-page` · Ticket: `01-ui-requirement-and-piece-lines`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. It never starts, stops or kills a server, a container or a process.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/playbook-install-and-use.
```

Ready when: `test -d /home/andres/Helios/titration/.claude/worktrees/playbook-install-and-use/packages/ui && echo ok` prints `ok`.

## Preconditions

- Run every command in one shell after: `cd /home/andres/Helios/titration/.claude/worktrees/playbook-install-and-use && source /home/andres/Helios/titration/.claude/toolchain/env.sh`.

## Steps

The file checks below test existence and count matching lines; they do not read the code.

| # | Do | Expect |
|---|---|---|
| 1 | `for f in requirement-line/requirement-line piece-line/piece-line; do for e in tsx stories.tsx test.tsx; do test -f packages/ui/src/components/$f.$e && echo ok \|\| echo "missing $f.$e"; done; done` | Six lines, each `ok` |
| 2 | `grep -c 'title: "Patterns/RequirementLine"' packages/ui/src/components/requirement-line/requirement-line.stories.tsx` | `1` |
| 3 | `grep -c 'title: "Patterns/PieceLine"' packages/ui/src/components/piece-line/piece-line.stories.tsx` | `1` |
| 4 | `grep -c -E 'RequirementLine\|PieceLine' packages/ui/README.md` | A number that is 2 or more |
| 5 | `grep -c -E 'requirement-line\|piece-line' packages/ui/src/index.ts` | A number that is 2 or more |
| 6 | `pnpm --filter @helios/ui exec vitest run src/components/requirement-line src/components/piece-line --reporter=verbose` | Exit code 0, no failed test; the output lists passed tests of `requirement-line.test.tsx` and of `piece-line.test.tsx` |
| 7 | `pnpm --filter @helios/ui check` | Exit code 0 |
| 8 | `pnpm --filter @helios/ui test` | Exit code 0, no failed test |

Acceptance covered: 1 by steps 5 and 7; 2 to 6 by step 6; 7 by steps 1 to 3; 8 by step 4.

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only.

```sh
nothing
```
