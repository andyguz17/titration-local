# Validation 02 · The generic views leave the seed

Feature: `loads-through-hie` · Epic: `03-deploy-seed` · Ticket: `02-views-leave-the-seed`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The Compose stack of the worktree is up as project `lth` with fresh volumes and the seed has run once (the orchestrator does both, see the epic's Start; the seed's output is in /home/andres/Helios/titration/.claude/workflow/features/loads-through-hie/seed.log). Only the web is published (http://localhost:8380); HFS and HIE are reached from inside the stack's network with `docker compose -p lth --project-directory /home/andres/Helios/titration/.claude/worktrees/loads-through-hie/infra/compose run --rm --no-deps --entrypoint curl seed -s <url>` (a one-off curl container; it starts no server).
```

Ready when: `/home/andres/Helios/titration/.claude/workflow/features/loads-through-hie/seed.log` exists and `docker compose -p lth --project-directory /home/andres/Helios/titration/.claude/worktrees/loads-through-hie/infra/compose run --rm --no-deps --entrypoint curl seed -s -o /dev/null -w '%{http_code}' http://hfs:8080/health` prints `200`.

## Preconditions

- None; the validator creates nothing.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `ls /home/andres/Helios/titration/.claude/worktrees/loads-through-hie/infra/compose/seed` | `load.sh` only |
| 2 | `grep -c -i 'view' /home/andres/Helios/titration/.claude/worktrees/loads-through-hie/infra/compose/seed/load.sh; grep -c -i 'views' /home/andres/Helios/titration/.claude/workflow/features/loads-through-hie/seed.log` | `0` and `0` |
| 3 | `docker compose -p lth --project-directory /home/andres/Helios/titration/.claude/worktrees/loads-through-hie/infra/compose run --rm --no-deps --entrypoint curl seed -s -H 'X-Tenant-ID: northgate-health' 'http://hfs:8080/ViewDefinition?_summary=count'` and the same for `Library` | Both `"total":0` |
| 4 | `cd /home/andres/Helios/titration/.claude/worktrees/loads-through-hie && pnpm --filter @titration/fhir-load views x; echo "exit $?"` | A usage line that does not name `views`; `exit` with a number other than 0 |
| 5 | `grep -rn 'SEED_VIEWS\|views.json\|views.tsv' /home/andres/Helios/titration/.claude/worktrees/loads-through-hie/infra /home/andres/Helios/titration/.claude/worktrees/loads-through-hie/.github /home/andres/Helios/titration/.claude/worktrees/loads-through-hie/packages/fhir-load/README.md /home/andres/Helios/titration/.claude/worktrees/loads-through-hie/RELEASING.md \| wc -l` | `0` |
| 6 | `cd /home/andres/Helios/titration/.claude/worktrees/loads-through-hie && pnpm --filter @titration/fhir-load check && pnpm --filter @titration/fhir-load test` | Both end green (exit code 0) |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
