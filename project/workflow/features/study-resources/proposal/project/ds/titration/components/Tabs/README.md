Not used in new screens. Replaced by Segmented, the one tab and filter control (square, with counts).

**Use when** only to read old screens. The underlined `tab` strip still appears in the pass-1 canvases of Report, CDS, Data and Admin until they are refined.

**You provide** nothing new; build views and filters with `tn-segmented` and `tn-segmented__opt` instead.

**Do** replace a `tabs` strip with Segmented when you touch the screen.
**Don't** add underline tabs, plain-text filters or pill switches to a new page.

**Decided in** Shell refinement, 2026-10-08: one control for tabs and filters, so the app has one way to switch views.
**Tokens:** legacy `--muted`, `--text-strong`, `--accent` underline; see Segmented for the current ones.
