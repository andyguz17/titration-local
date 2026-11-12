# Validation 02 · History list and detail

Feature: `analysis-versions` · Epic: `02-history-segment` · Ticket: `02-history-list-and-detail`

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
- Create 0.1: `curl -s -X POST $H -H "Idempotency-Key: h1" -d '{"message":"First save","blocks":[]}' $A/versions`. With `CODE` the `code` of block `pending-by-weekday-b1` from `curl -s $H $A`, create 0.2: `curl -s -X POST $H -H "Idempotency-Key: h2" -d "{\"message\":\"Group by week\",\"blocks\":[{\"id\":\"pending-by-weekday-b1\",\"code\":$(printf '%s' "$CODE"$'\n'"-- grouped by week" \| jq -Rs .)}]}" $A/versions`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5184/analyses/pending-by-weekday/history | The views line reads Editor, Document, Runs 0, History 2 with History selected; the URL becomes `/analyses/pending-by-weekday/history/0.2`; the list shows a search box, then rows "Working copy · No unsaved changes · Same as 0.2", "0.2 · Group by week" (selected) with a person's name and "just now", and "0.1 · First save"; the footnote reads "A version is saved when you press Save version. Runs always point to one." |
| 2 | Look at the detail | Label "0.2", title "Group by week", buttons Open read-only and Restore; the meta line contains "compared with 0.1"; "What changed" reads "1 changed · N unchanged" (N equals the other blocks); one row with the block type label, the title of block 1, the mark "Changed", the main line "Code changed · +1 −0 lines" and a collapsed "Show the code that changed" |
| 3 | Click "Show the code that changed" | A code diff expands in place with the header naming block 1 and "0.1 to 0.2", one line `-- grouped by week` marked as added (green); no other red or green on the page |
| 4 | `curl -s $H $A/versions/0.2 \| jq .summary.status` | `"pending"` or `"skipped"`. If `"pending"`: the detail shows the status line "Writing a summary of the changes…". If `"skipped"`: no such line |
| 5 | Click "0.1" | URL `/history/0.1`; the meta line contains "first version"; every block is listed with the mark "Added" and a fact starting "Added · "; every row has a collapsed "Show the code that changed" (or "Show the text that changed" for the commentary block) |
| 6 | Type `week` in the list search | Only "0.2 · Group by week" remains among the version rows and the count reads "1 of 2 match"; clear it with × and both rows return |
| 7 | Click Editor, click block 1, type one character at the end of its code, click History | The Working copy row reads "Unsaved changes · 1 block changed"; clicking it shows a detail with a Save version button |
| 8 | Open http://localhost:5184/analyses/ed-prolonged-tat-orders/history | The views line reads History 0; the list reads "No version saved yet. Press Save version to create 0.1." with a Save version button; clicking it opens the Save version box under the head |
| 9 | `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` | Both exit 0 |
| 10 | `grep -rnE "#[0-9a-fA-F]{6}" apps/web/src --exclude=theme.css` and `grep -rnE "<(button|input|select|textarea|table|nav|aside|dialog|kbd)[ >]" apps/web/src --include=*.tsx --exclude=*.test.tsx --exclude=UserMenu.tsx` | No output from either |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker rm -f titration-pg-validate titration-hfs-validate
```
