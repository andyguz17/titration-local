One line of a typographic list: a title, a muted meta line and a small trailing value, separated by hairlines.

**Use when** listing things that open elsewhere or inform: recent items, search results, chats, runs on Home. For things you pick and keep on screen beside a detail, use ListDetail items instead.

**You provide** `tn-row` with `__title`, `__meta` and `__when` (`__when--mono` for dates and ids). Add `tn-row--icon` for a leading 16px icon, `tn-row--link` on an `a` or `button` for a hover row, and `__open` for the "open" marker on chats that already have a tab. Mark anything the assistant changed with `tn-agent` and the spark icon in the meta.

**Do** keep the title to one line and let the meta carry who and when.
**Don't** make rows into cards, add a border around the list, or bold the meta.

**Decided in** Home and Shell refinements, 2026-10-08: the same row serves Home, search and the chat list so lists feel like one thing.
**Tokens:** `--surface-border`, `--muted-soft` at 45% (hover), `--accent-text` (open, agent), `--text-strong`, `--muted`.
