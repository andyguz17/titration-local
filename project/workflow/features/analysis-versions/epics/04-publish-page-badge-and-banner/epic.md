# Epic 04 · Publish page, badge and banner

Feature: `analysis-versions` · Status: see `state.json`

## Goal

Publish in the head opens the Publish page: the five checks on the left with their state and reason, what goes out since the last published version on the right, a message and "Publish 1.0" disabled with its reason until every check passes. The head keeps only the badge and Ask. Deprecate is a quiet link at the bottom with a confirmation in place; afterwards every view of the analysis carries the banner "Deprecated on <date> by <who>", the actions are gone and the library lists it as Deprecated. The badge reads Draft, Published or Deprecated; a published analysis opens as a Document.

## Why this is one testable unit

Everything is on the analysis pages and the library in the browser; the service of epic 03 is already verified.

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

Open: http://localhost:5184/analyses/pending-by-weekday/editor. Ready when: the head shows the Draft badge and Publish enabled.

## Scenarios

### S1 · Publish blocked, with the reason

- Given: `pending-by-weekday` with one saved version and no run of it
- When: the person presses Publish in the head
- Then: the Publish page opens; the head shows only the Draft badge and Ask; the views line reads only "‹ Back to the analysis"; the left column "Checks before publishing · 3 of 5 passed" lists Working copy saved (passed), Last run succeeded (Waiting · Run the analysis first, with "Open Runs"), Outputs exist in the last run (Waiting), Clinical drafts reviewed (passed), Views available (passed); the right column reads "Version 1.0", "What goes out · first publication · N added", and the button "Publish 1.0" is disabled with the hint "Waiting for the last run"

### S2 · Publish

- Given: a run of the latest version finished ok (Run in the Editor, wait for it)
- When: the person opens Publish, types "First publication" and presses Publish 1.0
- Then: the page returns to the analysis, which opens as a Document; the badge reads Published; History lists "1.0 · Published · First publication" first; the library row reads Published

### S3 · Unsaved changes block publishing

- Given: a published analysis and one edit typed in a block
- When: the person opens Publish
- Then: Working copy saved reads "Waiting · Save a version first" with "Open the editor"; the button is disabled with "Waiting for Save version"

### S4 · Deprecate

- Given: a published analysis on its Publish page
- When: the person presses the link "Deprecate this analysis", reads the box "Deprecate this analysis? Scheduled runs stop and every view shows the notice. Reports that cite its versions keep working." and presses Deprecate
- Then: the analysis opens as a Document with the band "Deprecated on <today's date> by <the person's name>" under the head; the badge reads Deprecated; Save version, Publish and Run are absent; the Editor, History and Runs still open with the same band; in History, Restore is absent; the library row reads Deprecated

### S5 · Defaults by state

- Given: the library
- When: the person opens a Draft analysis, then a Published one
- Then: the Draft opens in the Editor; the Published one opens as a Document whose source line names the published version

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-publish-page` | M | epic 03 ticket 03, epic 02 ticket 02 | The Publish route and page: checks, what goes out, message, the disabled button with its reason, the task-view head |
| `02-deprecate-banner-and-read-only` | M | epic 03 ticket 04, 01, epic 02 ticket 04 | Deprecate link with the box; the banner on every view; actions absent; library status |
| `03-badge-and-document-default` | S | epic 03 ticket 01, 01 | Three badge states in the web and `@helios/ui`; Document by default when published; source line with the version |
