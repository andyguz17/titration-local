A row in Home "Needs you": a kind tag, what needs a person and why, its age, an Ask button and one action.

**Use when** listing items that wait on the user: clinical drafts to review, changes requested, failed runs, broken references, approvals. Rows sit in a `.tn-section`, edge to edge, with a hairline between.

**You provide** `.tn-attention` with a 132px `__kind` column holding a `tag`, a `__title` (14px) and `__meta` line, `__when` (2 h, 5 h, yesterday), and `__actions` with the icon button `__ask` and one `btn`. Use `btn--primary` only when the page's job is the approval.

**Do** sort by urgency, then age, and say who is waiting. The Ask button shows on hover and focus (forced visible on the first row here). Use `.tn-skeleton` rows while loading.
**Don't** add a second action, or use it for activity history.

**Decided in** Home refinement, 2026-10-08: Home opens on what needs the person, one action each, with the assistant one click away.
**Tokens:** `--accent-soft` (hover), `--text-strong`, `--muted`, `--muted-soft` (skeleton), `--surface-border`, tag colors.
