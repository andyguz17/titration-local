A timeline of every action on an analysis or report: one line per action, with actor, time and a link to the artefact.

**Use when** a record needs an audit trail users can read: ran, proposed, accepted, edited, committed, restored, exported.

**You provide** `tn-activity__item` per action with a mark, the actor in `tn-activity__who`, the action text, a link in `tn-activity__ref`, and the time as `2026-10-06 09:21`. Add `tn-activity__item--agent` for assistant entries, with a sparkle glyph in the mark and the word "Assistant".

**Do** offer "Undo" on lines that are still uncommitted.
**Don't** hide agent entries or group them under a separate log; they sit in the same timeline.

**Tokens:** `--muted-soft`/`--muted-text` (user mark), `--accent-soft`/`--accent-text` (agent mark), `--divider` connector, `--accent-text` links, `--muted` times.
