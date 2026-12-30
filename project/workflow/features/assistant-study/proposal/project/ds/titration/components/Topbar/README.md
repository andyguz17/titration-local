The 53px bar above every page: the Ask field on the left, theme toggle and avatar on the right, nothing else.

**Use when** on every page, over the content pane, sharing the sidebar's hairline so the two read as one frame. The left control is the AskField component; see AskField.

**You provide** `header.topbar.topbar--ask` holding the `tn-ask` button, then `topbar__tools` with the theme toggle (two 24px round buttons, `aria-pressed`, `aria-label`) and the avatar (36px circle, initials; a `button` with `topbar__avatar--on` while the user menu is open).

**Do** keep it identical on every page.
**Don't** add a title, breadcrumbs, notifications, an organization switcher (it lives under the brand) or page actions.

**Decided in** Shell refinement, 2026-10-08: page names and actions belong to the page head; the bar only carries what is global.
**Tokens:** `--topbar-height`, `--bg`, `--divider`, `--surface`, `--surface-border`, `--shadow-surface`, `--muted`, `--text-strong`.
