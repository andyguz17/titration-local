# Validation 03 · The pseudonym scope and dark

Feature: `analysis-runs` · Epic: `06-profile-and-pseudonyms` · Ticket: `03-pseudonym-scope-and-dark`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-runs`, each server in its own terminal (PowerShell: `$env:NAME = "value"` before a command).

```sh
docker run --name titration-pg-validate -e POSTGRES_PASSWORD=titration -e POSTGRES_DB=titration -p 5486:5432 -d postgres:17
# HFS standalone: the exact `docker run` of services/titration/README.md, section "HFS", with --name titration-hfs-validate and host port 5171
pnpm install --frozen-lockfile
pnpm --filter @titration/fhir-load generate --out packages/fhir-load/out
pnpm --filter @titration/fhir-load load packages/fhir-load/out --url http://localhost:5171 --organization northgate-health
docker build -t titration-analysis-runtime:1 -f services/titration/Titration.Infrastructure/Analyses/Runtime/Dockerfile services/titration
pnpm --filter @helios/ui build
pnpm --filter @titration/titration build
ConnectionStrings__titration="Host=localhost;Port=5486;Username=postgres;Password=titration;Database=titration" Hfs__BaseUrl=http://localhost:5171 pnpm --filter @titration/titration dev
services__titration__http__0=http://localhost:5162 pnpm --filter @titration/web dev --port 5184 --strictPort
```

Ready when: `curl -s http://localhost:5162/health` answers 200 with `"hfs":"ready"` and `GET http://localhost:5184` answers 200.

## Preconditions

- Docker Desktop with Linux containers; ports 5486, 5171, 5162, 5184 free. Browser 1440 × 900.
- `H` means `-H "X-Organization-Id: northgate-health" -H "Content-Type: application/json"`; `A` means `http://localhost:5162/analyses/tests-pending-at-discharge`.
- Create an ok run: `curl -s -X POST $H -H "Idempotency-Key: v631" -d '{}' $A/runs`, poll until `ok`. Note its id as RUN.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Read the service console output from start-up | One line names the provider-name scope `pseudonyms` |
| 2 | `curl -s $H $A/runs/RUN` | Contains `"providerNames":"pseudonyms"` |
| 3 | `curl -s $H "$A/runs/RUN/outputs/by_provider/csv"` | Every data line's first value (the service line or provider column as the output defines it) is a plain label; if the output has a provider column, every value in it starts with `PR-` |
| 4 | Stop the service; start it with `Analyses__ProviderNames=real` added to the environment | It exits with a message that names `pseudonyms` and `identified` |
| 5 | Start it with `Analyses__ProviderNames=identified`; `curl -s $H $A/runs/RUN` | `"providerNames":"identified"`; the `outputs` are the same as in step 2 |
| 6 | Restart the service without the variable. In the browser open http://localhost:5184/analyses/tests-pending-at-discharge/runs/RUN, switch the theme to dark (the Shell's theme control) | The list and the detail use dark surfaces; status text "ok" is readable on its soft fill; the table text is readable; the segmented control is visible |
| 7 | Open http://localhost:5184/analyses/tests-pending-at-discharge/editor?segment=data in dark, click `v_pending_at_discharge` | The profile tiles, bars and table read with dark surfaces; the bars are visible |
| 8 | `pnpm --filter @titration/web test -- --reporter=verbose 2>&1 \| grep -i dark` | Lists passing tests whose names mention dark for runs, error, profile and running or stale rows |
| 9 | `pnpm --filter @titration/titration check`, `dotnet test -nologo --filter "FullyQualifiedName!~Transforms"` run inside `services/titration` (the Transforms container tests need Linux cgroup v2 and failed on Windows before this feature; excluded here on the person's instruction), `pnpm --filter @titration/web check`, `pnpm --filter @titration/web test` | All exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker rm -f titration-pg-validate titration-hfs-validate
```
