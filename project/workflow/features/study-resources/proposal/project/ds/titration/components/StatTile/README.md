A headline number set flat in a `.tn-stats` strip: a micro-label, a 24px tabular value, and a delta line, with a hairline above each and no card.

**Use when** opening a block or page with three to four measures, as in the Summary block of an analysis.

**You provide** `.tn-stats` holding one `.tn-stat` per measure: `__label`, `__value` with `__unit` inside, and `__delta` (`--ok` or `--danger`) when there is a comparison.

**Do** write the delta with a sign and a basis ("+1.4 pp vs Q2") and color it by whether the change is good, never by direction alone. Use thousands separators and one decimal for rates.
**Don't** put a stat in a card, show more than one number per stat, or add a sparkline to the strip.

**Decided in** Analysis refinement, 2026-10-08: numbers read as part of the document, so the strip uses hairlines instead of tiles.
**Tokens:** `--text-strong`, `--muted`, `--ok`, `--danger`, `--surface-border`, `micro-10`.
