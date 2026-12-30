A labelled form field: a 13px/500 muted label, a 40px input with a 10px radius, and an optional 12px hint.

**Use when** collecting a value: text, select or textarea (`field__input` on each).

**You provide** a label tied to the input with `for`/`id`, a hint when the format is not obvious, and `aria-invalid="true"` with a `field__hint--error` message when invalid.

**Do** put the fix in the error ("Use YYYY-MM-DD"). Set `disabled` and explain in the hint when a role limits editing.
**Don't** use placeholders as labels, or color the label for errors.

**Tokens:** `--input-bg`, `--surface-border`, `--radius-input`, `--input-height`, `--focus-ring` (3px) in `--accent-soft`; invalid uses `--danger` and `--danger-soft`; hints `--muted`.
