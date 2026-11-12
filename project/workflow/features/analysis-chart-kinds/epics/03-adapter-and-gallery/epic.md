# Epic 03 · Adapter and gallery

Feature: `analysis-chart-kinds` · Status: see `state.json`

## Goal

Every kind of the catalog is drawn by Apache ECharts with Titration's look, light and dark, through one adapter. The Storybook gallery shows the fifteen kinds, and the previous hand-made charts no longer exist.

## Why this is one testable unit

A person opens the gallery in a browser and sees fifteen charts in the app's colours; one search shows that the library is imported from a single folder.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py analysis-chart-kinds up
```

Open: http://localhost:6106/?path=/story/charts-catalog--all-kinds. Ready when: the Storybook sidebar shows `Charts` › `Catalog`.

## Scenarios

Each scenario is observable from the outside: a page, an endpoint, a file, a log line. No internals. These are the steps `/manual-validation` walks the person through.

### S1 · The gallery shows the fifteen kinds

- Given: the stack is up
- When: you open http://localhost:6106/?path=/story/charts-catalog--all-kinds and then `All Kinds Dark`
- Then: fifteen charts are drawn, each under its kind name, with the series colours of the app; the dark story shows the same fifteen on the dark surface; no chart reads "could not be drawn"

### S2 · One kind, one story

- Given: the stack is up
- When: you open the stories `Histogram`, `Box Plot`, `Heatmap` and `Control` under Charts › Catalog
- Then: each draws its chart: bars that touch for the histogram, boxes with whiskers, a grid of cells, a line with three limit lines

### S3 · The library lives in one folder

- Given: the worktree
- When: you search the repository for imports of `echarts`
- Then: every hit is under `packages/ui/src/components/chart/echarts/`; `line-chart.tsx`, `bar-chart.tsx` and `chart-geometry.ts` no longer exist

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-adapter-theme-and-series-kinds` | L | `02-catalog-and-spec/02-data-rules-by-shape` | ECharts adapter, theme from tokens, SVG, the seven series kinds |
| `02-remaining-kinds` | M | `03-adapter-and-gallery/01-adapter-theme-and-series-kinds` | Scatter, bubble, histogram, box plot, heatmap, funnel, waterfall, control |
| `03-gallery` | S | `03-adapter-and-gallery/02-remaining-kinds` | Storybook `Charts/Catalog`: one story per kind, all kinds light and dark |
| `04-retire-svg-charts` | M | `03-adapter-and-gallery/02-remaining-kinds` | Remove the own-SVG charts, recipes and pixel checks |
