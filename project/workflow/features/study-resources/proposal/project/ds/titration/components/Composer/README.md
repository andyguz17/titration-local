The composer: the box at the foot of the assistant where the user writes, with a context line, tools and Send.

**Use when** the user writes to the assistant, in a chat or while a task is running. The context line says what the assistant is looking at ("On Weekly pending rate in Tests Pending at Discharge"); selecting text or a chart point puts a token there.

**You provide** `.tn-composer` > `__box` (add `--focus` while typing) with `__ctx` (`.tn-context-chip` tokens), a labelled `__input` textarea, and `__tools` with two `__tool` buttons (`/` commands, `@` add context), a `__hint` and `__send`. Placeholder: "Ask, / for commands, @ to add context". While a task runs: "Tell the assistant something; it applies at the next step".

**Do** keep the hint short and true: answers and changes both stay in the chat.
**Don't** add attach, model or mode pickers, or a Save version button.

**Decided in** Shell refinement, 2026-10-08: one small composer with `/` and `@`, so commands and context are found by typing, not by menus of buttons.
**Tokens:** `--surface`, `--surface-border`, `--shadow-surface`, `--accent` and `--accent-soft` (focus), `--accent-strong` with `--on-accent` (Send), `--muted`.
