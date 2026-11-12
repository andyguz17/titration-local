# Validation 01 · Trace component

Feature: `plan-feedback` · Epic: `02-trace-line` · Ticket: `01-ui-trace-component`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/plan-feedback`.

```sh
pnpm install --frozen-lockfile
```

Ready when: the install exits 0.

## Preconditions

- Chrome installed (the fidelity script needs it).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @helios/ui check` | Exit 0 |
| 2 | `pnpm --filter @helios/ui exec vitest run --reporter=verbose src/components/assistant-panel/trace.test.tsx` | Exit 0; the output lists passing tests from a file whose name contains `trace` |
| 3 | `pnpm --filter @helios/ui exec vitest run --reporter=verbose src/components/assistant-panel/trace.test.tsx 2>&1 \| grep -i "worked for\|thought for"` | At least one passing test name mentions `Worked for` and one `Thought for` |
| 4 | `ls packages/ui/src/components/assistant-panel/` | Contains `trace.tsx`, `trace.stories.tsx`, `trace.test.tsx`; contains neither `working-line.tsx` nor `thought.tsx` |
| 5 | `grep -rn "WorkingLine\|export.*Thought\b" packages/ui/src/index.ts packages/ui/src/components/index.ts 2>/dev/null` | No output |
| 6 | `grep -n "Trace" packages/ui/README.md` | At least one line in the Assistant parts section |
| 7 | `pnpm --filter @helios/ui fidelity -- --all` | Exit 0, or failures limited to `home/Home-Dark` and `transforms/Main` (known before this feature) |
| 8 | `pnpm --filter @helios/ui build` | Exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

None.
