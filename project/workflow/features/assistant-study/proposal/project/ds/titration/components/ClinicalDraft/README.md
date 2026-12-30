A commentary block the assistant drafted that states something clinical, marked "Clinical draft · needs review" until a clinical reviewer approves it.

**Use when** commentary asserts a threshold, recommendation or risk. The list row is `.tn-item.tn-item--clinical` with the warning meta line. In the detail the draft text is muted (`.tn-draft-text`), and a `.tn-clinical` line says who drafted it, from which document, who accepted it, and holds Request changes and Approve.

**You provide** the `.tn-item--clinical` row, a `tag--warn` flag in the detail label, the `.tn-draft-text` prose, and `.tn-clinical` with a `.tn-btns` pair. Without the reviewer role, render Approve disabled and name the reviewer.

**Do** keep the assistant unable to approve, and name the source document.
**Don't** blend a draft into approved prose, or show Validated while a draft remains.

**Decided in** Analysis refinement, 2026-10-08: clinical statements need a named human, and the draft look must stay visible until then.
**Tokens:** `--warn`, `--muted-text`, `--accent-text`, `--surface-border`.
