# Validation 01 · The Publish page

Feature: `analysis-versions` · Epic: `04-publish-page-badge-and-banner` · Ticket: `01-publish-page`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-versions`, each server in its own terminal (PowerShell: `$env:NAME = "value"` before a command).

```sh
docker run --name titration-pg-validate -e POSTGRES_PASSWORD=titration -e POSTGRES_DB=titration -p 5487:5432 -d postgres:17
docker run -d --name titration-hfs-validate -p 5172:8080 -e HFS_DATABASE_URL=//tmp/fhir.db ghcr.io/heliossoftware/hfs:0.2.5
pnpm install --frozen-lockfile
pnpm --filter @titration/fhir-load generate --out packages/fhir-load/out
pnpm --filter @titration/fhir-load load packages/fhir-load/out --url http://localhost:5172 --organization northgate-health
docker build -t titration-analysis-runtime:1 -f services/titration/Titration.Infrastructure/Analyses/Runtime/Dockerfile services/titration
pnpm --filter @helios/ui build
pnpm --filter @titration/titration build
ConnectionStrings__titration="Host=localhost;Port=5487;Username=postgres;Password=titration;Database=titration" Hfs__BaseUrl=http://localhost:5172 pnpm --filter @titration/titration dev
services__titration__http__0=http://localhost:5162 pnpm --filter @titration/web dev --port 5184 --strictPort
```

Ready when: `curl -s http://localhost:5162/health` answers 200 with `"hfs":"ready"` and `GET http://localhost:5184` answers 200.

## Preconditions

- Docker Desktop with Linux containers; ports 5487, 5172, 5162 and 5184 free. Browser 1440 × 900.
- `H` means `-H "X-Organization-Id: northgate-health" -H "Content-Type: application/json"`; `A` means `http://localhost:5162/analyses/pending-by-weekday`.
- Save 0.1: `curl -s -X POST $H -H "Idempotency-Key: w1" -d '{"message":"First save","blocks":[]}' $A/versions`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5184/analyses/pending-by-weekday/editor and click Publish in the head | URL `/analyses/pending-by-weekday/publish`; the head shows the Draft badge and Ask and no Save version, Publish or Run; the views line shows only "‹ Back to the analysis" and the parameters as text; a section titled "Validate and publish" |
| 2 | Read the left column | "Checks before publishing · 3 of 5 passed"; items in order: "Working copy saved" passed "Version 0.1"; "Last run succeeded" waiting "Run the analysis first" with a link "Open Runs"; "Outputs exist in the last run" waiting; "Clinical drafts reviewed" passed; "Views available" passed; a button "Run the checks again" |
| 3 | Read the right column | "Version 1.0"; the sentence "Publishing makes this version the one runs and reports use. Earlier versions stay in History."; "What goes out · first publication" with "N added" where N is the number of blocks, one row per block with the mark "Added"; a Message field; the button "Publish 1.0" disabled, hover hint "Waiting for the last run" |
| 4 | `curl -s -X POST $H -H "Idempotency-Key: w2" -d '{}' $A/runs`, poll `GET $A/runs/{id}` every 2 s until `ok`; in the page click "Run the checks again" | "5 of 5 passed"; "Publish 1.0" enabled |
| 5 | Click "Publish 1.0" with the Message empty | The field reads "Write what changed" in the error style; `curl -s $H $A \| jq -r .lifecycle` is `draft` |
| 6 | Type `First publication` and click "Publish 1.0" | The page navigates to `/analyses/pending-by-weekday` and shows the Document view; the badge reads Published; `curl -s $H $A \| jq -r .publishedVersion` is `1.0` |
| 7 | Click History | "1.0 · Published · First publication" is the first version row |
| 8 | Click Editor, click block 1, type `x` at the end of its code, click Publish | "Working copy saved" reads waiting "Save a version first" with "Open the editor"; "Publish 2.0" is disabled with the hint "Waiting for Save version"; the right column reads "Version 2.0" and "What goes out · since 1.0" |
| 9 | Click "‹ Back to the analysis" | The Editor opens with the typed `x` still in block 1 |
| 10 | `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` | Both exit 0 |
| 11 | `grep -rnE "#[0-9a-fA-F]{6}" apps/web/src --exclude=theme.css` and `grep -rnE "<(button|input|select|textarea|table|nav|aside|dialog|kbd)[ >]" apps/web/src --include=*.tsx --exclude=*.test.tsx --exclude=UserMenu.tsx` | No output from either |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker rm -f titration-pg-validate titration-hfs-validate
```
