# Validation 01 · Shared chart data cases

Feature: `assistant-reliability` · Epic: `01-chart-rules-in-run` · Ticket: `01-shared-chart-data-cases`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run from the worktree root `/home/andres/Helios/titration/.claude/worktrees/assistant-reliability`.

```sh
pnpm --filter @helios/ui check
```

Ready when: the command exits 0.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `test -f packages/ui/schemas/chart-data-cases.v1.json && echo present` | `present` |
| 2 | `node -e "const f=require('./packages/ui/schemas/chart-data-cases.v1.json');console.log(f.schemaVersion, Array.isArray(f.cases)? f.cases.length : 'no-cases')"` | `1` and a number of at least 18 |
| 3 | `node -e "const f=require('./packages/ui/schemas/chart-data-cases.v1.json');console.log(f.cases.filter(c=>c.issues.length===0).length)"` | At least 3 |
| 4 | `node -e "const f=require('./packages/ui/schemas/chart-data-cases.v1.json');console.log(JSON.stringify(f.cases.flatMap(c=>c.issues.map(i=>i.message))))"` | The output contains `repeats`, `Missing: use null for a gap`, `finite numbers or null`, `zero or more`, `No dataset named`, `can be drawn` and `lies within` |
| 5 | `node -e "const f=require('./packages/ui/schemas/chart-data-cases.v1.json');const n=f.cases.map(c=>c.name);console.log(new Set(n).size===n.length)"` | `true` |
| 6 | `pnpm --filter @helios/ui exec vitest run chart-data-cases 2>&1 \| grep -c -i "passed"` | At least 1 and no `failed` |
| 7 | `pnpm --filter @helios/ui test` | Exit 0 |
| 8 | Copy the file aside, then with `node` rewrite the first case's `issues` to `[{"path":"nowhere","message":"wrong"}]` and run `pnpm --filter @helios/ui test` | Exit code other than 0 and the output names the first case |
| 9 | Restore the file from the copy and run `pnpm --filter @helios/ui test` | Exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
git -C /home/andres/Helios/titration/.claude/worktrees/assistant-reliability checkout -- packages/ui/schemas/chart-data-cases.v1.json 2>/dev/null; rm -f /tmp/chart-data-cases.copy.json
```
