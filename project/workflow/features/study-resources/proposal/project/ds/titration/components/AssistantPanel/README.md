The assistant dock: a 460px panel on the right edge with open chats as tabs, one conversation in the body, and the composer at the foot.

**Use when** the user asks anything from any page: from the Ask bar, the page-head Ask, a selection (Ask ⌘I) or a block's "Ask about this block". One chat is open at a time; the tabs and the clock button (All chats) switch or list them.

**You provide** `.tn-assistant` with `__head` (`__all` with `aria-pressed`, `__tabs` holding `__tab` buttons with `aria-selected` and a title `<span>` plus `__tab-x`, then New chat, Make wider and Close icon buttons), `__body` (`__about` line and `.tn-turn` blocks) and a `.tn-composer`. Give the dock a height from its parent.

**Do** write answers like a document: question line with the accent rule, prose, an optional table, then the source line. Say what is off in the body when the assistant is unavailable (no access, over limit, offline).
**Don't** use message bubbles, put Save version or any commit in the panel (Save version stays in the page head), or open more than one chat at once.

**Decided in** Shell refinement, 2026-10-08: one assistant, docked right, one chat at a time, so the page and the answer can be read side by side.
**Tokens:** `--bg`, `--divider`, `--accent`, `--accent-soft`, `--text-strong`, `--muted`.
