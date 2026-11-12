---
name: hfs-upgrade-and-view-failures-analyzed
description: "hfs-upgrade-and-view-failures analyzed 2026-11-11 (issues #98 #82), slot 1, 4 epics 9 tickets; next /execute; probe facts and analyze pitfalls"
metadata:
  node_type: memory
  type: project
  originSessionId: df136abc-cf28-4168-8e65-3e9c4034b52b
  modified: 2026-11-12T01:08:57.092Z
---

`/analyze gh issues: 98, 82` done 2026-11-11. Feature `hfs-upgrade-and-view-failures`, branch `feat/hfs-upgrade-and-view-failures`, worktree `.claude/worktrees/hfs-upgrade-and-view-failures`, slot 1 (web 5274, titration 5262, hfs 5270, assistant 3100). 4 epics, 9 tickets (6 S, 3 M). First commit of the branch is the design fold `5e158489` (Analysis canvas v31, brief v14, three `*-Unavailable` artboards). Next: `/execute hfs-upgrade-and-view-failures`.

**CLOSED 2026-11-12 (PR #205 merged, issues #98 #82 closed, worktree/branch/volumes removed, slot 1 free).** Executed and manually validated 2026-11-11/12: PR #205 open, CI green, mergeable; 9/9 tickets validated, manual 4/4 epics pass (run by me with validators + the ui.mjs driver); stack down, slot 1 pristine, volumes kept. Next: Andy merges #205, then `/close-issue hfs-upgrade-and-view-failures`. Leftovers: republish the Analysis canvas with the union (54 artboards: main's Rows-* + our three Unavailable; merge of main `fcf5b34d`); Report canvas regenerates with a CSS-only diff; `gate.js` packages step still filters the gone `@titration/titration-transforms`; two misleading commit subjects (15ac4da6, 04c0f4e9) explained in the PR body.

Pitfalls of this run: a PR that conflicts with main gets no CI run at all (`gh pr checks` says "no checks reported"): check `mergeable` first. The committer agent refuses `--amend` and tends to copy the previous commit's subject: tell it to write a subject of its own from the spec heading. All six broken_view validations must run one at a time (same view name on the slot's HFS). Fresh slot HFS is empty: fhir-load generate + load before the first stack validator (see [[assistant-context-and-tools-analyzed]]).

Facts found (my probes, throwaway containers):
- HFS 0.2.8 (latest, 2026-11-09) on Postgres runs `iif(extension.where(...).valueBoolean, 'Yes','No')` (200); 0.2.5 answers 500. Plain `extension()` did not fail on 0.2.5: the defect was `iif` over the extension boolean, which corrects [[hfs-postgres-runner-fhirpath]].
- A ViewDefinition whose column path is `nope()` is accepted by HFS (201) and its `$sql-run` answers 500 even on SQLite: the way to reproduce "one broken view" on the dev stack. A Library over a missing view answers 404.
- Nothing in CI or the deploy queries a view; `load.sh` only checks the views Bundle posts with 200.
- The web profiles one view at a time (`GetViewProfile`); the all-views `GetDataProfile` is read only by the Assistant (MCP tool and the data-profile gate).

Andy's decisions: the broken view stays listed as "Not available right now" (row option B, warning mark, no tag), one state for all four failure kinds, not pickable in Start from the data, the Assistant never reads or invents it and offers a real alternative or stops; see [[feature-never-forces-release]].

Pitfalls for the next /analyze:
- Another session (`analysis-row-windows`) had published canvas v30 (three `Rows-*` boards) from its own branch. Read the live `project/canvas.json` before any fold, publish only the new artboards plus an index merged onto the live one, and take the next version number. A full-set publish from one branch wipes the other's boards.
- The code-editor v29 boards are on the live canvas: the "never published" note in [[code-editor-assist-analyzed]] is stale.
- A Bash `cd` into the worktree moves the session's project scope and file-guard then blocks writes to `.claude/workflow/features/`; `cd` back to the main checkout before writing the folder (same as [[web-serves-ui-dist]] notes).
- I told Andy a wrong consequence (the web profile falling over) before the second explorer returned; ask the explorers which UI calls which endpoint before explaining impact.
