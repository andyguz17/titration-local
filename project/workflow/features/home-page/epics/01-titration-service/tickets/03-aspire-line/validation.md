# Validation 03 · Aspire line

Feature: `home-page` · Epic: `01-titration-service` · Ticket: `03-aspire-line`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run from `/home/andres/Helios/titration/.claude/worktrees/home-page`.

```sh
pnpm install --frozen-lockfile
```

Ready when: the command exits 0.

## Preconditions

- Do not run `aspire run`: it binds ports 3000 and 5174, which belong to another app on this machine. Running the full stack is part of the manual validation of the epic.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Read `apphost/apphost.cs` (it is the AppHost configuration, not service code) | Contains a resource named `"titration"` pointing to `../services/titration/`, and the `web` resource has `.WithReference(titration)` |
| 2 | `dotnet build apphost/apphost.cs` | Exits 0 |
| 3 | Read `apphost/README.md` | Has a row for `titration` with port 5162 and `/health` |
| 4 | Read `services/titration/README.md` | Says the service starts under Aspire (`cd apphost && aspire run`) |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# nothing to stop
```
