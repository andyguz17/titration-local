The Ask control that floats beside a selection, and the marker that shows a block has chats.

**Use when** the user selects text, a chart point, a table row or cell, or a whole block. `✦ Ask ⌘I` appears at the selection; pressing it opens the assistant with a token in the composer and starters for that kind of selection. `✦ N` sits on the block row in the Editor list and on the block in Document, filled (`--on`) when a chat of the open assistant is about it.

**You provide** the selected run in `.tn-selection`, a `.tn-sel-ask` button (position it inside a `position: relative` host) with the spark icon and a `.tn-kbd`, and `.tn-chats` (+ `--on`) with an `aria-label`.

**Starters by selection:** text: Explain, Rewrite, Make it shorter, Cite the run. Chart point or series: Explain this point, Why it changed, Rows behind it, Annotate. Table row or cell: Explain, Rows behind it, Compare with last run. Whole block: Explain the code, Change it, Add a block after.

**Don't** open a popover with the answer or add a second selection menu.

**Decided in** Analysis refinement, 2026-10-08: selecting is the shortest way to say what a question is about.
**Tokens:** `--accent-soft` (selection, marker on), `--accent-text`, `--muted-soft`, `--surface`, `--surface-border` (the hairline that sets the bar apart; it has no shadow).
