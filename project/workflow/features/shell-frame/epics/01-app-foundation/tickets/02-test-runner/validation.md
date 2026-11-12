# Validation 02 · Test runner

Feature: `shell-frame` · Epic: `01-app-foundation` · Ticket: `02-test-runner`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```sh
pnpm install --frozen-lockfile
pnpm --filter @helios/ui build
```

Ready when: both commands exit 0.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/web test --reporter=verbose` | Exit code 0; output contains "1 passed" for test files and at least "1 passed" for tests |
| 2 | `pnpm test` at the repository root | Exit code 0; output contains `@titration/web:test` |
| 3 | `node -e "const p=require('./apps/web/package.json');console.log(p.scripts.test, !!p.devDependencies.vitest, !!p.devDependencies['@testing-library/react'], !!p.devDependencies['@testing-library/jest-dom'], !!p.devDependencies.jsdom)"` | `vitest run true true true true` |
| 4 | `pnpm --filter @titration/web check` | Exit code 0 |
| 5 | `find apps/web/src -name "*.test.ts*" \| wc -l` | 1 or more |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# nothing to stop
```
