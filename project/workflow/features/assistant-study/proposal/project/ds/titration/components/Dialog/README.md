A confirmation box: a 460px raised panel over a 45% scrim.

**Use when** an action changes something and the user should confirm it, like "Restore v1.2.0". With the ⌘K palette (see CommandPalette) it is one of the only two modal surfaces in the app; everything else shows in place.

**You provide** a title that names the action, one sentence of consequence, and an action row with Cancel first and the primary last, named for the action ("Restore"). Esc and Cancel both close.

**Do** say what changes and what is kept ("Nothing is lost").
**Don't** use a dialog for forms, information, content or choices, open one from another, or add fields; use a page, a list and detail, or a `notice`.

**Decided in** Shell refinement, 2026-10-08: modals only for confirmations and the palette, so the user never loses their place for content.
**Tokens:** `--scrim`, `--surface`, `--surface-border`, `--shadow-dialog`, `--radius-card`, `--text-strong` (title), `--muted` (body). This preview shows the static layout; position it fixed and centered in the app.
