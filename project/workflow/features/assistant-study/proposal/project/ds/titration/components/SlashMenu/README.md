The command list that opens above the composer when the user types `/`, plus the starters of a new chat.

**Use when** the user types `/` in the composer. Commands are grouped by what happens: Answers here (/explain, /why, /compare), Proposes in the chat (/edit, /add, /draft) and Does now (/run, /find). A new chat with no messages shows `.tn-starters` instead of an empty body.

**You provide** `.tn-slash` (`role="listbox"`) inside `.tn-composer`, with `__group` labels, `__row` options (`aria-selected` on the highlighted one) holding `__cmd` and `__desc`, and a `__foot` with `.tn-kbd` hints. Starters: an `h3`, one sentence, then `.tn-starters__item` buttons.

**Do** keep the starters to three or four, specific to what is selected. The one-sentence rule says answers stay, changes come back as proposals, saving is the user's.
**Don't** write "Proposes in the page": proposals live in the chat. Don't show commands the role may not use; the foot says they are set per role in Admin.

**Decided in** Shell and Analysis refinements, 2026-10-08: the Analysis decision moved proposals from the page into the chat, so the group label changed.
**Tokens:** `--surface`, `--shadow-dialog`, `--accent-soft` (selected row), `--font-mono` (commands), `--muted`.
