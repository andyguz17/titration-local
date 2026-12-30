All chats, shown in the dock in place of the open chat, with the documents the assistant uses below.

**Use when** the user presses the clock button (All chats). Chats on this analysis come first, chats from elsewhere after; opening one returns to the conversation as a tab. "Documents it uses" lists what the assistant has read for this analysis.

**You provide** `.tn-chatlist` holding a `__search` field with a labelled input, sections headed by `.tn-label` (+ `__count`), and `.tn-row.tn-row--link` buttons with `__title`, `__when`, `__meta`. Open chats start the time with `<span class="tn-row__open">open · </span>`. Documents use `.tn-row--icon`; a found-by-the-assistant document carries `.tn-agent`.

**Do** say what each chat was about in the meta line and what happened to it ("1 change proposed", "change accepted").
**Don't** open a popover or modal list, group by date, or let a chat from another page be opened without saying where it goes.

**Decided in** Shell and Analysis refinements, 2026-10-08: history is a view of the same dock, not a menu over it; documents sit here because they are context the assistant carries.
**Tokens:** `--surface-border`, `--input-bg`, `--muted-soft` at 45% (hover), `--accent-text`, `--muted`.
