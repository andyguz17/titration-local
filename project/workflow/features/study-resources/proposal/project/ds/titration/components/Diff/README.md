An inline text diff: additions on `--ok-soft`, removals on `--danger-soft` with strikethrough. It is for History only.

**Use when** a version comparison or restore in History needs the exact lines. "What changed in words" is the default view; the diff appears only under "Show the code that changed". For the editor look with numbered added and removed lines, use CodeEditor (`__ln--add`, `__ln--del`).

**You provide** `tn-diff__row` lines, each with a gutter sign (`+`, `-`, or blank), using `tn-diff__add` and `tn-diff__del`, and a `tn-diff__meta` line with the cell and the counts.

**Do** show only the changed lines with a line of context, and pair the sign with the color so it reads in grayscale.
**Don't** use red and green in the page editor, in the chat or on proposals (those say the change in words and show the result), or diff whole blocks when one line changed.

**Decided in** Analysis refinement, 2026-10-08: no diffs in the page editor; colored lines live only where people review what changed.
**Tokens:** `--ok`/`--ok-soft`, `--danger`/`--danger-soft`, `--input-bg`, `--surface-border`, `mono-12`.
