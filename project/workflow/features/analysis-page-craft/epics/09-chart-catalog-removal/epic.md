# Epic 09 · ECharts and the chart catalog are gone

Feature: `analysis-page-craft` · Status: see `state.json`

## Goal

The drawing library, the chart spec, the catalog and their mirror in the service no longer exist in the repository; a page of the earlier design that drew a chart shows its rows as a table.

## Why this is one testable unit

Three commands on the worktree answer it, and one page opened by its address.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py analysis-page-craft up
```

Open: http://localhost:5774. Ready when: the Start page of Titration shows and a new Conversation can be opened.

## Scenarios

Each scenario is observable from the outside: a page, an endpoint, a file, a log line.

### S1 · Nothing of the library is left

- Given: the worktree with its dependencies installed
- When: you run `git grep -i -l echarts -- ':!docs/decisions' ':!docs/design' ':!*.md' | wc -l` and `grep -c -i echarts pnpm-lock.yaml`
- Then: both print `0`

### S2 · The repository is green

- Given: the same worktree
- When: you run `pnpm check && pnpm test && pnpm build`
- Then: all three end without error

### S3 · An earlier page still opens

- Given: an analysis of the earlier design with a chart block, if any is still reachable by its address
- When: you open it
- Then: the block shows its title and a table of its rows

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-earlier-pages-show-rows` | M | `08-sources-charts/01-sources-own-charts` | Pages of the earlier design show a chart's rows as a table |
| `02-service-without-chart-rules` | M | none | The service no longer carries the chart spec and its rules |
| `03-delete-chart-library` | M | `09-chart-catalog-removal/01-earlier-pages-show-rows`, `09-chart-catalog-removal/02-service-without-chart-rules`, `06-native-playbooks/06-kit-without-charts` | ECharts, the chart spec and the catalog are deleted |
