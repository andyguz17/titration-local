A comparison table for one measure across groups, with the group's value, a muted tenant-average column and the difference.

**Use when** ranking service lines, hospitals or providers against the tenant average.

**You provide** rows sorted by the measure (worst first), the measure with one decimal, the comparison value in `tn-bench-table__cmp` (muted), the difference in percentage points, and an optional `tn-bench-table__bar` with `--w` set to the share of the scale.

**Do** use tabular figures and right-align numbers; color a difference by whether it is better or worse (`--ok`, `--danger`) and always include its sign.
**Don't** rank by color alone, mix units in a column, or show more than one comparison basis.

**Tokens:** `--muted` (comparison column), `--ok`, `--danger`, `--series-1` (bar), `--accent-soft` (track), `--surface-border`.
