An inline value in report prose that is bound to a run, so every number in the text traces to its source.

**Use when** a report sentence quotes a result. Click opens a popover with the run, version, data as of and source block.

**You provide** a `tn-value-chip` button inside a `tn-value-chip-wrap`, the formatted value, and a state: normal, `--newer-run` (a newer run exists; offer "Update to newer run"), or `--broken` (the source block or run is gone; the value shows struck through).

**Do** fix numbers by updating the binding, never by typing over the chip. State the reason in the popover for any non-normal state.
**Don't** re-bind silently or use the chip for text that is not a number.

**Tokens:** `--accent-soft` with `--accent-text`, `--warn-soft` with `--warn`, `--danger-soft` with `--danger`, `--radius-small`, `--shadow-dialog` (popover), tabular figures.
