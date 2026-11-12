# Epic 06 · The Assistant picks the kind

Feature: `analysis-chart-kinds` · Status: see `state.json`

## Goal

Asked for a chart, the Assistant chooses the kind of the catalog that fits the question, writes the earlier block that prepares its table when the kind needs one, and gets it right at the first attempt, because its chart skill lists every kind with what it requires.

## Why this is one testable unit

A person asks the Assistant for a distribution in the web and sees a histogram appear with its preparing block; the skill file shows the fifteen kinds.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py analysis-chart-kinds up
```

Open: http://localhost:5274/analyses. Ready when: the list shows "Chart kinds sample" and Ask is available in the head.

## Scenarios

Each scenario is observable from the outside: a page, an endpoint, a file, a log line. No internals. These are the steps `/manual-validation` walks the person through.

### S1 · A distribution becomes a histogram

- Given: "Chart kinds sample" open in the Editor with a finished run
- When: you open Ask, start a new Conversation and send: "Add a chart of how stay length is distributed, using the table from the first block.", then approve the Plan
- Then: the analysis gains a Compute (or SQL) block that builds the bins and a chart block after it whose code has `"kind": "histogram"`; the chart is drawn; no block reads "Chart spec is not valid" or "Chart data cannot be drawn" at any moment

### S2 · The skill lists the catalog

- Given: the worktree
- When: you open `services/assistant/.agent/skills/blocks/analysis-chart/SKILL.md`
- Then: it has a table with the fifteen kinds, when to use each and the columns each requires, and one worked example per shape of data; it never names the drawing library

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-chart-skill-from-catalog` | M | `02-catalog-and-spec/02-data-rules-by-shape`, `05-editor-draws-and-selects/01-editor-document-run` | Chart skill with the table generated from the catalog and one example per shape |
