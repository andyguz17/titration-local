# Epic 02 · Honest start

Feature: `analysis-one-shot` · Status: see `state.json`

## Goal

A fresh installation is clean: no analyses, no folders beyond Unsorted, no runs, no templates. New analysis offers two ways to start, Describe it to the Assistant first and Start from the data second; the Templates group appears only when the Organization has a template, and nothing says "Later release" or "maintained by Titration". The fictional Northgate analyses sample still exists for our own validation, behind the existing sample option, off by default, and Aspire turns it on only when asked.

## Why this is one testable unit

The person starts the stack against a fresh database, opens Home and New analysis, and sees the empty state; they restart with the sample option and see the Northgate analyses back. The endpoints answer the same facts without the browser.

## Start

```sh
cd apphost && aspire run                                   # fresh volume: no sample analyses
cd apphost && aspire run -- --Titration:SeedSamples=true   # with the Northgate sample
```

Open: http://localhost:5174/analyses/new. Ready when: the page shows "New analysis". Requests to the service go to http://localhost:5162 with header `X-Organization-Id: northgate-health`.

## Scenarios

### S1 · Nothing seeded

- Given: the stack started without the sample option on a fresh PostgreSQL volume
- When: the person opens Analyses and Home
- Then: Analyses lists only the folder Unsorted with no analysis; Home shows the Start here panel ("Nothing here yet. Create your first analysis or describe it to the Assistant."); `GET /analyses/templates` answers `{ "items": [] }`.

### S2 · Two ways to start

- Given: the same start
- When: the person opens New analysis
- Then: the left list shows, in order, "Describe it to the Assistant" and "Start from the data"; there is no Templates group, no "Later release" entry and no note about templates being maintained by Titration; the Describe it detail is selected.

### S3 · The sample is back when asked

- Given: the stack restarted with `--Titration:SeedSamples=true`
- When: the person opens Analyses
- Then: the Northgate sample folders and analyses are listed as before, with their runs and versions.

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-templates-from-the-service` | M | none | `GET /analyses/templates` lists the Organization's templates (none today); the built-in TPAD template is no longer offered; `from-template` answers 404 for an unknown template |
| `02-sample-analyses-behind-the-seed-option` | M | none | The Northgate analyses sample follows `ProductDatabase__SeedSamples`; Aspire passes `Titration:SeedSamples`, default false |
| `03-new-analysis-without-templates` | S | `01` | The web lists templates from the service; the group is absent when empty; Describe it first; "Later release" and the note removed |
