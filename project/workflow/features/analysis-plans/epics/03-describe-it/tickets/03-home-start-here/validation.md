# Validation 03 · Home Start here

Feature: `analysis-plans` · Epic: `03-describe-it` · Ticket: `03-home-start-here`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-plans`, each server in its own terminal (PowerShell: `$env:NAME = "value"` before a command).

```sh
docker run --name titration-pg-validate -e POSTGRES_PASSWORD=titration -e POSTGRES_DB=titration -p 5487:5432 -d postgres:17
docker run -d --name titration-hfs-validate -p 5172:8080 -e HFS_DATABASE_URL=//tmp/fhir.db ghcr.io/heliossoftware/hfs:0.2.5
pnpm install --frozen-lockfile
pnpm --filter @helios/ui build
pnpm --filter @titration/titration build
ConnectionStrings__titration="Host=localhost;Port=5487;Username=postgres;Password=titration;Database=titration" Hfs__BaseUrl=http://localhost:5172 pnpm --filter @titration/titration dev
services__titration__http__0=http://localhost:5162 VITE_ASSISTANT_ENABLED=true pnpm --filter @titration/web dev --port 5184 --strictPort
```

Containers: if `docker ps` already shows a container with one of these names on its port, reuse it and skip its `docker run` line; never remove a container you did not start. Last two in the background. Ready when: `curl -s http://localhost:5162/health` answers 200; `GET http://localhost:5184` answers 200.

## Preconditions

- Ports 5487, 5172, 5162 and 5184 free. Browser 1440 × 900. Titration started without `ProductDatabase__SeedSamples`, so `curl -s "http://localhost:5162/analyses?folder=unsorted" -H "X-Organization-Id: northgate-health" -H "X-User-Id: andy" -H "X-User-Role: editor"` answers `{"items":[]}`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/web check` then `pnpm --filter @titration/web test` | Both exit 0; passing tests whose names contain `Start here` |
| 2 | Open http://localhost:5184 | The wide column shows `Start here`, the line `Nothing here yet. Create your first analysis or describe it to the Assistant.`, a button `New analysis` and a button `Describe it to the Assistant`; no `Needs you` heading; the margin (At a glance) is not checked: Pick up and Coming up are fed by Titration's fixed sample readers (SampleRecentItemsReader, SampleAttentionReader) until Report and CDS Hooks exist, and their `Nothing yet` state is covered by the web unit tests of step 1 |
| 3 | Take a snapshot and search the wide column (the Start here panel and anything under it, not the At a glance margin) for `Tests Pending at Discharge` and `TPAD` | Neither appears there (the margin's sample items come from Titration's fixed sample readers and do not count) |
| 4 | Click `Describe it to the Assistant` | The URL is `/analyses/new?start=describe` |
| 5 | Go back; click `New analysis` | The URL is `/analyses/new` |
| 6 | `curl -s -X POST http://localhost:5162/analyses -H "X-Organization-Id: northgate-health" -H "X-User-Id: andy" -H "X-User-Role: editor" -H "Content-Type: application/json" -H "Idempotency-Key: val-home-1" -d '{"name":"First","periodStart":"2026-07-01","periodEnd":"2026-09-30","serviceLine":"All"}'` (if this route answers 404 because epic 03 ticket 02 is not built yet, use instead `curl -s -X POST http://localhost:5162/analyses/from-template ... -d '{"template":"tpad","title":"First","periodStart":"2026-07-01","periodEnd":"2026-09-30","serviceLine":"All"}'` with the same headers); reload http://localhost:5184 | No `Start here` panel; the sections `Needs you`, `Pick up where you left off` and `Coming up` show |
| 7 | Stop the web; start it again without `VITE_ASSISTANT_ENABLED=true`; stop titration, drop and recreate its database (`docker rm -f titration-pg-validate` and the first setup command again), start titration again; open http://localhost:5184 | The panel shows `New analysis` only; `Describe it to the Assistant` is absent |
| 8 | Switch the browser to dark (emulate `prefers-color-scheme: dark`) and reload | The panel is readable: dark background, light text, both buttons visible |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop both servers
docker rm -f titration-pg-validate titration-hfs-validate
```
