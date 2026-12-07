# Validation 01 · The deploy seed loads the dataset through an HIE source

Feature: `loads-through-hie` · Epic: `03-deploy-seed` · Ticket: `01-seed-through-hie`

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
| 1 | `grep -n 'seed:' /home/andres/Helios/titration/.claude/workflow/features/loads-through-hie/seed.log \| tail -15` | Lines, in this order: one naming `tpad-synthetic-data` as created, `resource counts match the manifest: 24 of 24`, `seed: done · 3475 patients`; no line holds `FAILED` |
| 2 | `docker compose -p lth --project-directory /home/andres/Helios/titration/.claude/worktrees/loads-through-hie/infra/compose run --rm --no-deps --entrypoint curl seed -s -H 'X-Tenant-ID: northgate-health' 'http://hfs:8080/Patient?_summary=count'` | `"total":3475` |
| 3 | `docker compose -p lth --project-directory /home/andres/Helios/titration/.claude/worktrees/loads-through-hie/infra/compose run --rm --no-deps --entrypoint curl seed -s http://hie:8090/api/sources/tpad-synthetic-data` | `"name":"TPAD synthetic data"`; `"rejected":0`; `expect_every` absent or null; `freshness` is not `late`; the definition's source has `"anonymous":true` and the delivery method is `bulk_submit` |
| 4 | `docker compose -p lth --project-directory /home/andres/Helios/titration/.claude/worktrees/loads-through-hie/infra/compose run --rm --no-deps --entrypoint curl seed -s http://hie:8090/api/sources \| grep -o '"id":"[^"]*"' \| sort -u` | Exactly one id, `tpad-synthetic-data` |
| 5 | `grep -c 'bulk-submit' /home/andres/Helios/titration/.claude/worktrees/loads-through-hie/infra/compose/seed/load.sh` | `0` |
| 6 | `grep -n -A2 'run --rm seed' /home/andres/Helios/titration/.claude/worktrees/loads-through-hie/.github/workflows/release.yml \| head -5; grep -n 'up -d --wait' /home/andres/Helios/titration/.claude/worktrees/loads-through-hie/.github/workflows/release.yml` | The `up -d --wait` line that comes before the seed names `hie` along with `postgres` and `hfs` |
| 7 | `cd /home/andres/Helios/titration/.claude/worktrees/loads-through-hie/infra/compose && POSTGRES_PASSWORD=x HFS_DB_PASSWORD=x TITRATION_DB_PASSWORD=x ASSISTANT_DB_PASSWORD=x HIE_DB_PASSWORD=x docker compose --profile seed config -q; echo "exit $?"` | `exit 0` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
