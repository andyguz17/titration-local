# Validation 01 · ADR for the titration service

Feature: `home-page` · Epic: `01-titration-service` · Ticket: `01-adr`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```sh
# nothing to start; run from /home/andres/Helios/titration/.claude/worktrees/home-page
```

Ready when: the repository is checked out.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Read `docs/decisions/0014-titration-service.md` | Exists; has sections Status, Date, Context, Decision, Alternatives considered, Consequences; Status is Accepted |
| 2 | In the same file, look for ".NET 10", "Titration.Domain", "Titration.Application", "Titration.Infrastructure", "Titration.Api", "Titration.Tests", "OpenAPI", "HIE", "HFS" | Every term appears |
| 3 | In the same file, look for the tone values | `neutral`, `accent`, `ok`, `warn`, `danger` all appear, and the text says the service never sends colours |
| 4 | Read `docs/decisions/0004-services-one-folder-each.md` | Mentions `titration` and ADR 0014 |
| 5 | Read `docs/decisions/README.md` | Lists 0014 in the index; the "Open" part no longer contains the contracts between services and the web app question |
| 6 | `git status --porcelain` | Only those three files under `docs/decisions/` are changed or added |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# nothing to stop
```
