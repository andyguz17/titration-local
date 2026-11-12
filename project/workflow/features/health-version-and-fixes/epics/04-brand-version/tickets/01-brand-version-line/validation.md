# Validation 01 · The version as the brand's second line

Feature: `health-version-and-fixes` · Epic: `04-brand-version` · Ticket: `01-brand-version-line`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 1 is up (the orchestrator starts it with stack.py). Web http://localhost:5274.
```

Ready when: http://localhost:5274 shows the sidebar with "Titration".

Offline steps run in `/home/andres/Helios/titration/.claude/worktrees/health-version-and-fixes`.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5274 and read the brand at the top of the sidebar (browser snapshot) | Three text lines in order: `Titration`, `dev`, `Northgate Health` |
| 2 | In the snapshot, read the accessible name of the brand link | `Titration dev, Northgate Health` |
| 3 | Click the avatar at the top right to open the user menu and read its last line | `Helios FHIR Server`; the menu contains neither `v0.` nor `dev` |
| 4 | `python3 -c "import json; print(json.load(open('apps/web/package.json'))['version'])"` | `0.0.0` |
| 5 | `VITE_APP_VERSION=0.1.8 pnpm --filter @titration/web build 2>&1 \| tail -2; grep -l '0\.1\.8' apps/web/dist/assets/*.js \| wc -l` | The build succeeds and the count is ≥ 1 |
| 6 | `pnpm --filter @titration/web exec vitest run src/stores/session.test.ts src/shell 2>&1 \| tail -25` | Green, no failed test |
| 7 | `pnpm --filter @helios/ui test 2>&1 \| grep -E "Test Files|Tests  |failed|passed" \| tail -4` | Green, no failed test |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
rm -rf apps/web/dist
```
