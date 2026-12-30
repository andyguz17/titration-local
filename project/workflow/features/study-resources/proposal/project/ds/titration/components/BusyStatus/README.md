An inline working state: a 14px spinner ring and a short 13px muted label.

**Use when** work is in progress with no known fraction: running a query, loading a run, waiting for the assistant to finish a step.

**You provide** `role="status"` on the element so it announces, and a label that names the work ("Running query on 11,482 discharges"). Under reduced motion the ring stays as a static glyph.

**Do** use the same state for user-triggered and assistant-triggered work; add an agent marker when the assistant ran it.
**Don't** write "thinking", show it for under a second, or keep it after a failure.

**Tokens:** `--outline` (ring track), `--accent` (arc), `--muted` (label), `.spinner`, `.btn[aria-busy]`.
