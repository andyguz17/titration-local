The one code editor: a bar with the language, what the code reads and writes, the state, Copy, Format and Run block, over numbered lines in IBM Plex Mono 13px.

**Use when** showing or editing the code of any block or transform. SQL, Python and chart specs (JSON) all use this one editor, in the block detail and in the Conversation under "Show the code".

**You provide** `.tn-editor` with `__bar` (`__lang`, `__info`, `__state--edited`, `--proposed` or `--bad`, then Copy, Format and, once edited, a primary Run block), `__body`, and one `__ln` per line with `__n`, `__g` and `__t`; token spans `.tn-code__kw/__type/__str/__num/__op/__var/__cmt/__punct/__lit`, the nine syntax roles, the same in read-only code. Add `--edited` after a manual change; the current line is `__ln--cur` with a `__caret`.

**Parts the editor draws as the person works** (position them under the line and column they belong to inside a `.tn-editor-host`):
- `__problem` underlines the text, `__mark` sits in the gutter on the line, `__state--bad` says "1 problem" in the bar; `__tip` shows the message on hover (`__tip-msg`, `__tip-hint`).
- `__actions` is a `.tn-menu` opened with Ctrl+. or a right click on a problem: the message (`__actions-msg`), "Change to" the closest name that exists, "Fix with the Assistant".
- `__suggest` is a `.tn-menu` list of options with their kind in `.tn-menu__meta`; `__suggest-none` is the line it shows when nothing can be listed.
- `__fold` is the control by the line number and `__folded` the chip that stands for the hidden lines; `__match` marks the bracket that matches the one under the caret.

**Do** state what the code reads and writes in the bar, and keep one editor look in every module. Format after Copy; problems are advisory; suggestions list only what exists.
**Don't** show diffs in the page editor. `__ln--add` and `__ln--del` (green and red) belong to History only. A dashed border (`--proposed`) means a proposal and nothing else. Never format while the person types, never block Run block on a problem, never suggest a name that does not exist, never colour with a role in bold.

**Decided in** Analysis refinement, 2026-10-08: one editor for SQL, Python and chart specs, so people learn one surface and the assistant's changes stay in the chat. 2026-11-10 (`code-editor-assist`): Format, problems, suggestions, editing help and the nine-role palette.
**Tokens:** `mono-13`, `--input-bg`, `--surface-border`, `--radius-input`, `--warn`, `--danger`, `--accent`, `--accent-soft`, `--muted-soft`, `--ok-soft`, `--danger-soft`, `--surface-top`, `--shadow-dialog`, `--sql-*`.
