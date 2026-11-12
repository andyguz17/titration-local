# Validation 03 · Editable title

Feature: `analysis-plans` · Epic: `04-plan-in-the-page` · Ticket: `03-editable-title`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-plans`, each server in its own terminal (PowerShell: `$env:NAME = "value"` before a command).

```sh
docker run --name titration-pg-validate -e POSTGRES_PASSWORD=titration -e POSTGRES_DB=titration -p 5487:5432 -d postgres:17
docker run -d --name titration-hfs-validate -p 5172:8080 -e HFS_DATABASE_URL=//tmp/fhir.db ghcr.io/heliossoftware/hfs:0.2.5
pnpm install --frozen-lockfile
pnpm --filter @helios/ui build
pnpm --filter @titration/titration build
ConnectionStrings__titration="Host=localhost;Port=5487;Username=postgres;Password=titration;Database=titration" Hfs__BaseUrl=http://localhost:5172 ProductDatabase__SeedSamples=true pnpm --filter @titration/titration dev
services__titration__http__0=http://localhost:5162 pnpm --filter @titration/web dev --port 5184 --strictPort
```

Containers: if `docker ps` already shows a container with one of these names on its port, reuse it and skip its `docker run` line; never remove a container you did not start. Last two in the background. Ready when: `curl -s http://localhost:5162/health` answers 200; `GET http://localhost:5184` answers 200.

## Preconditions

- Ports 5487, 5172, 5162 and 5184 free. Browser 1440 × 900.
- `H` means `-H "X-Organization-Id: northgate-health" -H "X-User-Id: andy" -H "X-User-Role: editor"`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/web check` then `pnpm --filter @titration/web test` | Both exit 0; passing tests whose names contain `title` and `Name is required` |
| 2 | Open http://localhost:5184/analyses/pending-by-weekday/editor; click the title `Pending by weekday` | A text input with `Pending by weekday` selected is where the title was; no dialog |
| 3 | Type `Pending by weekday v2` and press Enter | The head shows `Pending by weekday v2` |
| 4 | `curl -s http://localhost:5162/analyses/pending-by-weekday $H` | `"title":"Pending by weekday v2"` (the response calls the name `title`) |
| 5 | Click the title; type `zzz`; press Escape | The head shows `Pending by weekday v2` |
| 6 | Click the title; select all and delete; press Enter | The input stays open with the line `Name is required` under it; `curl` as in step 4 still answers `Pending by weekday v2` |
| 7 | Press Escape. If `curl -s http://localhost:5162/analyses/pending-by-weekday/versions $H` lists a version, open it read-only from the History (`?version=<n>`) and click the title: nothing happens, no input appears. If it lists none (the sample has none and Save version is outside this ticket), this step counts as passed: the frozen case is covered by the `AnalysisTitle` unit tests of step 1 | As described |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop both servers
docker rm -f titration-pg-validate titration-hfs-validate
```
