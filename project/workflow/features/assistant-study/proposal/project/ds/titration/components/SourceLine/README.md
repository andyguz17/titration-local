The line that says where a result came from: output, run, version (or data mode) and data as of.

**Use when** ending any result or data answer. Under a result in a block it is `.tn-source`, with a hairline above; at the end of an assistant answer it is `.tn-turn__src`.

**You provide** the output name in `<code>`, the run id (shortened with an ellipsis, linked), the version or the data mode ("de-identified sample"), and data as of as `2026-10-06 04:12`.

**Do** put the line on every result and every data answer; every number traces to its source.
**Don't** hide it behind a menu, drop data as of, or add a second line of metadata. The full facts of a run belong in `.tn-facts` in the run's detail.

**Decided in** Analysis refinement, 2026-10-08: one quiet line replaced the strip of metadata chips, so provenance is always visible without adding weight.
**Tokens:** `--surface-border`, `--muted`, `--text`, `mono-11`, 11px tabular figures.
