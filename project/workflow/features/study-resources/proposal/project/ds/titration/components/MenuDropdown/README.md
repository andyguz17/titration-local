The flat menu: a 268px raised list with labels, items and plain lines, opened from the brand organization button or the avatar.

**Use when** switching organization (only with several), reading the user's access and signing out, or the actions of a block (⋯). It lists things in place; it never holds content.

**You provide** `tn-menu` with `__label`, `__item` (icon, text, `__check` or `__meta`), `__sep`, and for the user menu `__who` (`__name`, `__mail`), `__kv` lines, `__note` and `__foot`. Mark the trigger `aria-expanded="true"` while open and give the menu `role="menu"`.

**Do** keep items to one line and put the version in the foot.
**Don't** nest menus, put forms or search inside, or use it for choices that need a sentence (use a list and detail).

**Decided in** Shell refinement, 2026-10-08: the user sees their roles and what the assistant can read right where they sign out; the organization name is not a selector unless there is a choice.
**Tokens:** `--surface-top`, `--surface-border`, `--shadow-dialog`, `--accent-soft` (hover), `--accent-text` (check), `--muted`, `--text-strong`.
