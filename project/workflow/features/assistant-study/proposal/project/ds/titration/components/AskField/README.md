The Ask field: one 340px button on the left of the topbar that opens the command palette.

**Use when** on every page. It is the single entry for searching, running commands and asking the assistant; it does not hold typed text itself.

**You provide** a `button.tn-ask` with a 16px spark icon, `tn-ask__label` ("Ask or search") and a `tn-kbd` ⌘K, inside `header.topbar.topbar--ask`, followed by `topbar__tools` (theme toggle, avatar). Give it an `aria-label` naming the shortcut.

**Do** keep the label the same on every page.
**Don't** add a second search box to pages, change the label per page, or turn it into an input.

**Decided in** Shell refinement, 2026-10-08: one door for search, commands and questions replaces a separate search field and an Ask button on each page.
**Tokens:** `--input-bg`, `--surface-border`, `--radius-input`, `--accent` (hover border), `--accent-text` (icon), `--muted`.
