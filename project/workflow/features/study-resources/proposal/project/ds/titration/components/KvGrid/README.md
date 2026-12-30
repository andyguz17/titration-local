A two-column key/value layout with 14px row gaps and 18px column gaps; it collapses to one column at 1250px.

**Use when** showing a record's properties: run details, hook settings, report metadata.

**You provide** `detail__field` children, each with a micro-label (`detail__label`) and a value. Use `detail__field--wide` for long values such as descriptions and URLs. `detail-stack` is the vertical version with a 12px gap.

**Do** keep labels to one or two words, in sentence case (they render uppercase).
**Don't** add outer margins to fields, or use a grid for tabular data; use `data-table`.

**Tokens:** `--space-2` (5px label/value gap), `--space-5` (14px row gap), `--space-7` (18px column gap), `--space-4` (12px stack gap), `--muted` labels, `--text` values.
