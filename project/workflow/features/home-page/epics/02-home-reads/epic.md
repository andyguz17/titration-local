# Epic 02 · Home reads

Feature: `home-page` · Status: see `state.json`

## Goal

`titration` answers the four reads Home needs (what needs you, recent items, coming up, the data line) with the lead's sample from H1, scoped to the sample Organization, and publishes an OpenAPI document that describes them. Each sample sits behind an interface, with a note naming what replaces it.

## Why this is one testable unit

A person starts the service and opens four URLs and the OpenAPI document; every answer is visible JSON.

## Start

Run in `/home/andres/Helios/titration/.claude/worktrees/home-page`.

```sh
pnpm --filter @titration/titration dev
```

Open: http://localhost:5162/home/attention. Ready when: http://localhost:5162/health answers 200.

## Scenarios

### S1 · What needs you

- Given: the service running
- When: the person opens http://localhost:5162/home/attention
- Then: four items, in this order: "Needs review" (tone `warn`, action "Review"), "Changes requested" (`accent`, "Open comment"), "Run failed" (`danger`, "Open run"), "Broken reference" (`danger`, "Fix"); each with a title, a context, an ISO time and a target

### S2 · Recent items and coming up

- Given: the service running
- When: the person opens `/home/recent` and `/home/upcoming`
- Then: recent has four items (Tests Pending at Discharge `published`; Q3 2026 Executive Briefing `in-review` changed by the Assistant; Physician Benchmarking `draft`; a run with no lifecycle and type "Run"); upcoming has three entries with notes "last run ok", "last run failed" (`warn`), "Shadow preview"

### S3 · The data line

- Given: the service running
- When: the person opens `/home/sources`
- Then: a last-data time at 04:12 and the summary "all four sources receiving"

### S4 · The contract is published

- Given: the service running
- When: the person opens http://localhost:5162/openapi/v1.json
- Then: the document lists the four `/home/...` paths, and `tone` is a string with the five values `neutral`, `accent`, `ok`, `warn`, `danger`

### S5 · Wiring notes

- Given: the branch
- When: a developer opens the four sample readers in the service
- Then: each one says in its header comment which module or adapter replaces it and what it must keep

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-attention-and-recent` | M | `01-titration-service/02-service-scaffold` | `ListAttention`, `ListRecentItems`, shared contract types, sample readers |
| `02-upcoming-and-sources` | M | `02-home-reads/01-attention-and-recent` | `ListUpcoming`, `DescribeSources` (HIE adapter later) |
| `03-openapi-document` | S | `02-home-reads/02-upcoming-and-sources` | Document served at runtime and written at build time |
