A keycap that shows a keyboard shortcut next to the thing it triggers.

**Use when** a control or a row has a shortcut: the Ask field (⌘K), palette rows (Enter), footers (↑↓, Esc), menu items (?), the shortcuts list.

**You provide** one `tn-kbd` span per key. A sequence such as G then H is two `tn-kbd` spans side by side; a modifier and a key (⌘K) may share one.

**Do** use the symbol the platform shows (⌘ on macOS) and keep the cap quiet.
**Don't** use it as a button, put it in running prose, or show a shortcut that does not exist.

**Decided in** Shell refinement, 2026-10-08: shortcuts are discoverable where they apply, and the full list opens with ?.
**Tokens:** `--bg`, `--surface-border`, `--muted`, `--font-mono`.
