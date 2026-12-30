The panel (white, a 1px hairline border, no shadow): one per page at most, for a single call to action.

**Use when** the page has one thing to start and it deserves weight, like Home's empty state "Start here" (Tests Pending at Discharge: Create from template, Ask the assistant to build it). It is not for grouping page content.

**You provide** `card` with `card__body`, a title, one or two sentences, and at most one primary button with one secondary. Put it inside a titled `tn-section`.

**Do** keep it to one card, with the action inside it.
**Don't** build grids or stacks of cards, wrap lists or tables in one, or nest cards; pages are typographic sections and lists (see Section and ListRow).

**Decided in** Home refinement, 2026-10-08: dashboards of cards made every item equally loud; only the first-run call to action gets a raised panel.
**Tokens:** `--surface`, `--surface-border`, `--radius-card`, `--text-strong`.
