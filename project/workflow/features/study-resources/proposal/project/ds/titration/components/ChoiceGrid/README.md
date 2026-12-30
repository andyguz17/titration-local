Not used in new screens. Replaced by ListDetail picks: a list of starts on the left, the selected one explained on the right.

**Use when** only to read old screens. The `choice-grid` of `choice-card` radios still appears in the pass-1 canvases of CDS (hook mode), Report (template) and Admin until they are refined.

**You provide** nothing new; build a choice with `tn-split`, `tn-items` of `tn-item` buttons (`aria-current="true"` on the selected, `disabled` when not available yet) and a `tn-detail` that explains the pick and holds its action. New analysis is the model: Templates and Without a template on the left.

**Do** put the explanation in the detail, not in the option.
**Don't** build new grids of selectable cards.

**Decided in** Analysis refinement, 2026-10-08: choices read as a list with a sentence of detail, not as a row of boxes.
**Tokens:** legacy `--accent-soft`, `--accent`, `--radius-pill`; see ListDetail for the current ones.
