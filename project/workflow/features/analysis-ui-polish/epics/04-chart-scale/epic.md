# Epic 04 · Charts at the page's scale

Feature: `analysis-ui-polish` · Status: see `state.json`

## Goal

Wherever `@helios/ui` draws a chart (the Document, the block detail in the Editor, the Runs detail, a view's profile), the chart fills its column at one CSS pixel per drawing unit: the recipe's height is kept and the axis and point labels stay at 10–11px, the size of the surrounding text. Issue #53 closes.

## Why this is one testable unit

A person opens the Document of an analysis with a finished run and sees the "Weekly pending rate" chart at the page's scale: labels no bigger than the body text, the chart as wide as the reading column and about 200px tall; the same in the Editor's block detail and in a run's detail.

## Start

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-ui-polish`, in a terminal where `ANTHROPIC_API_KEY` is set (the key is never printed):

```sh
source /home/andres/Helios/titration/.claude/toolchain/env.sh
pnpm install --frozen-lockfile
pnpm --filter @helios/ui build
pnpm --filter @titration/titration build
python3 /home/andres/Helios/titration/.claude/workflow/features/analysis-ui-polish/start_stack.py
```

Open: http://localhost:5174/analyses/tests-pending-at-discharge/document. Ready when: `http://localhost:5174` answers 200 and `http://localhost:3000/health` contains `"database":"available"` (up to 3 minutes). Browser window 1440 × 900.

## Scenarios

### S1 · The Document chart at the page's scale

- Given: the Document of an analysis with a finished run (if the chart section says the block has not run, press Run in the head and wait for the run to finish)
- When: the person reads the section "Weekly pending rate"
- Then: the chart is as wide as the reading column, about 200px tall, its axis labels the same size as the small text of the page (10px) and the value above the last point 11px; nothing is cut.

### S2 · The same in the Editor and in Runs

- Given: the Editor with the chart block selected, then Runs with the last run selected
- When: the person looks at the chart output
- Then: in both places the chart fills the detail column at the same scale as S1; narrowing the window makes the chart narrower without the labels growing or shrinking.

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-chart-at-page-scale` | M | none | `@helios/ui/charts` measures its container and draws at one CSS pixel per unit |
