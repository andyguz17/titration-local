A bare 28px-square icon action (24px in a compact bar) with the button's 4px radius, for table rows, block headers and card heads.

**Use when** an action is obvious from its icon and space is tight: row menus, close, copy, ask about this.

**You provide** a 16px line icon (1.5px stroke, `currentColor`) and an `aria-label`; the label is the only text, so make it specific ("Close assistant", not "Close").

**Do** use `icon-button--danger` only for delete-style actions, and group related icon buttons with an 8px gap.
**Don't** use it for the primary action of a view, or without an accessible name.

**Tokens:** `--muted` (rest), `--text` (hover), `--accent-soft` (hover fill), `--danger` and `--danger-soft` (danger hover), `--radius-button`, `--button-height`.
