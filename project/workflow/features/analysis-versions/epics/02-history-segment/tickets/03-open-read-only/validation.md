# Validation 03 · Open a version read-only

Feature: `analysis-versions` · Epic: `02-history-segment` · Ticket: `03-open-read-only`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-versions`, each server in its own terminal (PowerShell: `$env:NAME = "value"` before a command).

```sh
docker run --name titration-pg-validate -e POSTGRES_PASSWORD=titration -e POSTGRES_DB=titration -p 5487:5432 -d postgres:17
docker run -d --name titration-hfs-validate -p 5172:8080 -e HFS_DATABASE_URL=//tmp/fhir.db ghcr.io/heliossoftware/hfs:0.2.5
pnpm install --frozen-lockfile
pnpm --filter @helios/ui build
pnpm --filter @titration/titration build
ConnectionStrings__titration="Host=localhost;Port=5487;Username=postgres;Password=titration;Database=titration" Hfs__BaseUrl=http://localhost:5172 pnpm --filter @titration/titration dev
services__titration__http__0=http://localhost:5162 pnpm --filter @titration/web dev --port 5184 --strictPort
```

Ready when: `curl -s http://localhost:5162/health` answers 200 and `GET http://localhost:5184` answers 200.

## Preconditions

- Docker Desktop with Linux containers; ports 5487, 5172, 5162 and 5184 free. Browser 1440 × 900.
- `H` means `-H "X-Organization-Id: northgate-health" -H "Content-Type: application/json"`; `A` means `http://localhost:5162/analyses/pending-by-weekday`.
- Create 0.1 and 0.2 exactly as in the preconditions of `02-history-list-and-detail/validation.md`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5184/analyses/pending-by-weekday/history/0.1 and click Open read-only | URL `/analyses/pending-by-weekday/editor?version=0.1`; a band under the views line reads "Viewing version 0.1 · read-only" and "The current version is 0.2." with a "Back to History" link; the head shows the badge, Ask and the title and no Save version, Publish or Run |
| 2 | Click block 1 | Its code does not end with `-- grouped by week`; the editor does not accept typing (press End, type `x`: the text is unchanged); no Run block, Add block, Delete, Move or Add to document controls anywhere; the head does not read "Unsaved changes" |
| 3 | Click Back to History | URL `/analyses/pending-by-weekday/history/0.1` with 0.1 selected |
| 4 | Click Editor in the views line, click block 1 | The code ends with `-- grouped by week`; typing `x` at the end works and the head reads "Unsaved changes" |
| 5 | Open http://localhost:5184/analyses/pending-by-weekday/editor?version=0.2 | The band reads "Viewing version 0.2 · read-only" with no "The current version is" text |
| 6 | Open http://localhost:5184/analyses/pending-by-weekday/editor?version=9.9 | The page reads "Version 9.9 was not found." with a Back to History link |
| 7 | `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` | Both exit 0 |
| 8 | `grep -rnE "#[0-9a-fA-F]{6}" apps/web/src --exclude=theme.css` and `grep -rnE "<(button|input|select|textarea|table|nav|aside|dialog|kbd)[ >]" apps/web/src --include=*.tsx --exclude=*.test.tsx --exclude=UserMenu.tsx` | No output from either |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker rm -f titration-pg-validate titration-hfs-validate
```
