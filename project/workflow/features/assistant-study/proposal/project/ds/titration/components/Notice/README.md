An inline banner for context that belongs to the content: a 10px-radius box with 13px text.

**Use when** a page or card needs a caution, a confirmation or a failure explained in place. Plain `notice` is muted text; `notice--warn`, `--ok` and `--danger` add a soft ground and a matching border.

**You provide** one or two sentences: what happened, then what to do. Add a `btn` for the next step when there is one.

**Do** use sentence case, state the cause, and keep FHIR terms verbatim only where the persona needs them.
**Don't** stack more than one notice per card, use color alone to carry meaning, or put a traceback in it; link "Show details".

**Tokens:** `--warn-soft`, `--ok-soft`, `--danger-soft` with `--text`, borders in `--warn`, `--ok`, `--danger`, `--radius-input`.
