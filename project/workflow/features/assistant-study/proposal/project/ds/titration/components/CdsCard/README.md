A preview of a CDS Hooks card as the clinician would see it: summary, indicator, source, suggestions and links.

**Use when** configuring or reviewing a hook, to show exactly what a card says. The structure mirrors CDS Hooks: `summary` (about 140 characters), `indicator` (info, warning, critical), `detail`, `source`, `suggestions`, `links`.

**You provide** the indicator class (`tn-cds-card__indicator--warning | --critical`, default info) with its label text, the summary, detail, a source line with the analysis version, suggestion buttons, and override reasons.

**Do** lead the summary with the count and the risk ("3 tests pending at discharge"); name the responsible provider in the detail.
**Don't** rely on color for the indicator, add actions outside suggestions, or write more than the clinician needs at the point of discharge.

**Tokens:** `--accent-soft`, `--warn-soft`, `--danger-soft` (indicator strips), `--surface`, `--accent-text` (links), `--muted` (source).
