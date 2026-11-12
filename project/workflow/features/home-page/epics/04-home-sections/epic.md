# Epic 04 · Home sections

Feature: `home-page` · Status: see `state.json`

## Goal

Home shows the lead's morning as on H1: Needs you in the wide column with one button per row, Pick up where you left off and Coming up in the sticky margin. Each section loads on its own with skeletons, says when it could not load and offers Retry without blocking the others, and the dark theme shows the same page as H4.

## Why this is one testable unit

A person opens Home in a browser, compares it with the H1 and H4 artboards, chooses buttons and watches where they land, stops the service to see the notices and Retry.

## Start

Run in `/home/andres/Helios/titration/.claude/worktrees/home-page`, each server in its own terminal (PowerShell: set each variable with `$env:NAME=value` before its command).

```sh
pnpm install --frozen-lockfile
pnpm --filter @helios/ui build
pnpm --filter @titration/titration build
pnpm --filter @titration/titration dev
services__titration__http__0=http://localhost:5162 pnpm --filter @titration/web dev --port 5184 --strictPort
```

Open: http://localhost:5184/ at 1440 × 900, next to `docs/design/mockups/home/Home-Lead.dc.html` and `Home-Dark.dc.html`. Ready when: the greeting with "Maya" shows.

## Scenarios

### S1 · Land on Home with a queue

- Given: both servers running
- When: the person opens http://localhost:5184/
- Then: Needs you shows the count 4 and four rows: "Needs review" with "Review", "Changes requested" with "Open comment", "Run failed" with "Open run", "Broken reference" with "Fix", each with its title, context and age ("2 h", "5 h", "6 h", "yesterday"); Pick up where you left off shows four items with badges Published, In review (with the Assistant mark), Draft, Run; Coming up shows three entries with "last run ok", "last run failed" (warning weight), "Shadow preview"

### S2 · One button per row

- Given: S1
- When: the person chooses "Review", then goes back and chooses "Open comment"
- Then: "Review" opens Analyses and "Open comment" opens Reports, each marked in the sidebar; Back returns to Home with the same rows

### S3 · A section that cannot load

- Given: the web running, `titration` stopped
- When: the person opens Home
- Then: the greeting and the three section titles show; Needs you says "Could not load what needs you.", Pick up "Could not load your recent items.", Coming up "Could not load scheduled runs.", each with Retry; after starting the service, Retry in one section fills that section only

### S4 · Loading

- Given: the web tests
- When: the person runs `pnpm --filter @titration/web test`
- Then: the tests named for the loading state of each Home section pass (skeletons under each section title, no shimmer)

### S5 · Dark

- Given: S1
- When: the person switches the theme from the Shell's toggle
- Then: the same page, same layout and texts, in the dark theme, as on H4; the error notices of S3 also read in dark

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-needs-you` | M | `03-web-connection/02-home-service-and-store` | Needs you rows from the attention answer, one button each |
| `02-margin` | M | `03-web-connection/02-home-service-and-store` | Pick up where you left off and Coming up in the sticky margin |
| `03-loading-and-errors` | M | `04-home-sections/01-needs-you`, `04-home-sections/02-margin` | Skeletons and per-section notice with Retry |
| `04-dark-check` | S | `04-home-sections/03-loading-and-errors` | The page under the dark theme against H4 |
