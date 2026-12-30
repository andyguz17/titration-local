The workbook block: flat on the page with no frame, a lead line, its output, and the source line under the result.

**Use when** showing one step of an analysis, in the document view and in the detail of the editor. The code makes the components: one output shows directly, several outputs show as a segmented control with their titles, and a chart spec renders as a chart.

**You provide** `.tn-block` with `__lead`, `__outputs` (a `.tn-segmented`, only when the code returns several), `__output` holding the result (`__table`, `.tn-bar`, `.tn-worse`/`.tn-better`) and a `.tn-source` line. States: `--running`, a `.tn-stale-line` over a `.tn-dim` result, and `__error`.

**Do** say plainly when a result is from the last run, and keep the error to one sentence with its fix.
**Don't** wrap a block in a card, put its head here (number, type, name, actions and chats live in the ListDetail detail head), or re-run on its own after an edit.

**Decided in** Analysis refinement, 2026-10-08: blocks read as a document, so the page carries no frames and the code decides the shape of the output.
**Tokens:** `--series-1`, `--accent-soft`, `--warn-soft`, `--danger-soft`, `--danger`, `--ok`, `--surface-border`, `--muted`.
