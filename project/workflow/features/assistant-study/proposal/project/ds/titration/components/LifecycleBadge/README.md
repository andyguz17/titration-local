A quiet status badge for where an Analysis or Report is in its life, readable at a glance in libraries and headers.

**Use when** showing lifecycle: Analysis (Draft, Validated, Published, Hook-enabled, Deprecated) and Report (Draft, In review, Approved, Published, Superseded).

**You provide** the state as class `tn-lifecycle--draft | validated | published | hook | deprecated | in-review | approved | superseded` with the label as text.

**Do** show one badge per record, beside its name, and keep the same word everywhere.
**Don't** add wizards, progress steps or custom colors; Draft and Superseded stay neutral so only action states draw the eye. Never strike through the label.

**Tokens:** `--muted-soft` with `--muted-text` (draft), `--ok-soft` with `--ok` (validated, approved), `--accent-soft` with `--accent-text` (published), `--accent-strong` with `--on-accent` (hook), `--warn-soft` with `--warn` (in review), `--outline` (deprecated, superseded).
