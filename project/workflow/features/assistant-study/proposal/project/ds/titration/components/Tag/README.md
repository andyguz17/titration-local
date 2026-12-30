A 20px fully rounded status pill, 11px/600, for tables and lists.

**Use when** labelling a row or record with a state or type: Send-out, Failed, Shadow, In house. Status always sits as text on its soft pair.

**You provide** one or two words. Variants: `tag--ok`, `--warn`, `--danger` (status pairs), `--muted` (neutral state), `--accent` (type or selection), `--outline` (quiet metadata).

**Do** pick the variant by meaning, not appearance, and keep the text visible in every state.
**Don't** use a tag as a button or filter (use `chip`), or put a dot-only tag in a table; use `status-dot` with a label.

**Tokens:** `--ok`/`--ok-soft`, `--warn`/`--warn-soft`, `--danger`/`--danger-soft`, `--muted-text`/`--muted-soft`, `--accent-text`/`--accent-soft`, `--radius-full`.
