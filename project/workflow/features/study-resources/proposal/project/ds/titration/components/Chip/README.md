A fully rounded 26px facet or filter chip with an optional count.

**Use when** narrowing a list: service line, status, hospital. Current chips use `aria-current="true"`; a chip may hold a checkbox for multi-select.

**You provide** a label, and a `count` span when the number helps. Counts use tabular figures.

**Do** show the active set first and offer "Clear filters" once any chip is on.
**Don't** use chips for status (use `tag`) or as buttons that run actions (use `btn`).

**Tokens:** `--surface-border`, `--radius-full`, `--text`, hover `--accent` border, current `--accent-soft` fill with `--text-strong` at 600, count `--muted`.
