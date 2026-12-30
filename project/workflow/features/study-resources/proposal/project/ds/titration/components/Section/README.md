Typographic sections: a titled section for the things a page is about, and a 10px micro label for small groups inside lists and margins.

**Use when** a page holds several kinds of content (Home: Needs you, Pick up where you left off, Coming up) or a list needs a quiet header ("On this analysis 4"). Use `tn-margin-layout` with a sticky `tn-margin` when a page has a wide column and a 300px margin of context.

**You provide** `section.tn-section` with `__head` (`__title`, `__count`, `__link`), rows, then `__more` ("7 more") or `__quiet` for the empty state. For a micro label write `p.tn-label` with `tn-label__count`; a trailing link floats right.

**Do** let section titles (15px, 600) and item titles (13px, 500) differ; say what is quiet in one sentence.
**Don't** wrap sections in cards, frames or boxes, or use a label as an item title.

**Decided in** Home refinement, 2026-10-08: the page reads as a document, not a dashboard; the margin holds orientation, the wide column holds the work.
**Tokens:** `--text-strong`, `--muted`, `--surface-border`; the margin is 300px with a 48px gutter.
