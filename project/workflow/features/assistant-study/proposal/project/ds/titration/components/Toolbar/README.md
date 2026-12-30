An in-card section header: title, count, optional 42px search field and actions.

**Use when** a table or list needs a title, a way to find rows and a primary action.

**You provide** `toolbar__title`, a `toolbar__count` (tabular), a `toolbar__search` that holds an icon and an input with a label, and buttons on the right.

**Do** let the search take the free width; keep to one primary action.
**Don't** place filters here; use `chip` rows or the filter rail below it.

**Tokens:** `--input-bg`, `--surface-border`, `--radius-pill`, `--text-strong` title, `--muted` count and icon, 16px gap (`--space-6`).
