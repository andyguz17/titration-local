# Validation 01 · HTTP client

Feature: `shell-frame` · Epic: `05-http-and-proxy` · Ticket: `01-http-client`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```sh
pnpm --filter @helios/ui build
```

Ready when: the command exits 0.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/web test -- --reporter=verbose` | Exit code 0 |
| 2 | In the output of step 1, find the test names | Names mention, in any wording: correlation id, interceptor order, `http` error with status 404, `network`, `aborted`, `parse` |
| 3 | `ls apps/web/src/services/http` | Contains `index.ts` and at least one `*.test.ts` |
| 4 | `grep -n "assistantHttp" apps/web/src/services/http/index.ts` | At least one line |
| 5 | `grep -rln "from ['\"]react" apps/web/src/services` | No output |
| 6 | `grep -rlnE "from ['\"](\.\./)+services" apps/web/src/pages` | No output |
| 7 | `grep -rniE "axios|from ['\"]ky['\"]|rxjs" apps/web/package.json apps/web/src` | No output |
| 8 | `grep -rn "retry\|setTimeout" apps/web/src/services/http --include=*.ts \| grep -v "\.test\."` | No output |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# nothing to stop
```
