# Validation 01 · Save version in the head

Feature: `analysis-versions` · Epic: `02-history-segment` · Ticket: `01-save-version-in-the-head`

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
- `H` means `-H "X-Organization-Id: northgate-health"`; `A` means `http://localhost:5162/analyses/pending-by-weekday`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5184/analyses/pending-by-weekday/editor | The head shows a Save version button that is enabled (no version yet); the head does not read "Unsaved changes" |
| 2 | Click block 1 in the list; in its code editor press End on the last line, press Enter and type `-- grouped by week` | The head reads "Unsaved changes"; the editor bar does not read "Code is not saved yet · Save version arrives later" |
| 3 | Click Save version | A box appears under the page head with a field labelled "Message" that has focus, the text "Saves version 0.1 with the code on screen.", and buttons Save and Cancel; no dialog overlay |
| 4 | Click Save with the field empty | The field shows "Write what changed" in the error style; `curl -s $H $A/versions` still answers `"versions":[]` |
| 5 | Type `Group by week` and press Enter | The box closes; the head no longer reads "Unsaved changes"; block 1's row does not read "Unsaved changes" |
| 6 | `curl -s $H $A` | `"version":"0.1"`; block `pending-by-weekday-b1`'s `code` ends with `-- grouped by week` |
| 7 | Hover Save version | It is disabled and its hint reads "No changes since 0.1" |
| 8 | Click Cancel after opening the box again by first typing one more character in block 1's code and clicking Save version | The box closes and `curl -s $H $A/versions` still lists one version |
| 9 | Stop the Titration terminal (Ctrl+C), click Save version, type `x`, click Save | The box stays open and shows an error text under the field; the extra character is still in block 1's editor. Start Titration again before the next step |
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
