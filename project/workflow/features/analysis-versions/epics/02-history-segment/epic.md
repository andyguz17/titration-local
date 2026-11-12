# Epic 02 · History segment

Feature: `analysis-versions` · Status: see `state.json`

## Goal

In the analysis page the person presses Save version, writes a message in a box in place and gets a numbered version; the head stops saying "Unsaved changes". The views line gains History N: the versions on the left with a Working copy row, the selected version on the right with what changed per block, "Show the code that changed" on every changed row, the summary line when it exists and a quiet "Writing a summary of the changes…" while it is pending. Open read-only shows that version's Editor without actions; Restore asks in a box in place and makes a new version.

## Why this is one testable unit

Everything happens on the analysis pages in the browser: save, see History, open a version, restore. The service of epic 01 is already verified.

## Start

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-versions`, each server in its own terminal (PowerShell: `$env:NAME = "value"` before a command).

```sh
docker run --name titration-pg-versions -e POSTGRES_PASSWORD=titration -e POSTGRES_DB=titration -p 5487:5432 -d postgres:17
docker run -d --name titration-hfs-versions -p 5172:8080 -e HFS_DATABASE_URL=//tmp/fhir.db ghcr.io/heliossoftware/hfs:0.2.5
pnpm install --frozen-lockfile
pnpm --filter @titration/fhir-load generate --out packages/fhir-load/out
pnpm --filter @titration/fhir-load load packages/fhir-load/out --url http://localhost:5172 --organization northgate-health
docker build -t titration-analysis-runtime:1 -f services/titration/Titration.Infrastructure/Analyses/Runtime/Dockerfile services/titration
pnpm --filter @helios/ui build
pnpm --filter @titration/titration build
ConnectionStrings__titration="Host=localhost;Port=5487;Username=postgres;Password=titration;Database=titration" Hfs__BaseUrl=http://localhost:5172 pnpm --filter @titration/titration dev
services__titration__http__0=http://localhost:5162 pnpm --filter @titration/web dev --port 5184 --strictPort
```

Open: http://localhost:5184/analyses/pending-by-weekday/editor. Ready when: the page shows the analysis head with Save version enabled and the views line reads Editor, Document, Runs 0, History 0.

## Scenarios

### S1 · Save a version

- Given: the Editor of `pending-by-weekday` with block 1 selected and one line `-- grouped by week` typed at the end of its code; the head reads "Unsaved changes"
- When: the person presses Save version, types "Group by week" in the Message field of the box that opens under the head and presses Save
- Then: the box closes, the head no longer reads "Unsaved changes", the views line reads History 1, and History lists "0.1 · Group by week" with the person's name and "just now"

### S2 · See what changed

- Given: two versions (a second save after another edit to block 1)
- When: the person opens History and selects 0.2
- Then: the detail reads "What changed · 0 added · 1 changed · N unchanged"; block 1's row shows "Changed", the fact line "Code changed · +1 −0 lines" and a collapsed "Show the code that changed"; opening it shows the added line in green; no red or green appears anywhere else on the page

### S3 · Working copy row

- Given: History open with no unsaved changes
- When: the person looks at the first row of the list
- Then: it reads "Working copy · No unsaved changes · Same as 0.2"; after editing a block in the Editor and coming back, it reads "Unsaved changes · 1 block changed"

### S4 · Open read-only

- Given: History with 0.1 selected
- When: the person presses Open read-only
- Then: the Editor opens with a band "Viewing version 0.1 · read-only" and a "Back to History" link; Save version, Publish and Run are absent; the code editor does not accept typing; Back to History returns to History with 0.1 selected

### S5 · Restore

- Given: three versions and 0.1 selected in History
- When: the person presses Restore, reads the box "Restore version 0.1? A new version 0.4 will be saved with its content. Unsaved changes on this page will be lost." and presses Restore
- Then: History lists "0.4 · Restored from 0.1" first and selected; the Editor shows block 1 with the code of 0.1; the head does not read "Unsaved changes"

### S6 · Empty state

- Given: the seeded draft `ed-prolonged-tat-orders` with no versions
- When: the person opens its History
- Then: the list reads "No version saved yet. Press Save version to create 0.1." with a Save version button that opens the same message box

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-save-version-in-the-head` | M | epic 01 ticket 01 | Save version enabled, the message box in place, the call with the code on screen, the head and editor bar after saving |
| `02-history-list-and-detail` | M | epic 01 ticket 02, 01 | The History route and segment: list with the Working copy row, detail with facts, summary states and the diff control on every changed row |
| `03-open-read-only` | M | 02 | The Editor in a read-only state for a version, with the band and Back to History |
| `04-confirm-box-in-ui` | S | none | `ConfirmBox` in `@helios/ui`: the in-place confirmation the ui skill fixes |
| `05-restore-with-confirmation` | S | epic 01 ticket 03, 02, 04 | Restore in History with the box and the new version selected |
