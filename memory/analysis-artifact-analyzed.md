---
name: analysis-artifact-analyzed
description: "analysis-artifact analyzed 2026-11-24 — slot 3, 8 epics / 18 tickets, ADR 0035 (generative UI: page + calculations in a sandboxed frame), owner decisions and what is still owed"
metadata:
  node_type: memory
  type: project
  originSessionId: 101aad53-8a88-406f-8cc8-523eb97a297d
  modified: 2026-11-24T05:36:12.477Z
---

`/analyze analysis-artifact` finished 2026-11-24. Folder `.claude/workflow/features/analysis-artifact/` (brief, council record, `fixtures/` with make.sh/clean.sh and two test pages), worktree `.claude/worktrees/analysis-artifact` on `feat/analysis-artifact` (4 docs commits: pending rows 256-261, ADR 0035, two amendments), slot 3 (web 5474, titration 5462, assistant 3300). 8 epics, 18 tickets: 3 L, 12 M, 3 S. Roadmap take is PR #414 (Andy merges); card In progress; issue #376. Next: `/execute analysis-artifact`.

Owner decisions (Andy, 2026-11-23/24), all in ADR 0035 and the Analysis design brief v2:
- Generative UI: the Assistant writes real JSX with React and our library only; a code playground; layout AND controls (the choices too) are the page's, never a product row of choices. Product owns the header, the data line, the fallback, and the engine/calculations/data underneath.
- Page runs in a sandboxed iframe (opaque origin, CSP, postMessage bridge); `useCalculation(name, params)` is the only way to the backend; everything after authoring is deterministic, no tokens.
- Write door option C: titration checks and formats with pinned Biome, does not compile; the frame compiles (Sucrase). Loops and waiting by hand are refused (`while`, any `for`, generators, `async`/`await`, `Promise`, `setInterval`); effect hooks stay.
- SQL calculations: one read query only. Draft lives in its conversation and dies with it. No Plan by default ([[plans-reserved-like-plan-mode]]).
- Undrawn states are kit component states shown as Storybook stories, not artboards: he does not want generated pages mocked ("incontrolable"); only truly product chrome gets a canvas.

Found exploring, worth remembering:
- The workbook's run tables are typed to blocks, so calculation requests get their own table (my amendment to the council verdict).
- No de-identified dataset exists: the "De-identified sample" label under an answer has nothing behind it (ADR 0014 status). I offered Andy an issue for it; not created.
- "Confirm a Plan before any change" was prompt text only, never enforced in code.
- No real-browser test runner exists in the repo or CI; ticket 01/01 adds Playwright Test and a path-filtered CI job `frame` ([[ci-minutes]]).
- file-guard blocks writes to the main checkout's `.claude/` when the shell's cwd is inside a worktree: run from `/home/andres/Helios/titration` and use `git -C <worktree>`.

Executed 2026-11-24: 18/18 validated, PR #419 open with CI green (Andy merges, then `/close-issue analysis-artifact`); follow-up issue #421 (panel blank for 35-55 s when an analysis is reopened from a remote browser: the frame is downloaded again on every open, opaque origin so no cache; the 10 s deadline starts only after `load`). Our migrations are 036-038 and pending rows 259-264 after merging main (#417); the feature folder specs still cite 256-261.

Pitfalls of this /execute, for the next ones:
- A fresh slot has no FHIR sample (load it BEFORE the first validator) and the first view listed (`allergy_intolerances`) has 0 rows, so fixtures that take `views[0]` give no data date: use `patients`. I kept a patched copy of make.sh in the worktree's `.playwright-mcp/`.
- Validators in one big parallel batch gave false fails: more than two Assistant turns at once ("could not answer right now"), and the limits validator fills the calculation queue (2 at a time) for everyone. Run turn-makers two at a time and the limits ticket alone.
- An EnterWorktree session cannot edit the feature folder (Edit and compound Bash are refused): pass stale-step corrections in the validator prompt.
- CI job `frame` runs in `mcr.microsoft.com/playwright:v<same as @playwright/test>-noble`; `playwright install --with-deps` on the hosted runner timed out twice on apt (126 MB, slow mirror).
- My first guess for #421 (stale hung mark) was wrong; the investigator discarded it with logs. Do not present a hypothesis as likely before evidence.

Owed: proposal canvas https://claude.ai/artifact/Fuxgi3FNx8c2L2WiXmUt3w ("Analysis · proposal 2026-11-23") was not folded in and is Andy's to delete (he has not said so yet); issue #415 (HFS: ATTACH/PRAGMA in the embedded SQLite).

How Andy worked this briefing: he wanted the architecture explained for dummies with analogies before deciding a trade-off, asked "what does the council think" on a narrow point (a short third round to the same three members was enough), and asked me to review my own decisions for over-architecture before building.

**CLOSED 2026-11-24:** PR #419 merged, /close-issue done (stack purged, worktree and branch removed, slot 3 free, issue #376 closed, card Done, roadmap row Shipped). Follow-up issue #421 still open.
