# Validation 01 · Generated types

Feature: `home-page` · Epic: `03-web-connection` · Ticket: `01-generated-types`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run from `/home/andres/Helios/titration/.claude/worktrees/home-page`.

```sh
git clean -fdX -- services/titration apps/web/src
pnpm install --frozen-lockfile
```

Ready when: both commands exit 0.

## Preconditions

- The `git clean -fdX` above removes only git-ignored files under those two folders (generated output). Do not run it anywhere else.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm build` at the root | Exits 0 |
| 2 | `pnpm check` at the root | Exits 0 |
| 3 | `pnpm --filter @titration/web test` | Exits 0, 0 failed |
| 4 | `git status --porcelain --untracked-files=all` (the ticket's own changes are not committed yet) | No listed path is a generated file: nothing ending in `.gen.ts`, nothing under `services/titration/openapi/`, `bin/` or `obj/` |
| 5 | Check that a file exists under `apps/web/src/services/titration/` and that `git check-ignore` reports the generated one as ignored | Exists and is ignored |
| 6 | Read `apps/web/README.md` | Says the Titration types are generated from the service's OpenAPI document |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# nothing to stop
```
