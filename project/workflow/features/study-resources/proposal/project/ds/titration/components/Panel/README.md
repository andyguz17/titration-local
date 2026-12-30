A full-width card padded 18px that hosts detail fields.

**Use when** showing record metadata or settings as labelled values without rail behavior: analysis properties, hook configuration, tenant details.

**You provide** a `kv-grid` or `detail-stack` as its child. The parent owns the rhythm; fields own only their 5px label/value gap.

**Do** put one heading above the panel with `form-legend` or a card head.
**Don't** place `detail__field` directly in `card__body`, or nest panels.

**Tokens:** `--space-7` (18px padding), `--surface`, `--surface-border`, `--radius-card`, `--text`, `--muted` for labels.
