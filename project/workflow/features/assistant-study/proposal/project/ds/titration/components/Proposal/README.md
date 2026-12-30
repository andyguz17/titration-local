A change the assistant proposes, shown in the chat as its own block: the change in words, its result on the sample, the code on request, and Reject / Accept.

**Use when** the assistant wants to change the analysis (edit a block, add one, draft text). Nothing joins the analysis until the user accepts. Several proposals in one answer end with `.tn-proposal-all` ("2 changes · Reject both · Accept both").

**You provide** `.tn-proposal` with `__head` (spark icon, a `<strong>` target such as "Chart block 6 · Weekly pending rate", then one sentence), `__preview` (a chart with `.tn-chart__*` classes, or a `.tn-turn__table`), `__code` (a `<details>` with a `.tn-editor`) and `__foot` ("Ran on the de-identified sample" and `.tn-btns`). On the page, the block's list row is `.tn-item.tn-item--waiting` saying "Change waiting in the chat".

**Do** describe the change in words first; run it on the de-identified sample before showing it.
**Don't** show diffs in the page or land the change in the page. This overrides the earlier "changes land in the page" rule: the page only says a change is waiting. Dashed accent border means proposed, and only that.

**Decided in** Analysis refinement, 2026-10-08: reading and deciding in one place is calmer than a page that changes under the user.
**Tokens:** `--accent` (dashed border), `--accent-text`, `--surface`, `--surface-border`, `--series-1`, `--series-6`.
