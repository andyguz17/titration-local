A large 42px control chip on a raised surface with a 12px radius, used for chart tools and window pickers.

**Use when** a control sits beside a chart or toolbar and needs more presence than a button: date window, grouping, compare-to.

**You provide** a short label and an optional leading icon; use `button.pill` for a clickable pill so native chrome is removed.

**Do** keep one pill row per chart and keep labels under three words.
**Don't** use pills as tags or status; they are controls. Use `tag` for status and `chip` for filters.

**Tokens:** `--surface`, `--surface-border`, `--shadow-surface`, `--radius-pill`, `--muted`. Text is 15px/500 on the surface.
