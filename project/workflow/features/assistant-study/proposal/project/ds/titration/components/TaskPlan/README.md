The plan of a task the user has handed to the assistant: steps done, the step that is asking, and the steps still to do.

**Use when** the assistant works through several steps by itself ("Build the Q3 analysis and draft the interpretation"). The user approves the plan once; the assistant stops to ask only when it needs a decision. It replaces TaskCard.

**You provide** a `.tn-plan` list of `.tn-plan__step` items (`--done`, `--running`, `--asking`, `--pending`) with an icon, the step text and an optional link to its result; the asking step holds `.tn-plan__ask` with the question and `.tn-btns`. End with `.tn-plan__foot`: "Plan approved 10:02 · 3 of 6 done · waiting for your answer", with Pause and Stop icon buttons. On the page, `.tn-waiting-line` says what is being asked and `.tn-highlight` marks the row.

**Do** name the exact thing the question is about, and show every change as a proposal in the chat.
**Don't** put the question on the page or ask more than one at a time.

**Decided in** Analysis refinement, 2026-10-08: delegating stays safe when the user can see the plan, stop it, and answer in one place.
**Tokens:** `--ok`, `--warn`, `--accent-text`, `--warn-soft` (highlight), `--surface-border`, `--muted`.
