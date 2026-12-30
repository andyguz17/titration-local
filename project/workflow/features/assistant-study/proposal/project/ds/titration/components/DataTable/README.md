The dense table: 13px cells, uppercase 10px headers, 9px by 14px cell padding, always inside a `table-wrap` scroll container.

**Use when** listing records the user scans and compares: tests, runs, analyses, providers.

**You provide** semantic `table` markup with `th` headers. Put `col-num` on numeric columns (tabular figures, aligned like text), `col-actions` on the last column for icon buttons, and a `data-table__empty` row when there is nothing. Mark a selected row with `aria-selected="true"`.

**Do** keep one line per row, put units in the header, and use the same decimals down a column.
**Don't** center data, color whole rows for status, or hide the only action behind hover.

**Tokens:** `--surface-border` rules, `--muted` headers, `--text` cells, `--muted-soft` at 45% (row hover) and `--muted-soft` (the open row, `aria-current="true"`), `--accent-soft` (a row selected to act on), `--text-strong` for codes.
