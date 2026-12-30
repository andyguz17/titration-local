An entry in Home "Coming up": when it happens, what, and a quiet note.

**Use when** listing what is scheduled and involves the user, in the margin column of Home under a `.tn-section` titled "Coming up" with a "Schedules" link.

**You provide** `.tn-upcoming` with `__when` (mono, `Mon 13 Oct 06:00`), `__what` (a `strong` for the name of the thing), and an optional `__note` such as "last run ok", "last run failed" or a count with a link.

**Do** order by time, name the analysis or hook in bold, and put the one status that matters in the note.
**Don't** add actions or tags to an entry, or fill the list: when nothing involves the user, say so in `.tn-section__quiet`.

**Decided in** Home refinement, 2026-10-08: the margin tells what is next without competing with what needs the person now.
**Tokens:** `--font-mono`, `--muted`, `--text`, `--text-strong`, `--surface-border`, `--danger`.
