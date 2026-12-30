The read view of a whole analysis: one column of sections, each with its title and its block, and an index of blocks on the right.

**Use when** reading or presenting an analysis top to bottom. The editor (list and detail) is for changing it; this is for reading.

**You provide** `.tn-doc` with an `article` and a `.tn-doc__by` line (analysis, version, run, data as of); one `.tn-doc__sec` per block with a `.tn-doc__title`, an `.tn-doc__edit` link (it shows on hover and focus) and the `.tn-block`; and a `.tn-doc__index` nav with `aria-current="true"` on the section in view.

**Do** keep sections as plain headings and rules, and let Edit open that block in the editor.
**Don't** frame sections, show Edit permanently, or repeat the block head here.

**Decided in** Analysis refinement, 2026-10-08: the document view is the analysis as people will read it, with no chrome until they point at a section.
**Tokens:** `--surface-border`, `--text-strong`, `--muted`, `--accent-text`, 20px section title, 12px index.
