The ⌘K palette: a 640px raised panel for searching, running commands and asking the assistant, in one list.

**Use when** the user opens the Ask field or presses ⌘K; the same panel in shortcuts mode answers ?. With the confirmation box it is the only modal-like surface in the app.

**You provide** `tn-palette` with `__input`, then `__group` labels and `__row` buttons (icon, `__main`, `__meta`). The last row is `__ask` ("Ask the assistant: …", Enter). End with `__foot`. In shortcuts mode rows are plain `div`s ending in `__keys` holding `tn-kbd`.

**Do** mark the active row `aria-selected="true"`, close on Esc, and hint "Type / for assistant commands".
**Don't** put forms or long content in it, or open a second modal from it.

**Decided in** Shell refinement, 2026-10-08: one palette instead of a search page plus a command menu; everything else is shown in place.
**Tokens:** `--surface`, `--surface-border`, `--shadow-dialog`, `--radius-card`, `--accent-soft` (active row), `--accent-text`, `--input-bg` (foot), `--scrim`.
