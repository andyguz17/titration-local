Not used in new screens. It is replaced by SourceLine (`.tn-source`, one line under a result) and by the `.tn-facts` list of the selected run in ListDetail.

It still appears in the pass-1 canvases of Report, CDS, Data and Admin until they are refined.

**Use when** only matching one of those pass-1 canvases. For anything new, end the result with a SourceLine and put the run's full facts (triggered by, started, version, data as of, parameters, value set) in `.tn-facts` in the detail.

**You provide** (legacy) `tn-run-meta__item` entries with a micro-label and a mono 12px value.

**Do** migrate a canvas to SourceLine and `.tn-facts` when it is refined.
**Don't** start new screens with the chip strip, or show both.

**Decided in** Analysis refinement, 2026-10-08: provenance became one quiet line plus a facts list, so no boxed strip competes with the result.
**Tokens:** `--input-bg`, `--surface-border`, `micro-10`, `mono-12`.
