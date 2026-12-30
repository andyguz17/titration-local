A full-width 8px track with a fully rounded fill, for jobs with a known fraction.

**Use when** an export, refresh or run reports percent complete. For unknown duration use `busy-status` with a spinner instead.

**You provide** a width on `progress__bar`, a visible label with the figure beside it, and `role="progressbar"` with `aria-valuenow`. Terminal states use `progress--complete`, `--failed` or `--cancelled`.

**Do** pair the bar with text ("62%, 6,900 of 11,482 rows") and stop the bar at the last known value on failure.
**Don't** animate a fake percentage, or rely on color alone for the failed state.

**Tokens:** `--accent-soft` (track), `--accent` (running), `--ok`, `--danger`, `--muted` (cancelled), `--radius-full`.
