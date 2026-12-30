The action button: 30px high, 12px horizontal padding, 12px/500 text, 4px radius, on a raised surface.

**Use when** the user triggers an action. One `btn--primary` per view (Run, Commit, Publish); `btn--danger` for destructive actions; `btn--current` marks the active option in a group; `btn--icon` is a 32px square for icon-only actions.

**You provide** the label (a verb, sentence case) and, while work runs, `aria-busy="true"`; the label turns transparent so the width holds and a spinner shows.

**Do** keep geometry identical across variants; they change emphasis only. Disable with the `disabled` attribute and say why in a hint.
**Don't** use primary for navigation, put two primaries side by side, or add exclamation marks.

**Tokens:** `--surface`, `--surface-border`, `--shadow-surface`, `--radius-button`, `--accent-soft` (hover), `--accent-strong` with `--on-accent` (primary), `--danger`, `--button-height`.
