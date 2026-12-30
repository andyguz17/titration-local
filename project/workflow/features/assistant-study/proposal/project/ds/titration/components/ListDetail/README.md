The page pattern for anything that holds several things: a 320px list on the left, the selected thing on the right without a frame.

**Use when** a page has blocks, runs, versions, data views, checks or starting points: the Editor, Runs, History, New analysis. The list never goes away for sub-tasks; the detail changes.

**You provide** `tn-split` with `tn-split__list` (a `tn-segmented` on top when there are two kinds, then `tn-items` of `tn-item` buttons) and `tn-detail` (`__head` with a `tn-label` and `__title`, `__actions`, content, `__nav` for previous and next). Items hold `__lead` (number or icon), `__kind`, `__side`, `__title`, `__meta`; mark the selected one `aria-current="true"`. States: `--waiting`, `--edited`, `--failed`, `--running`. Compare mode adds `tn-compare-bar` and `tn-ab` marks.

**Do** say the state in the meta ("Change waiting in the chat").
**Don't** use cards, a second list inside the detail, or a modal for a sub-task.

**Decided in** Analysis refinement, 2026-10-08: one reading order everywhere, and the user always sees where they are among the siblings.
**Tokens:** `--muted-soft` (the open row, with `--muted-text` on it; a row under the mouse is `--muted-soft` at 45%), `--warn`, `--danger`, `--surface-border`, `--muted`, `--text-strong`.
