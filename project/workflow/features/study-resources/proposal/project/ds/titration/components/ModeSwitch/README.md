A square segmented control for a hook's mode: Off, Shadow, Silent log, then Live behind a separator and a lock.

**Use when** setting how an encounter-discharge hook runs. Shadow is the default and the safe choice. Going live is a deliberate, reviewed, logged step with evidence attached.

**You provide** a `role="radiogroup"` with `tn-mode-switch__opt` buttons carrying `aria-checked`, a `tn-mode-switch__sep` before the last one, and the `--live` modifier on Live with a 16px lock icon before its label. Show a one-line `tn-mode-switch__hint` for the selected mode.

**Do** open a dialog to confirm Live with the evidence pack, and log the change.
**Don't** use the rounded pill version: it was rejected and the geometry now matches Segmented (3px padding, 26px options, 6px radius). Don't offer Live to roles without permission (disable it and say who can), or change mode on hover or keypress without a commit.

**Decided in** Shell refinement, 2026-10-08: one control shape for choices across the app; the lock keeps Live visibly different.
**Tokens:** `--input-bg`, `--surface`, `--shadow-surface`, `--text-strong`, `--accent-strong` with `--on-accent` (Live selected), `--divider`, `--radius-button`.
