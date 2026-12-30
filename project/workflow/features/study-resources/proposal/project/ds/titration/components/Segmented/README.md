The square segmented control: the only tab and filter control in the whole app.

**Use when** switching between views of one record (Editor, Document, Runs, History), filtering a list by status, or choosing between two kinds of thing in a list (Blocks, Data). Everything else that looks like a tab or a filter is this component.

**You provide** `tn-segmented` with `tn-segmented__opt` buttons. For views use `role="tablist"`, `role="tab"` and `aria-selected`; for filters and kind toggles use a `role="group"` with `aria-pressed`. Add a `tn-segmented__count` span for counts.

**Do** keep labels to one or two words and counts current.
**Don't** use underline tabs, plain-text filters, round pill switches or chips for this; never put it in a modal.

**Decided in** Shell refinement, 2026-10-08: one control means the user learns the app once; Analysis added counts and the Blocks | Data toggle.
**Tokens:** `--input-bg`, `--surface`, `--surface-border`, `--shadow-surface`, `--radius-button`, `--muted`, `--text-strong`, `--accent`.
