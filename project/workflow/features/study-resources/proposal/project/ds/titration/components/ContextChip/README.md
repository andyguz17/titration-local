The token inside the composer that shows what the assistant is looking at, with a button to remove it.

**Use when** the composer context line needs to say what a question is about: the analysis, a block ("Weekly pending rate"), a selection ("Selected text") or a chart point ("W13 · 19.9%"). The page puts it there when the user selects or presses Ask; removing it widens the question.

**You provide** `<span class="tn-context-chip">` with the short name and a `<button class="tn-context-chip__x">` that has an `aria-label` ("Remove Selected text from context") and a 16px close icon.

**Do** keep names to a few words and show two or three at most.
**Don't** use it in a header (the old header chips are gone), as a filter (use the segmented control), or for state the user cannot change.

**Decided in** Shell refinement, 2026-10-08: context moved out of the panel header into the composer, so it reads as part of the sentence being written.
**Tokens:** `--accent-soft`, `--accent-text`, 22px height, 6px radius.
