# Epic 01 · The frame and the kit a page is written with

Feature: `analysis-artifact` · Status: see `state.json`

## Goal

A page written as JSX can be shown inside a frame that has React and the page kit of `@helios/ui` and nothing else: no network, no session, no way out. The kit's components know how to look while their calculation is loading, when it was not calculated and when it failed. The library also gains the parts the product draws around a page: the header of the artifact, the line under it, the row in the conversation and the read-only view of files.

## Why this is one testable unit

Nothing here needs the application running: the frame is proven by a test suite that drives real browsers against the built web app, and the kit and the product parts are seen in Storybook.

## Start

No stack is needed. From `/home/andres/Helios/titration/.claude/worktrees/analysis-artifact`, with the prefix `ENV` of the validation files:

```sh
ENV pnpm --filter @helios/ui build
ENV pnpm --filter @titration/web test:frame
ENV pnpm --filter @helios/ui storybook -- --port 6306
```

Open: Storybook at http://localhost:6306. Ready when: the sidebar lists the group `Page`.

## Scenarios

### S1 · The frame keeps a page in

- Given: the web app built
- When: the person runs the frame suite
- Then: every test passes on each browser: a page made of kit components is shown; fetch, an image from another site, a navigation, a popup and a read of the app's window all fail; a page with a syntax error, an unknown import or a component that throws reports its kind and line; a page that never finishes is reported as hung

### S2 · A part while it loads and when it fails

- Given: Storybook open
- When: the person opens `Page/Stat` and looks at Loading, Not calculated and Failed
- Then: Loading draws a still skeleton under the label; Not calculated reads "Not calculated"; Failed reads "This part could not be calculated." with its reason and Try again

### S3 · The header of an artifact

- Given: Storybook open
- When: the person opens `Patterns/ArtifactHeader`
- Then: a title, one muted subtitle, Visual and Source, Save to Library and More disabled, and Close

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-artifact-frame` | L | none | The sandboxed frame, its bridge and its escape suite |
| `02-page-kit` | M | none | `@helios/ui/page` with loading, not calculated and failed |
| `03-page-scope` | S | `02-page-kit` | The generated list of what a page may import |
| `04-product-parts` | M | none | Header, data line, conversation row, file view |
